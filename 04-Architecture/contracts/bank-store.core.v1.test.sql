-- Tries of bank-store.core.v1.sql. Run it in an empty database after the core, as the keeper:
--   psql -v ON_ERROR_STOP=1 -f bank-store.core.v1.sql -f bank-store.core.v1.test.sql
-- It needs the users bank_app, bank_record, bank_job, bank_judge, bank_remove and bank_change. Each try runs as the user it names. A
-- right step has to pass, a wrong one has to be refused with the expected code. It stops at the first that does something else.
CREATE SCHEMA test;
GRANT USAGE ON SCHEMA test TO bank_app, bank_record, bank_job, bank_judge, bank_remove;

INSERT INTO evidence.belongs VALUES (true, 'run_1', 'BE');

-- A right event with the next number. The caller can spoil one part of it.
CREATE FUNCTION test.event(kind text, spoil text DEFAULT '') RETURNS bigint LANGUAGE plpgsql AS $$
DECLARE n bigint; prev bytea; c bytea; cc bytea; cv bytea; id text;
BEGIN
  SELECT last_event + 1 INTO n FROM evidence.numbers;
  SELECT coalesce((SELECT check_value FROM evidence.events WHERE number = n - 1), decode(repeat('00', 32), 'hex')) INTO prev;
  IF spoil = 'gap' THEN n := n + 1; ELSIF spoil = 'used' THEN n := n - 1; END IF;
  IF spoil = 'chain' THEN prev := sha256('x'); END IF;
  id := 'evt_' || n || kind;
  c := convert_to(format('{"run":"%s","party":"%s","number":%s,"eventId":"%s","kind":"%s"}', CASE spoil WHEN 'run' THEN 'run_2' ELSE 'run_1' END,
    CASE spoil WHEN 'party' THEN 'FR' ELSE 'BE' END, CASE spoil WHEN 'content' THEN n + 7 ELSE n END, id, kind), 'UTF8');
  cc := sha256(c); cv := evidence.check_of(prev, n, id, cc);
  IF spoil = 'value' THEN cv := sha256('x'); END IF;
  INSERT INTO evidence.events (number, event_id, form, start_number, kind, occurred_at, recorded_at, by_program, by_agent, subject_id, content,
    content_check, previous_check, check_value) VALUES (n, id, 1, 1, kind, 1000, 1000, false, false, 'x', c, cc, prev, cv);
  RETURN n;
END $$;

-- One booking with its event. Lines: account, side, amount, item. A new item is made if it is not there.
CREATE FUNCTION test.book(id text, step text, payment text, outside text, lines text[][], corrects text DEFAULT NULL, casus text DEFAULT NULL,
  of_lines text DEFAULT 'same') RETURNS void
  LANGUAGE plpgsql AS $$
DECLARE i integer; n bigint := test.event(step);
BEGIN
  INSERT INTO books.bookings VALUES (id, n, step, 'BOK-01', payment, casus, outside, '2027-03-02', corrects);
  FOR i IN 1 .. coalesce(array_length(lines, 1), 0) LOOP
    IF lines[i][4] <> '' AND NOT EXISTS (SELECT 1 FROM books.items WHERE item_id = lines[i][4]) THEN
      INSERT INTO books.items VALUES (lines[i][4], lines[i][1], payment, step, id);
    END IF;
    INSERT INTO books.lines VALUES (id, i, lines[i][1], lines[i][2], lines[i][3]::bigint, CASE of_lines WHEN 'same' THEN payment ELSE nullif(of_lines, '') END, nullif(lines[i][4], ''), '2027-03-02');
  END LOOP;
END $$;

-- An order with everything before it.
CREATE FUNCTION test.order(p text, consent text, wanted_state text DEFAULT 'accepted', prepared text DEFAULT NULL, key text DEFAULT NULL) RETURNS void
  LANGUAGE plpgsql AS $$
DECLARE pr text := coalesce(prepared, 'prp_' || p); BEGIN
  PERFORM test.event('order');
  IF prepared IS NULL THEN
    INSERT INTO payments.prepared VALUES (pr, 'c1', coalesce(key, 'key-' || p), 'agent', '{}', 'ses_1', 'chk_1', 9000);
    INSERT INTO payments.terms VALUES ('trm_' || p, pr, 'ses_1', 'chk_1', 'page', sha256('page'), 1000);
  END IF;
  IF consent IS NOT NULL AND NOT EXISTS (SELECT 1 FROM payments.consents WHERE consent_id = consent) THEN
    INSERT INTO payments.consents VALUES (consent, 'trm_' || coalesce(substr(prepared, 5), p), 'ses_1', sha256(convert_to(consent, 'UTF8')), 1000, true, 'proof_' || consent, 1000);
  END IF;
  INSERT INTO payments.orders (payment_id, customer_id, order_key, prepared_id, terms_id, login_id, recorded_at, account_id, payee_name, payee_number,
    amount_entered, amount, consent_id, accepted_at, received_on, last_window, state, result)
    VALUES (p, 'c1', coalesce(key, 'key-' || p), pr, 'trm_' || coalesce(substr(prepared, 5), p), 'log_1', 1000, 'anna', 'Marc Petit', 'FR76', '50.00', 5000,
    consent, 1000, '2027-03-02', 2000, wanted_state, CASE wanted_state WHEN 'refused' THEN 'NOT_AUTHORISED' END);
END $$;

CREATE TABLE test.results (nr serial, name text, wanted text, got text);
GRANT ALL ON test.results, test.results_nr_seq TO bank_app, bank_record, bank_job, bank_judge, bank_remove;

-- Runs one step alone and tests the constraints at its end. wanted: 'pass' or the code of the refusal.
CREATE PROCEDURE test.try(name text, wanted text, step text, who text DEFAULT 'bank_app') LANGUAGE plpgsql AS $$
DECLARE got text := 'pass'; words text := '';
BEGIN
  BEGIN
    EXECUTE format('SET LOCAL ROLE %I', who);
    EXECUTE step;
    SET CONSTRAINTS ALL IMMEDIATE;
    SET CONSTRAINTS ALL DEFERRED;
    IF wanted <> 'pass' THEN RAISE EXCEPTION USING ERRCODE = 'TT000'; END IF;
  EXCEPTION WHEN OTHERS THEN
    got := CASE SQLSTATE WHEN 'TT000' THEN 'pass' ELSE SQLSTATE END; words := SQLERRM;
  END;
  RESET ROLE;
  INSERT INTO test.results (name, wanted, got) VALUES (name, wanted, got);
  IF got <> wanted THEN RAISE EXCEPTION 'try "%": wanted %, got % (%)', name, wanted, got, words; END IF;
END $$;

-- The start of run 1 at BE, and a payment that arrives at the same store, so that both sides are tried.
CALL test.try('start and accounts', 'pass', $q$ INSERT INTO evidence.starts VALUES (1, 1000); SELECT test.event('open');
  INSERT INTO books.accounts SELECT k, CASE k WHEN 'anna' THEN 'BE49' END, CASE k WHEN 'anna' THEN 'customer' ELSE k END,
    CASE k WHEN 'anna' THEN 'c1' END, 'open', 1000 FROM unnest(ARRAY['anna','settlement','payable','suspense','exposure','former-holder','simulated-funding']) k $q$);
CALL test.try('opening position', 'pass', $q$ SELECT test.book('b1', 'funding', NULL, 'fun_1', '{{settlement,debit,100000,""},{simulated-funding,credit,100000,""}}') $q$);
CALL test.try('first money', 'pass', $q$ SELECT test.book('b2', 'first-money', NULL, 'fm_1', '{{simulated-funding,debit,20000,""},{anna,credit,20000,""}}') $q$);
CALL test.try('first money twice', 'BK006', $q$ SELECT test.book('x', 'first-money', NULL, 'fm_1', '{{simulated-funding,debit,1,""},{anna,credit,1,""}}') $q$);
CALL test.try('first money again under another ID', 'BK006', $q$ SELECT test.book('x', 'first-money', NULL, 'fm_2', '{{simulated-funding,debit,20000,""},{anna,credit,20000,""}}') $q$);
CALL test.try('money for a customer called funding', 'BK014', $q$ SELECT test.book('x', 'funding', NULL, 'fun_9', '{{simulated-funding,debit,20000,""},{anna,credit,20000,""}}') $q$);
CALL test.try('a part of the first money corrected, then first money again', 'BK006', $q$
  SELECT test.book('x1', 'correct', NULL, NULL, '{{anna,debit,1,""},{simulated-funding,credit,1,""}}', 'b2', 'cas_1');
  SELECT test.book('x', 'first-money', NULL, 'fm_2', '{{simulated-funding,debit,20000,""},{anna,credit,20000,""}}') $q$);
CALL test.try('the correction of the first money corrected, so both count', 'BK006', $q$
  SELECT test.book('x1', 'correct', NULL, NULL, '{{anna,debit,20000,""},{simulated-funding,credit,20000,""}}', 'b2', 'cas_1');
  SELECT test.book('x2', 'first-money', NULL, 'fm_2', '{{simulated-funding,debit,20000,""},{anna,credit,20000,""}}');
  SELECT test.book('x3', 'correct', NULL, NULL, '{{simulated-funding,debit,20000,""},{anna,credit,20000,""}}', 'x1', 'cas_1') $q$);
CALL test.try('funding without its ID', '23514', $q$ SELECT test.book('x', 'funding', NULL, NULL, '{{settlement,debit,1,""},{simulated-funding,credit,1,""}}') $q$);
CALL test.try('order with a hold', 'pass', $q$ SELECT test.order('pay_1', 'con_1'); INSERT INTO payments.holds VALUES ('pay_1', 'anna', 5000, 1000) $q$);
CALL test.try('second hold', '23505', $q$ INSERT INTO payments.holds VALUES ('pay_1', 'anna', 5000, 1000) $q$);
CALL test.try('second order from one entry', '23505', $q$ SELECT test.order('pay_1b', 'con_1b', 'accepted', 'prp_pay_1', 'another-key') $q$);
CALL test.try('order key used again', '23505', $q$ SELECT test.order('pay_1c', 'con_1c', 'accepted', NULL, 'key-pay_1') $q$);
CALL test.try('consent used again, accepted', '23505', $q$ SELECT test.order('pay_1d', 'con_1') $q$);
CALL test.try('consent used again, recorded as refused', 'pass', $q$ SELECT test.order('pay_1e', 'con_1', 'refused') $q$);
CALL test.try('accepted without a consent', '23514', $q$ SELECT test.order('pay_1f', NULL) $q$);
CALL test.try('sending', 'pass', $q$ UPDATE payments.holds SET ended_at = 1500 WHERE payment_id = 'pay_1'; UPDATE payments.orders SET state = 'sent' WHERE payment_id = 'pay_1';
  SELECT test.book('b3', 'send', 'pay_1', NULL, '{{anna,debit,5000,""},{payable,credit,5000,i1}}');
  INSERT INTO messages.outgoing (message_id, link_id, kind, subject_id, bytes, last_window, mark) VALUES ('m1', 'l', 'instruction', 'pay_1', 'x', 2000, 'ready') $q$);
CALL test.try('second debit', 'BK006', $q$ SELECT test.book('x', 'send', 'pay_1', NULL, '{{anna,debit,5000,""},{payable,credit,5000,i1}}') $q$);
CALL test.try('second debit after a correction of one cent', 'BK006', $q$ SELECT test.book('x1', 'correct', 'pay_1', NULL, '{{settlement,debit,1,""},{simulated-funding,credit,1,""}}', 'b3', 'cas_1');
  SELECT test.book('x', 'send', 'pay_1', NULL, '{{anna,debit,5000,""},{payable,credit,5000,i1}}') $q$);
CALL test.try('second debit after a correction of a part', 'BK006', $q$ SELECT test.book('x1', 'correct', 'pay_1', NULL, '{{payable,debit,1,i1},{anna,credit,1,""}}', 'b3', 'cas_1');
  SELECT test.book('x', 'send', 'pay_1', NULL, '{{anna,debit,5000,""},{payable,credit,5000,i1}}') $q$);
CALL test.try('a correction without the payment of the booking', 'BK015', $q$ SELECT test.book('x', 'correct', NULL, NULL, '{{settlement,debit,1,""},{simulated-funding,credit,1,""}}', 'b3', 'cas_1') $q$);
CALL test.try('second instruction', '23505', $q$ INSERT INTO messages.outgoing (message_id, link_id, kind, subject_id, bytes, mark) VALUES ('m2', 'l', 'instruction', 'pay_1', 'x', 'ready') $q$);
CALL test.try('about to send without a signature', '23514', $q$ UPDATE messages.outgoing SET mark = 'about-to-send' WHERE message_id = 'm1' $q$);
CALL test.try('about to send, and the first try', 'pass', $q$ UPDATE messages.outgoing SET signature = 's', key_fingerprint = 'k', mark = 'about-to-send' WHERE message_id = 'm1';
  INSERT INTO messages.tries VALUES ('m1', 1, 1, 1600) $q$);
CALL test.try('lines that differ', 'BK003', $q$ SELECT test.book('x', 'settle', 'pay_1', 'stl_1', '{{payable,debit,5000,i1},{settlement,credit,4999,""}}') $q$);
CALL test.try('booking without lines', 'BK003', $q$ SELECT test.book('x', 'settle', 'pay_1', 'stl_1', '{}') $q$);
CALL test.try('payable without its item', 'BK010', $q$ SELECT test.book('x', 'settle', 'pay_1', 'stl_1', '{{payable,debit,5000,""},{settlement,credit,5000,""}}') $q$);
CALL test.try('settlement without its ID', '23514', $q$ SELECT test.book('x', 'settle', 'pay_1', NULL, '{{payable,debit,5000,i1},{settlement,credit,5000,""}}') $q$);
CALL test.try('settlement without its payment', '23514', $q$ SELECT test.book('x', 'settle', NULL, 'stl_1', '{{payable,debit,5000,i1},{settlement,credit,5000,""}}') $q$);
CALL test.try('settlement', 'pass', $q$ SELECT test.book('b4', 'settle', 'pay_1', 'stl_1', '{{payable,debit,5000,i1},{settlement,credit,5000,""}}') $q$);
CALL test.try('settled again under another ID', 'BK011', $q$ SELECT test.book('x', 'settle', 'pay_1', 'stl_2', '{{payable,debit,5000,i1},{settlement,credit,5000,""}}') $q$);
CALL test.try('settled again from an account without items', 'BK006', $q$ SELECT test.book('x', 'settle-after-reject', 'pay_1', 'stl_2', '{{simulated-funding,debit,5000,""},{settlement,credit,5000,""}}', NULL, 'cas_1') $q$);
CALL test.try('one ID for two payments', 'BK006', $q$ SELECT test.order('pay_2', 'con_2'); SELECT test.book('x1', 'send', 'pay_2', NULL, '{{anna,debit,5000,""},{payable,credit,5000,i2}}');
  SELECT test.book('x', 'settle', 'pay_2', 'stl_1', '{{payable,debit,5000,i2},{settlement,credit,5000,""}}') $q$);
CALL test.try('an item below zero while its account is not', 'BK011', $q$ SELECT test.order('pay_2', 'con_2'); SELECT test.book('x1', 'send', 'pay_2', NULL, '{{anna,debit,5000,""},{payable,credit,5000,i2}}');
  SELECT test.book('x', 'reject-after-give-back', 'pay_1', NULL, '{{payable,debit,5000,i1},{exposure,credit,5000,e1}}') $q$);
CALL test.try('refund of a settled payment', 'pass', $q$ SELECT test.book('b5', 'give-back', 'pay_1', NULL, '{{exposure,debit,5000,e1},{anna,credit,5000,""}}') $q$);
CALL test.try('refund again', 'BK005', $q$ SELECT test.book('x', 'give-back', 'pay_1', NULL, '{{exposure,debit,5000,e1},{anna,credit,5000,""}}') $q$);
CALL test.try('refund again without the payment on its lines', 'BK014', $q$ SELECT test.book('x', 'give-back', 'pay_1', NULL, '{{simulated-funding,debit,5000,""},{anna,credit,5000,""}}', NULL, NULL, '') $q$);
CALL test.try('refund again, to a former holder', 'BK005', $q$ SELECT test.book('x', 'give-back', 'pay_1', NULL, '{{exposure,debit,5000,e1},{former-holder,credit,5000,f1}}') $q$);
CALL test.try('a correction, and then the right booking', 'pass', $q$ SELECT test.book('b6', 'correct', 'pay_1', NULL, '{{settlement,debit,5000,""},{payable,credit,5000,i1}}', 'b4', 'cas_1');
  SELECT test.book('b7', 'settle', 'pay_1', 'stl_3', '{{payable,debit,5000,i1},{settlement,credit,5000,""}}') $q$);
CALL test.try('the correction corrected, so both settlements count', 'BK011', $q$ SELECT test.book('x', 'correct', 'pay_1', NULL, '{{payable,debit,5000,i1},{settlement,credit,5000,""}}', 'b6', 'cas_1') $q$);
CALL test.try('one booking corrected twice', '23505', $q$ SELECT test.book('x', 'correct', 'pay_1', NULL, '{{settlement,debit,5000,""},{payable,credit,5000,i1}}', 'b4', 'cas_1') $q$);
CALL test.try('money for an unknown payment', 'BK007', $q$ SELECT test.book('x', 'credit-payee', 'pay_9', 'stl_9', '{{settlement,debit,5000,""},{anna,credit,5000,""}}') $q$);
CALL test.try('an arrival into suspense', 'pass', $q$ SELECT test.event('arrive'); INSERT INTO payments.received VALUES ('in_1', 'stl_7', 'arr_1', 3000, 'Luc', 'FR1', 'Anna', 'BE49', '2027-03-02');
  SELECT test.book('b8', 'to-suspense', 'in_1', 'stl_7', '{{settlement,debit,3000,""},{suspense,credit,3000,s1}}') $q$);
CALL test.try('the arrival credited as well', 'BK006', $q$ SELECT test.book('x', 'credit-payee', 'in_1', 'stl_8', '{{settlement,debit,3000,""},{anna,credit,3000,""}}') $q$);
CALL test.try('out of suspense', 'pass', $q$ SELECT test.book('b9', 'from-suspense', 'in_1', NULL, '{{suspense,debit,3000,s1},{anna,credit,3000,""}}') $q$);
CALL test.try('out of suspense again', 'BK011', $q$ SELECT test.book('x', 'from-suspense', 'in_1', NULL, '{{suspense,debit,3000,s1},{anna,credit,3000,""}}') $q$);
CALL test.try('the payee paid again from an exposure', 'BK005', $q$ SELECT test.book('x', 'credit-doubtful', 'in_1', NULL, '{{exposure,debit,3000,e2},{anna,credit,3000,""}}', NULL, 'cas_2') $q$);
CALL test.try('customer below zero', 'BK004', $q$ SELECT test.order('pay_2', 'con_2'); SELECT test.book('x', 'send', 'pay_2', NULL, '{{anna,debit,900000,""},{payable,credit,900000,i2}}') $q$);
CALL test.try('a proven settlement before its cover is booked, and then the cover', 'pass', $q$ INSERT INTO books.accounts VALUES ('luc', 'BE50', 'customer', 'c2', 'open', 1000);
  SELECT test.book('b10', 'first-money', NULL, 'fm_3', '{{simulated-funding,debit,200000,""},{luc,credit,200000,""}}');
  SELECT test.order('pay_3', 'con_3'); SELECT test.book('b11', 'send', 'pay_3', NULL, '{{luc,debit,150000,""},{payable,credit,150000,i3}}');
  SELECT test.book('b12', 'settle', 'pay_3', 'stl_10', '{{payable,debit,150000,i3},{settlement,credit,150000,""}}'); SET CONSTRAINTS ALL IMMEDIATE; SET CONSTRAINTS ALL DEFERRED;
  INSERT INTO payments.received VALUES ('in_2', 'stl_11', 'arr_4', 150000, 'Marc', 'FR2', 'Luc', 'BE50', '2027-03-02');
  SELECT test.book('b13', 'credit-payee', 'in_2', 'stl_11', '{{settlement,debit,150000,""},{luc,credit,150000,""}}') $q$);
-- Events
CALL test.try('a number left out', 'BK001', $q$ SELECT test.event('x', 'gap') $q$);
CALL test.try('a number used again', 'BK001', $q$ SELECT test.event('x', 'used') $q$);
CALL test.try('a broken chain', 'BK002', $q$ SELECT test.event('x', 'chain') $q$);
CALL test.try('a wrong check value', 'BK008', $q$ SELECT test.event('x', 'value') $q$);
CALL test.try('content that names another number', 'BK009', $q$ SELECT test.event('x', 'content') $q$);
CALL test.try('an event of another run', 'BK009', $q$ SELECT test.event('x', 'run') $q$);
CALL test.try('an event of another party', 'BK009', $q$ SELECT test.event('x', 'party') $q$);
CALL test.try('the store given to another run', '42501', $q$ UPDATE evidence.belongs SET run = 'run_2' $q$);
CALL test.try('the last number moved by hand', '42501', $q$ UPDATE evidence.numbers SET last_event = 1 $q$);
CALL test.try('an event changed', '42501', $q$ UPDATE evidence.events SET kind = 'x' $q$);
CALL test.try('an event deleted', '42501', $q$ DELETE FROM evidence.events $q$);
CALL test.try('a booking changed', '42501', $q$ UPDATE books.bookings SET step = 'send' $q$);
CALL test.try('the amount of an order changed', '42501', $q$ UPDATE payments.orders SET amount = 1 $q$);
CALL test.try('a message changed', '42501', $q$ UPDATE messages.outgoing SET bytes = 'y' $q$);
CALL test.try('an isolated arrival without a signature', 'pass', $q$ INSERT INTO messages.incoming (arrival_id, link_id, arrived_at, bytes, state, isolated_for) VALUES ('arr_2', 'l', 1000, 'x', 'isolated', 'no-signature') $q$);
CALL test.try('isolated without a reason', '23514', $q$ INSERT INTO messages.incoming (arrival_id, link_id, arrived_at, bytes, state) VALUES ('arr_3', 'l', 1000, 'x', 'isolated') $q$);
CALL test.try('one call ID twice', '23505', $q$ INSERT INTO work.calls SELECT 'anna', 'call-0123456789abc', 'x', sha256('x'), 1, 200 FROM generate_series(1, 2) $q$);
CALL test.try('an agent in a session of a screen', '23514', $q$ INSERT INTO people.sessions VALUES ('s', 'anna', 'l', 'screen', 'act', true, 'x', 1000, 1000) $q$);
CALL test.try('a program without a last end', '23514', $q$ INSERT INTO people.sessions VALUES ('s', 'anna', 'l', 'program', 'read', true, 'x', 1000, 1000) $q$);
-- Users
CALL test.try('the worker reads a session', '42501', $q$ SELECT * FROM people.sessions $q$, 'bank_job');
CALL test.try('the worker writes a booking', '42501', $q$ INSERT INTO books.bookings (booking_id) VALUES ('x') $q$, 'bank_job');
CALL test.try('the worker reads who caused an event', '42501', $q$ SELECT session_id FROM evidence.events $q$, 'bank_job');
CALL test.try('the worker reads which consent an order has', '42501', $q$ SELECT consent_id FROM payments.orders $q$, 'bank_job');
CALL test.try('the worker reads what a comparison needs', 'pass', $q$ SELECT number, content FROM evidence.events; SELECT payment_id, state, amount FROM payments.orders; SELECT bytes FROM messages.incoming $q$, 'bank_job');
CALL test.try('the recorder reads an order', '42501', $q$ SELECT * FROM payments.orders $q$, 'bank_record');
CALL test.try('the judge reads the proof of a consent', '42501', $q$ SELECT proof_id FROM payments.consents $q$, 'bank_judge');
CALL test.try('the judge reads the level of a session', 'pass', $q$ SELECT level, by_agent FROM people.sessions $q$, 'bank_judge');
-- Removal
CALL test.try('an end for event 2, one held, and a list', 'pass', $q$ INSERT INTO work.retention VALUES ('event', '2', 5000, false), ('event', '3', 5000, true);
  INSERT INTO work.removal_lists SELECT 'lst_1', test.event('list'), 6000 $q$);
CALL test.try('removed before its end', 'BK013', $q$ SELECT evidence.remove_event('lst_1', 2, 4000) $q$, 'bank_remove');
CALL test.try('removed while held', 'BK013', $q$ SELECT evidence.remove_event('lst_1', 3, 6000) $q$, 'bank_remove');
CALL test.try('removed by the bank program', '42501', $q$ SELECT evidence.remove_event('lst_1', 2, 6000) $q$);
CALL test.try('removed', 'pass', $q$ SELECT evidence.remove_event('lst_1', 2, 6000) $q$, 'bank_remove');
CALL test.try('the chain still agrees, and the next event fits', 'pass', $q$ SELECT 1 / (count(*) = (SELECT count(*) FROM evidence.events))::int FROM evidence.events e
  LEFT JOIN evidence.events b ON b.number = e.number - 1 WHERE e.check_value = evidence.check_of(coalesce(b.check_value, decode(repeat('00', 32), 'hex')), e.number, e.event_id, e.content_check);
  SELECT test.event('next') $q$);
CALL test.try('removed with a list that is too old', 'BK012', $q$ SELECT evidence.remove_event('lst_1', 2, 6000) $q$, 'bank_remove');

SELECT count(*) FILTER (WHERE wanted = 'pass') AS right_steps, count(*) FILTER (WHERE wanted <> 'pass') AS refused FROM test.results WHERE wanted = got;
SELECT account_id, sum(CASE side WHEN 'debit' THEN amount ELSE -amount END) AS debit_less_credit FROM books.lines GROUP BY 1 ORDER BY 1;
