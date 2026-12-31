-- Core of the store of a bank, version 1, draft of 31 December 2026.
-- Data-Architecture says how to read this file. It holds the tables of one payment and what the database
-- refuses by itself. The other tables of First-Release-Data follow the same form.

CREATE SCHEMA books;      -- accounts, bookings, items
CREATE SCHEMA payments;   -- orders, holds, returns
CREATE SCHEMA messages;   -- what arrives and leaves
CREATE SCHEMA evidence;   -- events and numbers
CREATE SCHEMA work;       -- due steps and jobs

CREATE DOMAIN public.opaque_id AS text CHECK (VALUE ~ '^[A-Za-z0-9_-]{1,64}$');
CREATE DOMAIN public.cents AS bigint CHECK (VALUE >= 0);
-- Milliseconds since 1970-01-01 UTC, from the clock of the run. The database never makes one.
CREATE DOMAIN public.instant AS bigint CHECK (VALUE > 0);

-- Events ---------------------------------------------------------------------------------------------------

CREATE TABLE evidence.numbers (
  only_row          boolean PRIMARY KEY DEFAULT true CHECK (only_row),
  last_event        bigint NOT NULL DEFAULT 0,
  highest_start     bigint NOT NULL DEFAULT 0,
  outside_up_to     bigint NOT NULL DEFAULT 0 CHECK (outside_up_to >= 0),
  CHECK (outside_up_to <= last_event)
);
INSERT INTO evidence.numbers DEFAULT VALUES;

CREATE TABLE evidence.events (
  number            bigint PRIMARY KEY CHECK (number > 0),
  event_id          opaque_id NOT NULL UNIQUE,
  start_number      bigint NOT NULL,
  kind              text NOT NULL,
  occurred_at       instant NOT NULL,
  recorded_at       instant NOT NULL,
  person_id         opaque_id,
  role              text NOT NULL,
  by_program        boolean NOT NULL,
  by_agent          boolean NOT NULL DEFAULT false CHECK (by_program OR NOT by_agent),
  subject_id        opaque_id NOT NULL,
  rule              text NOT NULL,
  settings_version  integer NOT NULL,
  cause             text NOT NULL,          -- the function, message or due step
  result            text NOT NULL,
  reason            text,
  state_after       jsonb NOT NULL,         -- the full values after the change
  previous_check    bytea NOT NULL CHECK (octet_length(previous_check) = 32),
  check_value       bytea NOT NULL CHECK (octet_length(check_value) = 32)
);

-- A number that does not follow the last one is refused. The row of numbers is locked first, so the steps
-- of one party run one after another.
CREATE FUNCTION evidence.next_event_follows() RETURNS trigger LANGUAGE plpgsql
  SECURITY DEFINER SET search_path = pg_catalog AS $$
DECLARE last bigint; expected bytea;
BEGIN
  SELECT last_event INTO last FROM evidence.numbers FOR UPDATE;
  IF NEW.number <> last + 1 THEN
    RAISE EXCEPTION 'event % does not follow %', NEW.number, last USING ERRCODE = 'BK001';
  END IF;
  SELECT check_value INTO expected FROM evidence.events WHERE number = last;
  IF NEW.previous_check <> coalesce(expected, decode(repeat('00', 32), 'hex')) THEN
    RAISE EXCEPTION 'event % breaks the chain', NEW.number USING ERRCODE = 'BK002';
  END IF;
  UPDATE evidence.numbers SET last_event = NEW.number;
  RETURN NEW;
END $$;
CREATE TRIGGER next_event_follows BEFORE INSERT ON evidence.events
  FOR EACH ROW EXECUTE FUNCTION evidence.next_event_follows();

-- Books ----------------------------------------------------------------------------------------------------

CREATE TABLE books.accounts (
  account_id        opaque_id PRIMARY KEY,
  number            text UNIQUE,
  kind              text NOT NULL CHECK (kind IN ('customer','settlement','payable','suspense','exposure','former-holder')),
  customer_id       opaque_id,
  state             text NOT NULL CHECK (state IN ('open','closed')),
  opened_at         instant NOT NULL,
  state_number      bigint NOT NULL DEFAULT 1,
  CHECK ((kind = 'customer') = (customer_id IS NOT NULL))
);

CREATE TABLE books.bookings (
  booking_id        opaque_id PRIMARY KEY,
  event_number      bigint NOT NULL REFERENCES evidence.events (number),
  step              text NOT NULL CHECK (step IN ('first-money','funding','send','settle','reject','give-back','credit-payee',
                      'to-suspense','from-suspense','return-sent','return-settled','return-received','close-account','correct')),
  rule              text NOT NULL,
  payment_id        opaque_id,
  outside_id        opaque_id,              -- settlement ID, funding ID or ID of the first money
  booked_on         date NOT NULL,
  corrects          opaque_id REFERENCES books.bookings (booking_id),
  CHECK ((step = 'correct') = (corrects IS NOT NULL))
);
-- Once for each payment, each settlement and each piece of first money. A correction is the exception.
CREATE UNIQUE INDEX one_debit      ON books.bookings (payment_id) WHERE step = 'send';
CREATE UNIQUE INDEX one_settlement ON books.bookings (outside_id) WHERE step IN ('settle','credit-payee','to-suspense','return-settled','return-received','funding');
CREATE UNIQUE INDEX one_first      ON books.bookings (outside_id) WHERE step = 'first-money';
CREATE UNIQUE INDEX one_credit     ON books.bookings (payment_id) WHERE step = 'credit-payee';

CREATE TABLE books.lines (
  booking_id        opaque_id NOT NULL REFERENCES books.bookings (booking_id),
  line              smallint NOT NULL CHECK (line > 0),
  account_id        opaque_id NOT NULL REFERENCES books.accounts (account_id),
  side              text NOT NULL CHECK (side IN ('debit','credit')),
  amount            cents NOT NULL CHECK (amount > 0),
  payment_id        opaque_id,
  value_date        date NOT NULL,
  PRIMARY KEY (booking_id, line)
);
CREATE INDEX lines_of_account ON books.lines (account_id, booking_id);

CREATE TABLE payments.orders (
  payment_id        opaque_id PRIMARY KEY,
  customer_id       opaque_id NOT NULL,
  order_key         text NOT NULL,
  terms_check       bytea NOT NULL CHECK (octet_length(terms_check) = 32),
  account_id        opaque_id NOT NULL REFERENCES books.accounts (account_id),
  payee_name        text NOT NULL,          -- exactly as entered
  payee_number      text NOT NULL,
  amount_entered    text NOT NULL,
  amount            cents,                  -- missing if the text is no amount
  consent_proof_id  opaque_id UNIQUE,       -- a proof counts once
  accepted_at       instant,
  received_on       date,
  last_window       instant,
  state             text NOT NULL CHECK (state IN ('recorded','refused','accepted','sent','ended','withdrawn','refused-by-law',
                      'settled','rejected','cancelled','never-left','returned')),
  in_doubt          boolean NOT NULL DEFAULT false,
  held              boolean NOT NULL DEFAULT false,
  given_back        boolean NOT NULL DEFAULT false,
  state_number      bigint NOT NULL DEFAULT 1,
  UNIQUE (customer_id, order_key),
  CHECK (state IN ('recorded','refused') OR (amount > 0 AND consent_proof_id IS NOT NULL AND accepted_at IS NOT NULL
         AND received_on IS NOT NULL AND last_window IS NOT NULL))
);

CREATE TABLE payments.holds (
  payment_id        opaque_id PRIMARY KEY REFERENCES payments.orders (payment_id),   -- one hold for one order
  account_id        opaque_id NOT NULL REFERENCES books.accounts (account_id),
  amount            cents NOT NULL CHECK (amount > 0),
  began_at          instant NOT NULL,
  ended_at          instant CHECK (ended_at >= began_at)
);

-- The lines of a booking add up to zero, and no customer account, payable or suspense goes below zero.
-- Both are tested when the transaction ends, because the lines come one by one.
CREATE FUNCTION books.booking_is_right() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE b text := coalesce(NEW.booking_id, OLD.booking_id); s numeric; n integer; bad text;
BEGIN
  SELECT coalesce(sum(CASE side WHEN 'credit' THEN amount ELSE -amount END), 0), count(*) INTO s, n
    FROM books.lines WHERE booking_id = b;
  IF s <> 0 OR n < 2 THEN
    RAISE EXCEPTION 'booking % does not add up to zero', b USING ERRCODE = 'BK003';
  END IF;
  SELECT a.account_id INTO bad FROM books.accounts a
    WHERE a.kind IN ('customer','payable','suspense','former-holder')
      AND a.account_id IN (SELECT account_id FROM books.lines WHERE booking_id = b)
      AND (SELECT sum(CASE l.side WHEN 'credit' THEN l.amount ELSE -l.amount END) FROM books.lines l WHERE l.account_id = a.account_id) < 0
    LIMIT 1;
  IF bad IS NOT NULL THEN
    RAISE EXCEPTION 'account % would be below zero', bad USING ERRCODE = 'BK004';
  END IF;
  RETURN NULL;
END $$;
CREATE CONSTRAINT TRIGGER booking_has_lines AFTER INSERT ON books.bookings
  DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION books.booking_is_right();
CREATE CONSTRAINT TRIGGER lines_add_up AFTER INSERT ON books.lines
  DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION books.booking_is_right();

-- For one payment the payer never gets back more than was debited, whatever the booking is called.
CREATE FUNCTION books.not_more_back() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE back numeric;
BEGIN
  IF NEW.payment_id IS NULL THEN RETURN NULL; END IF;
  SELECT coalesce(sum(CASE l.side WHEN 'credit' THEN l.amount ELSE -l.amount END), 0) INTO back
    FROM books.lines l JOIN payments.orders o ON o.payment_id = l.payment_id AND o.account_id = l.account_id
    WHERE l.payment_id = NEW.payment_id;
  IF back > 0 THEN
    RAISE EXCEPTION 'payment % would give back more than was debited', NEW.payment_id USING ERRCODE = 'BK005';
  END IF;
  RETURN NULL;
END $$;
CREATE CONSTRAINT TRIGGER not_more_back AFTER INSERT ON books.lines
  DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION books.not_more_back();

-- Messages -------------------------------------------------------------------------------------------------

CREATE TABLE messages.outgoing (
  message_id        opaque_id PRIMARY KEY,
  link_id           opaque_id NOT NULL,
  kind              text NOT NULL,
  subject_id        opaque_id NOT NULL,
  bytes             bytea NOT NULL,
  last_window       instant,
  mark              text NOT NULL CHECK (mark IN ('ready','about-to-send','receipt-proven','proven-not-left','not-delivered-any-more')),
  tries             integer NOT NULL DEFAULT 0 CHECK (tries >= 0),
  state_number      bigint NOT NULL DEFAULT 1
);
CREATE UNIQUE INDEX one_instruction ON messages.outgoing (subject_id) WHERE kind = 'instruction';

CREATE TABLE messages.incoming (
  arrival_id        opaque_id PRIMARY KEY,
  link_id           opaque_id NOT NULL,
  arrived_at        instant NOT NULL,
  bytes             bytea NOT NULL,
  signature         bytea NOT NULL,
  key_fingerprint   bytea NOT NULL,
  service           text, sender text, receiver text, message_id text,
  state             text NOT NULL CHECK (state IN ('stored','passed','worked-on','isolated','closed-as-repeat','closed-without-effect')),
  answer            bytea,
  state_number      bigint NOT NULL DEFAULT 1,
  CHECK (state NOT IN ('passed','worked-on') OR (service IS NOT NULL AND sender IS NOT NULL AND receiver IS NOT NULL AND message_id IS NOT NULL))
);
CREATE UNIQUE INDEX one_passed ON messages.incoming (service, sender, receiver, message_id) WHERE state IN ('passed','worked-on');

-- Work -----------------------------------------------------------------------------------------------------

CREATE TABLE work.due_steps (
  step_id           opaque_id PRIMARY KEY,
  rule              text NOT NULL,
  subject_id        opaque_id NOT NULL,
  due_at            instant NOT NULL,
  job_kind          text CHECK (job_kind IN ('day-start','cut','customer-comparison','missing-answers','health','retention')),
  only_compliance   boolean NOT NULL DEFAULT false,
  owner_id          opaque_id,
  state             text NOT NULL CHECK (state IN ('waiting','given-to-worker','done','ended')),
  last_event        bigint,                 -- for a job: the last event that it covers
  result            jsonb,
  UNIQUE (rule, subject_id, due_at)
);
CREATE INDEX due_next ON work.due_steps (due_at, rule) WHERE state IN ('waiting','given-to-worker');

-- Rights ---------------------------------------------------------------------------------------------------
-- The users are made by the keeper. bank_app is the bank program, bank_read the recorder, the worker and the
-- reader, bank_remove the remover, bank_change the program setup.

GRANT USAGE ON SCHEMA books, payments, messages, evidence, work TO bank_app, bank_read, bank_remove;
GRANT SELECT ON ALL TABLES IN SCHEMA books, payments, messages, evidence, work TO bank_app, bank_read, bank_remove;
GRANT INSERT ON evidence.events, books.accounts, books.bookings, books.lines, payments.orders, payments.holds,
  messages.outgoing, messages.incoming, work.due_steps TO bank_app;
-- Only what First-Release-Data marks S can change, and only the columns that change.
-- Nobody but the trigger above moves last_event.
GRANT UPDATE (highest_start, outside_up_to) ON evidence.numbers TO bank_app;
GRANT UPDATE (state, state_number) ON books.accounts TO bank_app;
GRANT UPDATE (state, in_doubt, held, given_back, accepted_at, received_on, last_window, state_number) ON payments.orders TO bank_app;
GRANT UPDATE (ended_at) ON payments.holds TO bank_app;
GRANT UPDATE (mark, tries, state_number) ON messages.outgoing TO bank_app;
GRANT UPDATE (state, answer, service, sender, receiver, message_id, state_number) ON messages.incoming TO bank_app;
GRANT UPDATE (state, owner_id, last_event, result) ON work.due_steps TO bank_app;
