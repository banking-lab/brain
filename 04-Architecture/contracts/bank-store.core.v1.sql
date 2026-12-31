-- Core of the store of a bank, version 1, draft 3 of 31 December 2026.
-- Data-Architecture says how to read this file. It holds the tables that one payment needs from the entry to the
-- settlement, and what the database refuses by itself. bank-store.core.v1.test.sql holds the tries.
--
-- Left out on purpose. The other tables of First-Release-Data follow the same form: customers, logins, entries and name
-- checks, checks of names, requests, returns, questions, statements, cuts, notices, cases, alerts, settings, keys, words.
-- An ID that points to one of them has no reference here.

CREATE SCHEMA books;      -- accounts, bookings, items
CREATE SCHEMA payments;   -- orders, holds, returns
CREATE SCHEMA messages;   -- what arrives and leaves
CREATE SCHEMA evidence;   -- events and numbers
CREATE SCHEMA work;       -- calls, due steps and jobs, retention
CREATE SCHEMA people;     -- sessions and sign-ins

CREATE DOMAIN public.opaque_id AS text CHECK (VALUE ~ '^[A-Za-z0-9_-]{1,64}$');
CREATE DOMAIN public.cents AS bigint CHECK (VALUE >= 0);
-- Milliseconds since 1970-01-01 UTC, from the clock of the run. The database never makes one.
CREATE DOMAIN public.instant AS bigint CHECK (VALUE > 0);

-- Events ---------------------------------------------------------------------------------------------------

-- One row for each kind of number, because different programs write them. In one row they would wait for each other.
CREATE TABLE evidence.numbers (
  only_row          boolean PRIMARY KEY DEFAULT true CHECK (only_row),
  last_event        bigint NOT NULL DEFAULT 0
);
CREATE TABLE evidence.outside (
  only_row          boolean PRIMARY KEY DEFAULT true CHECK (only_row),
  up_to             bigint NOT NULL DEFAULT 0 CHECK (up_to >= 0)
);
CREATE TABLE evidence.starts (
  start_number      bigint PRIMARY KEY CHECK (start_number > 0),
  at                public.instant NOT NULL
);
-- Which run and which party this store belongs to. setup writes it once, before the first event, and every event repeats it.
CREATE TABLE evidence.belongs (
  only_row          boolean PRIMARY KEY DEFAULT true CHECK (only_row),
  run               public.opaque_id NOT NULL,
  party             public.opaque_id NOT NULL
);
INSERT INTO evidence.numbers DEFAULT VALUES;
INSERT INTO evidence.outside DEFAULT VALUES;

-- The content is the exact text of the event in UTF-8, as JSON. It never holds the ID of a proof, nor a value made from a token, a
-- code, a cookie or a value that has to come back. Data-Architecture lists these fields. A content in the chain cannot be cleaned. The columns beside it only help to find it.
-- After the removal only the number, the ID, the form and the check values are left, and the chain can still be tested.
CREATE TABLE evidence.events (
  number            bigint PRIMARY KEY CHECK (number > 0),
  event_id          public.opaque_id NOT NULL UNIQUE,
  form              smallint NOT NULL CHECK (form = 1),
  start_number      bigint,
  kind              text,
  occurred_at       public.instant,
  recorded_at       public.instant,
  person_id         public.opaque_id,
  session_id        public.opaque_id,
  level             text CHECK (level IN ('read','prepare','act')),
  by_program        boolean,
  by_agent          boolean CHECK (by_program OR NOT by_agent),
  subject_id        public.opaque_id,
  content           bytea,
  content_check     bytea NOT NULL CHECK (octet_length(content_check) = 32),
  previous_check    bytea NOT NULL CHECK (octet_length(previous_check) = 32),
  check_value       bytea NOT NULL CHECK (octet_length(check_value) = 32),
  removed_at        public.instant,
  CHECK (CASE WHEN removed_at IS NULL
         THEN num_nulls(start_number, kind, occurred_at, recorded_at, by_program, by_agent, subject_id, content) = 0
         ELSE num_nonnulls(start_number, kind, occurred_at, recorded_at, person_id, session_id, level, by_program, by_agent, subject_id, content) = 0 END)
);

-- The check value of form 1: SHA256 over these bytes one after another: the form as one byte, the 32 bytes of the check value
-- before it (32 zero bytes for the first event), the number as eight bytes with the highest first, SHA256 of the event ID in
-- UTF-8, SHA256 of the content.
CREATE FUNCTION evidence.check_of(previous bytea, number bigint, event_id text, content_check bytea) RETURNS bytea
  LANGUAGE sql IMMUTABLE SET search_path = pg_catalog
  AS $$ SELECT sha256('\x01'::bytea || previous || int8send(number) || sha256(convert_to(event_id, 'UTF8')) || content_check) $$;

-- A number that does not follow the last one is refused. The row of numbers is locked first. bank lets one step after another
-- begin, so nobody waits here. If two came at once, one of them would fail and be repeated.
CREATE FUNCTION evidence.next_event_follows() RETURNS trigger LANGUAGE plpgsql
  SECURITY DEFINER SET search_path = pg_catalog AS $$
DECLARE last bigint; expected bytea; c jsonb;
BEGIN
  SELECT last_event INTO last FROM evidence.numbers FOR UPDATE;
  IF NEW.number <> last + 1 THEN
    RAISE EXCEPTION 'event % does not follow %', NEW.number, last USING ERRCODE = 'BK001';
  END IF;
  SELECT check_value INTO expected FROM evidence.events WHERE number = last;
  IF NEW.previous_check <> coalesce(expected, decode(repeat('00', 32), 'hex')) THEN
    RAISE EXCEPTION 'event % breaks the chain', NEW.number USING ERRCODE = 'BK002';
  END IF;
  IF NEW.content IS NULL OR NEW.content_check <> sha256(NEW.content)
     OR NEW.check_value <> evidence.check_of(NEW.previous_check, NEW.number, NEW.event_id, NEW.content_check) THEN
    RAISE EXCEPTION 'event % has a wrong check value', NEW.number USING ERRCODE = 'BK008';
  END IF;
  c := convert_from(NEW.content, 'UTF8')::jsonb;
  IF (c->>'number', c->>'eventId', c->>'kind') IS DISTINCT FROM (NEW.number::text, NEW.event_id::text, NEW.kind)
     OR NOT EXISTS (SELECT 1 FROM evidence.belongs b WHERE b.run = c->>'run' AND b.party = c->>'party') THEN
    RAISE EXCEPTION 'event % says something else than its columns or its store', NEW.number USING ERRCODE = 'BK009';
  END IF;
  UPDATE evidence.numbers SET last_event = NEW.number;
  RETURN NEW;
END $$;
CREATE TRIGGER next_event_follows BEFORE INSERT ON evidence.events
  FOR EACH ROW EXECUTE FUNCTION evidence.next_event_follows();

-- Books ----------------------------------------------------------------------------------------------------

CREATE TABLE books.accounts (
  account_id        public.opaque_id PRIMARY KEY,
  number            text UNIQUE,
  kind              text NOT NULL CHECK (kind IN ('customer','settlement','payable','suspense','exposure','former-holder','simulated-funding')),
  customer_id       public.opaque_id,
  state             text NOT NULL CHECK (state IN ('open','closed')),
  opened_at         public.instant NOT NULL,
  state_number      bigint NOT NULL DEFAULT 1,
  CHECK ((kind = 'customer') = (customer_id IS NOT NULL))
);
-- One account of each kind, except those of customers.
CREATE UNIQUE INDEX one_of_each_kind ON books.accounts (kind) WHERE kind <> 'customer';

CREATE TABLE books.bookings (
  booking_id        public.opaque_id PRIMARY KEY,
  event_number      bigint NOT NULL REFERENCES evidence.events (number),
  step              text NOT NULL CHECK (step IN ('funding','first-money','send','settle','settle-after-reject','reject','reject-after-give-back',
                      'give-back','credit-payee','to-suspense','from-suspense','return-sent-settled','return-received','credit-doubtful',
                      'end-doubtful','close-account','correct')),
  rule              text NOT NULL,
  payment_id        public.opaque_id,
  case_id           public.opaque_id,
  outside_id        public.opaque_id,       -- settlement ID, funding ID or ID of the first money
  booked_on         date NOT NULL,
  corrects          public.opaque_id UNIQUE REFERENCES books.bookings (booking_id),
  CHECK ((step = 'correct') = (corrects IS NOT NULL)),
  -- Every step of a payment names it. Every step that something outside caused names its ID (BOK-01).
  CHECK (payment_id IS NOT NULL OR step IN ('funding','first-money','close-account','correct')),
  CHECK (outside_id IS NOT NULL OR step NOT IN ('funding','first-money','settle','settle-after-reject','credit-payee','to-suspense',
                      'return-sent-settled','return-received')),
  CHECK (case_id IS NOT NULL OR step NOT IN ('correct','settle-after-reject','credit-doubtful','end-doubtful'))
);
CREATE INDEX bookings_of_payment ON books.bookings (payment_id);
CREATE INDEX bookings_of_outside ON books.bookings (outside_id);

-- What the payable, suspense, the money of a former holder and the exposure consist of (BOK-02).
CREATE TABLE books.items (
  item_id           public.opaque_id PRIMARY KEY,
  account_id        public.opaque_id NOT NULL REFERENCES books.accounts (account_id),
  payment_id        public.opaque_id,
  origin            text NOT NULL,
  opened_by         public.opaque_id NOT NULL REFERENCES books.bookings (booking_id) DEFERRABLE INITIALLY DEFERRED,
  owner_id          public.opaque_id
);
-- One open amount for one payment on each of these accounts.
CREATE UNIQUE INDEX one_item ON books.items (account_id, payment_id) WHERE payment_id IS NOT NULL;

CREATE TABLE books.lines (
  booking_id        public.opaque_id NOT NULL REFERENCES books.bookings (booking_id),
  line              smallint NOT NULL CHECK (line > 0),
  account_id        public.opaque_id NOT NULL REFERENCES books.accounts (account_id),
  side              text NOT NULL CHECK (side IN ('debit','credit')),
  amount            public.cents NOT NULL CHECK (amount > 0),
  payment_id        public.opaque_id,
  item_id           public.opaque_id REFERENCES books.items (item_id),
  value_date        date NOT NULL,
  PRIMARY KEY (booking_id, line)
);
CREATE INDEX lines_of_account ON books.lines (account_id);
CREATE INDEX lines_of_item ON books.lines (item_id);
CREATE INDEX lines_of_payment ON books.lines (payment_id);

-- Payments ----------------------------------------------------------------------------------------------------

-- What was entered, before there is an order. It holds no money. Its content goes at ends_at unless it was ordered.
CREATE TABLE payments.prepared (
  prepared_id       public.opaque_id PRIMARY KEY,
  customer_id       public.opaque_id NOT NULL,
  order_key         text NOT NULL,          -- the bank makes it once, so every tab and every repeat sends the same
  prepared_by       text NOT NULL CHECK (prepared_by IN ('person','program','agent')),
  draft             jsonb NOT NULL,         -- exactly as entered
  opened_in         public.opaque_id,       -- the session of a screen in which the person looks at it
  name_check_id     public.opaque_id,       -- the one that counts now, always asked in the session above
  ends_at           public.instant NOT NULL,
  state_number      bigint NOT NULL DEFAULT 1,
  UNIQUE (customer_id, order_key)
);

CREATE TABLE payments.terms (
  terms_id          public.opaque_id PRIMARY KEY,
  prepared_id       public.opaque_id NOT NULL REFERENCES payments.prepared (prepared_id),
  session_id        public.opaque_id NOT NULL,
  name_check_id     public.opaque_id,
  content           bytea NOT NULL,         -- what the page showed
  content_check     bytea NOT NULL CHECK (content_check = sha256(content)),
  shown_at          public.instant NOT NULL
);

CREATE TABLE payments.consents (
  consent_id        public.opaque_id PRIMARY KEY,
  terms_id          public.opaque_id NOT NULL REFERENCES payments.terms (terms_id),
  session_id        public.opaque_id NOT NULL,
  state_check       bytea NOT NULL UNIQUE,  -- SHA256 of the value that has to come back
  began_at          public.instant NOT NULL,
  given             boolean,                -- missing until the provider has answered
  proof_id          public.opaque_id UNIQUE,
  answered_at       public.instant,
  CHECK ((given IS TRUE) = (proof_id IS NOT NULL)),
  CHECK ((given IS NULL) = (answered_at IS NULL))
);

CREATE TABLE payments.orders (
  payment_id        public.opaque_id PRIMARY KEY,
  customer_id       public.opaque_id NOT NULL,
  order_key         text NOT NULL,
  prepared_id       public.opaque_id NOT NULL UNIQUE REFERENCES payments.prepared (prepared_id),   -- one decision for one entry
  terms_id          public.opaque_id NOT NULL REFERENCES payments.terms (terms_id),
  login_id          public.opaque_id NOT NULL,
  recorded_at       public.instant NOT NULL,
  account_id        public.opaque_id NOT NULL REFERENCES books.accounts (account_id),
  payee_name        text NOT NULL,          -- exactly as entered
  payee_number      text NOT NULL,
  amount_entered    text NOT NULL,
  amount            cents,                  -- missing if the text is no amount
  consent_id        public.opaque_id REFERENCES payments.consents (consent_id),
  accepted_at       instant,
  received_on       date,
  last_window       instant,
  state             text NOT NULL CHECK (state IN ('recorded','refused','accepted','sent','ended','withdrawn','refused-by-law',
                      'settled','rejected','cancelled','never-left','returned')),
  in_doubt          boolean NOT NULL DEFAULT false,
  held              boolean NOT NULL DEFAULT false,
  given_back        boolean NOT NULL DEFAULT false,
  result            text,                   -- of the rule, for a refusal
  state_number      bigint NOT NULL DEFAULT 1,
  UNIQUE (customer_id, order_key),
  CHECK (state IN ('recorded','refused') OR (amount > 0 AND consent_id IS NOT NULL AND accepted_at IS NOT NULL
         AND received_on IS NOT NULL AND last_window IS NOT NULL)),
  CHECK ((state = 'refused') = (result IS NOT NULL))
);
-- A consent counts once. A second order that names it can be recorded, but only as refused.
CREATE UNIQUE INDEX one_use_of_consent ON payments.orders (consent_id) WHERE state NOT IN ('recorded','refused');

-- A payment that arrived for a customer of this bank.
CREATE TABLE payments.received (
  payment_id        public.opaque_id PRIMARY KEY,
  settlement_id     public.opaque_id NOT NULL UNIQUE,
  arrival_id        public.opaque_id NOT NULL UNIQUE,
  amount            public.cents NOT NULL CHECK (amount > 0),
  payer_name        text NOT NULL,
  payer_number      text NOT NULL,
  payee_name        text NOT NULL,
  payee_number      text NOT NULL,
  settled_on        date NOT NULL
);

CREATE TABLE payments.holds (
  payment_id        public.opaque_id PRIMARY KEY REFERENCES payments.orders (payment_id),   -- one hold for one order
  account_id        public.opaque_id NOT NULL REFERENCES books.accounts (account_id),
  amount            public.cents NOT NULL CHECK (amount > 0),
  began_at          public.instant NOT NULL,
  ended_at          public.instant CHECK (ended_at >= began_at)
);

-- The lines of a booking add up to zero, each line of an account with items names one, and nothing goes below zero that has to
-- stay above it: an account of a customer and every single item. The settlement account may, because a settlement that is proven
-- has to be booked, also if its cover came in the same pass and is booked later. The program raises an alert then. Each line names
-- the payment of its booking, and money of a customer moves without a payment only in the steps named here. All this is tested
-- when the transaction ends, because the lines come one by one.
CREATE FUNCTION books.booking_is_right() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE b text := NEW.booking_id; s numeric; n integer; bad text;
BEGIN
  SELECT coalesce(sum(CASE side WHEN 'credit' THEN amount ELSE -amount END), 0), count(*) INTO s, n
    FROM books.lines WHERE booking_id = b;
  IF s <> 0 OR n < 2 THEN
    RAISE EXCEPTION 'booking % does not add up to zero', b USING ERRCODE = 'BK003';
  END IF;
  SELECT l.account_id INTO bad FROM books.lines l JOIN books.accounts a USING (account_id) JOIN books.bookings k USING (booking_id)
    WHERE l.booking_id = b AND (l.payment_id IS DISTINCT FROM k.payment_id
      OR (a.kind = 'customer' AND k.payment_id IS NULL AND k.step NOT IN ('first-money','close-account','correct')))
    LIMIT 1;
  IF bad IS NOT NULL THEN
    RAISE EXCEPTION 'a line on account % does not name the payment of its booking', bad USING ERRCODE = 'BK014';
  END IF;
  SELECT l.account_id INTO bad FROM books.lines l JOIN books.accounts a USING (account_id) LEFT JOIN books.items i USING (item_id)
    WHERE l.booking_id = b AND (
      (a.kind IN ('payable','suspense','exposure','former-holder')) <> (l.item_id IS NOT NULL)
      OR (l.item_id IS NOT NULL AND (i.account_id <> l.account_id OR i.payment_id IS DISTINCT FROM l.payment_id)))
    LIMIT 1;
  IF bad IS NOT NULL THEN
    RAISE EXCEPTION 'a line on account % lacks its item or names a wrong one', bad USING ERRCODE = 'BK010';
  END IF;
  SELECT a.account_id INTO bad FROM books.accounts a
    WHERE a.kind = 'customer'
      AND a.account_id IN (SELECT account_id FROM books.lines WHERE booking_id = b)
      AND (SELECT sum(CASE l.side WHEN 'credit' THEN l.amount ELSE -l.amount END)
             FROM books.lines l WHERE l.account_id = a.account_id) < 0
    LIMIT 1;
  IF bad IS NOT NULL THEN
    RAISE EXCEPTION 'account % would be below zero', bad USING ERRCODE = 'BK004';
  END IF;
  SELECT i.item_id INTO bad FROM books.items i JOIN books.accounts a USING (account_id)
    WHERE i.item_id IN (SELECT item_id FROM books.lines WHERE booking_id = b)
      AND (SELECT sum(CASE WHEN (l.side = 'credit') = (a.kind <> 'exposure') THEN l.amount ELSE -l.amount END)
             FROM books.lines l WHERE l.item_id = i.item_id) < 0
    LIMIT 1;
  IF bad IS NOT NULL THEN
    RAISE EXCEPTION 'item % would be below zero', bad USING ERRCODE = 'BK011';
  END IF;
  RETURN NULL;
END $$;
CREATE CONSTRAINT TRIGGER booking_has_lines AFTER INSERT ON books.bookings
  DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION books.booking_is_right();
CREATE CONSTRAINT TRIGGER lines_add_up AFTER INSERT ON books.lines
  DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION books.booking_is_right();

-- True if a correction undoes this booking whole and counts itself. A correction of only a part frees nothing.
CREATE FUNCTION books.is_undone(b text) RETURNS boolean LANGUAGE plpgsql STABLE AS $$
DECLARE c text;
BEGIN
  SELECT booking_id INTO c FROM books.bookings WHERE corrects = b;
  RETURN c IS NOT NULL
    AND NOT EXISTS (SELECT 1 FROM books.lines WHERE booking_id IN (b, c) GROUP BY account_id, item_id
      HAVING sum(CASE side WHEN 'credit' THEN amount ELSE -amount END) <> 0)
    AND NOT books.is_undone(c);
END $$;

-- What counts once. A booking that is undone no longer counts, so the right one can follow it (BOK-02, STK-01). A correction belongs
-- to the payment of the booking that it names. The tests then look at that booking, because a correction of a correction makes it
-- count again.
CREATE FUNCTION books.only_once() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE twice text; k books.bookings := NEW;
BEGIN
  WHILE k.corrects IS NOT NULL LOOP
    SELECT * INTO k FROM books.bookings WHERE booking_id = k.corrects;
  END LOOP;
  IF NEW.payment_id IS DISTINCT FROM k.payment_id THEN
    RAISE EXCEPTION 'correction % names another payment than the booking', NEW.booking_id USING ERRCODE = 'BK015';
  END IF;
  WITH counted AS (
    SELECT b.* FROM books.bookings b
      WHERE (b.payment_id = k.payment_id OR b.outside_id = k.outside_id) AND NOT books.is_undone(b.booking_id))
  SELECT what INTO twice FROM (
    SELECT 'debit of the payment' AS what, count(*) AS n FROM counted WHERE payment_id = k.payment_id AND step = 'send'
    UNION ALL SELECT 'settlement of the payment', count(*) FROM counted
      WHERE payment_id = k.payment_id AND step IN ('settle','settle-after-reject')
    UNION ALL SELECT 'arrival of the payment', count(*) FROM counted
      WHERE payment_id = k.payment_id AND step IN ('credit-payee','to-suspense')
    UNION ALL SELECT 'end of the payable', count(*) FROM counted
      WHERE payment_id = k.payment_id AND step IN ('settle','reject','reject-after-give-back')
    UNION ALL SELECT 'booking of the ID from outside', count(*) FROM counted WHERE outside_id = k.outside_id
    -- First money counts once for each account of a customer, whatever its ID is (BOK-03).
    UNION ALL SELECT 'first money', max(n) FROM (
      SELECT count(DISTINCT b.booking_id) AS n FROM books.bookings b JOIN books.lines l USING (booking_id) JOIN books.accounts a USING (account_id)
        WHERE k.step = 'first-money' AND b.step = 'first-money' AND a.kind = 'customer' AND NOT books.is_undone(b.booking_id)
          AND l.account_id IN (SELECT account_id FROM books.lines WHERE booking_id = k.booking_id)
        GROUP BY l.account_id) f
  ) x WHERE n > 1 LIMIT 1;
  IF twice IS NOT NULL THEN
    RAISE EXCEPTION 'a second %', twice USING ERRCODE = 'BK006';
  END IF;
  RETURN NULL;
END $$;
CREATE CONSTRAINT TRIGGER only_once AFTER INSERT ON books.bookings
  DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION books.only_once();

-- For one payment the payer never gets back more than was debited, and the payee never more than arrived, whatever the booking
-- is called and also if the money goes to a former holder.
CREATE FUNCTION books.not_too_much() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE given numeric; most numeric;
BEGIN
  IF NEW.payment_id IS NULL THEN RETURN NULL; END IF;
  SELECT 0 INTO most FROM payments.orders WHERE payment_id = NEW.payment_id;
  IF NOT FOUND THEN
    SELECT amount INTO most FROM payments.received WHERE payment_id = NEW.payment_id;
    IF NOT FOUND THEN
      RAISE EXCEPTION 'payment % is not known', NEW.payment_id USING ERRCODE = 'BK007';
    END IF;
  END IF;
  SELECT coalesce(sum(CASE l.side WHEN 'credit' THEN l.amount ELSE -l.amount END), 0) INTO given
    FROM books.lines l JOIN books.accounts a USING (account_id)
    WHERE l.payment_id = NEW.payment_id AND a.kind IN ('customer','former-holder');
  IF given > most THEN
    RAISE EXCEPTION 'payment % would give more than it may', NEW.payment_id USING ERRCODE = 'BK005';
  END IF;
  RETURN NULL;
END $$;
CREATE CONSTRAINT TRIGGER not_too_much AFTER INSERT ON books.lines
  DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION books.not_too_much();

-- Messages -------------------------------------------------------------------------------------------------

CREATE TABLE messages.outgoing (
  message_id        public.opaque_id PRIMARY KEY,
  link_id           public.opaque_id NOT NULL,
  kind              text NOT NULL,
  subject_id        public.opaque_id NOT NULL,
  bytes             bytea NOT NULL,
  last_window       instant,
  signature         bytea,
  key_fingerprint   bytea,
  mark              text NOT NULL CHECK (mark IN ('ready','about-to-send','receipt-proven','proven-not-left','not-delivered-any-more')),
  state_number      bigint NOT NULL DEFAULT 1,
  -- Nothing leaves without a signature.
  CHECK (mark IN ('ready','not-delivered-any-more') OR (signature IS NOT NULL AND key_fingerprint IS NOT NULL))
);
CREATE TABLE messages.tries (
  message_id        public.opaque_id NOT NULL REFERENCES messages.outgoing (message_id),
  try               integer NOT NULL CHECK (try > 0),
  start_number      bigint NOT NULL REFERENCES evidence.starts (start_number),
  at                public.instant NOT NULL,
  PRIMARY KEY (message_id, try)
);
CREATE UNIQUE INDEX one_instruction ON messages.outgoing (subject_id) WHERE kind = 'instruction';

CREATE TABLE messages.incoming (
  arrival_id        public.opaque_id PRIMARY KEY,
  link_id           public.opaque_id NOT NULL,
  arrived_at        public.instant NOT NULL,
  bytes             bytea NOT NULL,
  signature         bytea,                  -- missing or wrong ones are kept too, as isolated
  key_fingerprint   bytea,
  service           text, sender text, receiver text, message_id text,
  state             text NOT NULL CHECK (state IN ('stored','passed','worked-on','isolated','closed-as-repeat','closed-without-effect')),
  isolated_for      text,
  answer            bytea,
  state_number      bigint NOT NULL DEFAULT 1,
  CHECK (state NOT IN ('passed','worked-on') OR (service IS NOT NULL AND sender IS NOT NULL AND receiver IS NOT NULL AND message_id IS NOT NULL
         AND signature IS NOT NULL AND key_fingerprint IS NOT NULL)),
  CHECK (state <> 'isolated' OR isolated_for IS NOT NULL)
);
CREATE UNIQUE INDEX one_passed ON messages.incoming (service, sender, receiver, message_id) WHERE state IN ('passed','worked-on');

-- Work -----------------------------------------------------------------------------------------------------

-- The answer to each change that the bank decided, done or refused by a rule, so that a repeat gets the same one. A call that ended
-- before the rule is not here, and its ID stays free.
CREATE TABLE work.calls (
  person_id         public.opaque_id NOT NULL,
  call_id           text NOT NULL CHECK (call_id ~ '^[A-Za-z0-9_-]{16,64}$'),
  operation         text NOT NULL,
  content_check     bytea NOT NULL CHECK (octet_length(content_check) = 32),
  event_number      bigint NOT NULL REFERENCES evidence.events (number),
  status            smallint NOT NULL,
  answer            bytea,
  PRIMARY KEY (person_id, call_id)
);

CREATE TABLE work.due_steps (
  step_id           public.opaque_id PRIMARY KEY,
  rule              text NOT NULL,
  subject_id        public.opaque_id NOT NULL,
  due_at            public.instant NOT NULL,
  job_kind          text CHECK (job_kind IN ('day-start','cut-comparison','customer-comparison','retention')),
  only_compliance   boolean NOT NULL DEFAULT false,
  owner_id          opaque_id,
  state             text NOT NULL CHECK (state IN ('waiting','given-to-worker','done','ended')),
  last_event        bigint,                 -- for a job: the last event that it covers
  result            jsonb,
  UNIQUE (rule, subject_id, due_at)
);
CREATE INDEX due_next ON work.due_steps (due_at, rule) WHERE state IN ('waiting','given-to-worker');

-- When the content of a record may go. The list for the removers is stored with an event of its own and carries its number, so it
-- reaches the last event at that moment. If another event has come since, nothing is deleted before a new list.
CREATE TABLE work.retention (
  subject_kind      text NOT NULL CHECK (subject_kind IN ('event','call','prepared','terms','consent','session','sign-in')),
  subject_id        text NOT NULL,
  ends_at           public.instant NOT NULL,
  held              boolean NOT NULL DEFAULT false,
  PRIMARY KEY (subject_kind, subject_id)
);
CREATE TABLE work.removal_lists (
  list_id           public.opaque_id PRIMARY KEY,
  event_number      bigint NOT NULL UNIQUE REFERENCES evidence.events (number),
  made_at           public.instant NOT NULL
);

-- People ------------------------------------------------------------------------------------------------------

CREATE TABLE people.sign_ins (
  request_id        public.opaque_id PRIMARY KEY,
  kind              text NOT NULL CHECK (kind IN ('screen','program')),
  browser_check     bytea NOT NULL,         -- SHA256 of the cookie that binds it to one browser
  state_check       bytea UNIQUE,           -- SHA256 of the value that has to come back from the provider
  redirect_uri      text,
  code_challenge    text,
  says_agent        boolean NOT NULL DEFAULT false,
  level             text CHECK (level IN ('read','prepare','act')),
  by_agent          boolean,
  code_check        bytea UNIQUE,           -- SHA256 of the code for the program, which counts once
  code_ends_real    timestamptz,            -- the only time here that is of the computer, 60 seconds
  used_at           public.instant,
  CHECK ((kind = 'program') = (redirect_uri IS NOT NULL AND code_challenge IS NOT NULL))
);

CREATE TABLE people.sessions (
  session_id        public.opaque_id PRIMARY KEY,
  person_id         public.opaque_id NOT NULL,
  login_id          public.opaque_id NOT NULL,
  kind              text NOT NULL CHECK (kind IN ('screen','program')),
  level             text NOT NULL CHECK (level IN ('read','prepare','act')),
  by_agent          boolean NOT NULL,
  secret_check      bytea NOT NULL UNIQUE,  -- SHA256 of the token or the cookie
  started_at        public.instant NOT NULL,
  last_used_at      public.instant NOT NULL,
  ends_at_latest    public.instant,
  ended_at          public.instant,
  end_reason        text,
  CHECK (kind = 'program' OR (level = 'act' AND NOT by_agent AND ends_at_latest IS NULL)),
  CHECK (kind = 'screen' OR ends_at_latest IS NOT NULL)
);

-- Removal -----------------------------------------------------------------------------------------------------

-- The only way in which the content of an event goes. It needs a list that reaches the last event, an end that has passed and no
-- hold. The time comes from the caller, as everywhere.
CREATE FUNCTION evidence.remove_event(list public.opaque_id, wanted bigint, now public.instant) RETURNS void LANGUAGE plpgsql
  SECURITY DEFINER SET search_path = pg_catalog AS $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM work.removal_lists l JOIN evidence.numbers n ON n.last_event = l.event_number WHERE l.list_id = list) THEN
    RAISE EXCEPTION 'list % does not reach the last event', list USING ERRCODE = 'BK012';
  END IF;
  IF NOT EXISTS (SELECT 1 FROM work.retention WHERE subject_kind = 'event' AND subject_id = wanted::text AND ends_at <= now AND NOT held) THEN
    RAISE EXCEPTION 'event % has to stay', wanted USING ERRCODE = 'BK013';
  END IF;
  UPDATE evidence.events SET removed_at = now, start_number = NULL, kind = NULL, occurred_at = NULL, recorded_at = NULL, person_id = NULL,
    session_id = NULL, level = NULL, by_program = NULL, by_agent = NULL, subject_id = NULL, content = NULL
    WHERE number = wanted AND removed_at IS NULL;
END $$;
REVOKE ALL ON FUNCTION evidence.remove_event(public.opaque_id, bigint, public.instant) FROM PUBLIC;

-- Rights ------------------------------------------------------------------------------------------------------
-- The keeper makes the users. bank_app is the bank program. bank_record is the recorder, bank_job the worker, bank_judge the reader
-- of the judge, bank_remove the remover, bank_change the program that changes tables.

GRANT USAGE ON SCHEMA books, payments, messages, evidence, work, people TO bank_app, bank_judge;
GRANT SELECT ON ALL TABLES IN SCHEMA books, payments, messages, evidence, work, people TO bank_app;
GRANT USAGE ON SCHEMA evidence TO bank_record, bank_remove, bank_job;
GRANT SELECT ON evidence.events, evidence.numbers, evidence.belongs TO bank_record;
-- The worker sees no session, no call and no consent, and of the rest only the columns that its jobs need.
GRANT USAGE ON SCHEMA books, payments, messages, work TO bank_job;
GRANT SELECT ON ALL TABLES IN SCHEMA books TO bank_job;
GRANT SELECT ON payments.holds, work.due_steps, work.retention TO bank_job;
GRANT SELECT (number, kind, occurred_at, subject_id, content) ON evidence.events TO bank_job;
GRANT SELECT (payment_id, account_id, recorded_at, amount, accepted_at, received_on, last_window, state, in_doubt, held, given_back)
  ON payments.orders TO bank_job;
GRANT SELECT (payment_id, settlement_id, arrival_id, amount, settled_on) ON payments.received TO bank_job;
GRANT SELECT (message_id, link_id, kind, subject_id, last_window, mark) ON messages.outgoing TO bank_job;
GRANT SELECT (arrival_id, link_id, arrived_at, bytes, service, sender, message_id, state) ON messages.incoming TO bank_job;
-- The judge sees no check value of a token, a code, a cookie or a state, and no proof (OPS-05).
GRANT SELECT ON ALL TABLES IN SCHEMA books, messages, evidence, work TO bank_judge;
GRANT SELECT ON payments.orders, payments.holds, payments.received, payments.prepared, payments.terms TO bank_judge;
GRANT SELECT (consent_id, terms_id, session_id, began_at, given, answered_at) ON payments.consents TO bank_judge;
GRANT SELECT (session_id, person_id, login_id, kind, level, by_agent, started_at, last_used_at, ends_at_latest, ended_at, end_reason) ON people.sessions TO bank_judge;
GRANT USAGE ON SCHEMA work TO bank_remove;
GRANT SELECT ON work.retention, work.removal_lists TO bank_remove;
GRANT EXECUTE ON FUNCTION evidence.remove_event(public.opaque_id, bigint, public.instant) TO bank_remove;
-- The other tables with an end get such a function each, in the same form.

GRANT INSERT ON evidence.events, evidence.starts, books.accounts, books.bookings, books.items, books.lines, payments.prepared, payments.terms,
  payments.consents, payments.orders, payments.received, payments.holds, messages.outgoing, messages.tries, messages.incoming, work.calls,
  work.due_steps, work.retention, work.removal_lists, people.sign_ins, people.sessions TO bank_app;
-- Only what First-Release-Data marks S can change, and only the columns that change. Nobody but the trigger above moves last_event.
GRANT UPDATE (up_to) ON evidence.outside TO bank_app;
GRANT UPDATE (state, state_number) ON books.accounts TO bank_app;
GRANT UPDATE (owner_id) ON books.items TO bank_app;
GRANT UPDATE (prepared_by, draft, opened_in, name_check_id, ends_at, state_number) ON payments.prepared TO bank_app;
GRANT UPDATE (given, proof_id, answered_at) ON payments.consents TO bank_app;
GRANT UPDATE (state, in_doubt, held, given_back, accepted_at, received_on, last_window, result, state_number) ON payments.orders TO bank_app;
GRANT UPDATE (ended_at) ON payments.holds TO bank_app;
GRANT UPDATE (signature, key_fingerprint, mark, state_number) ON messages.outgoing TO bank_app;
GRANT UPDATE (state, isolated_for, answer, service, sender, receiver, message_id, state_number) ON messages.incoming TO bank_app;
GRANT UPDATE (state, owner_id, last_event, result) ON work.due_steps TO bank_app;
GRANT UPDATE (ends_at, held) ON work.retention TO bank_app;
GRANT UPDATE (state_check, level, by_agent, code_check, code_ends_real, used_at) ON people.sign_ins TO bank_app;
GRANT UPDATE (last_used_at, ended_at, end_reason) ON people.sessions TO bank_app;
