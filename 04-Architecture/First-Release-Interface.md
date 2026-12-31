# Interface of the first release

Accepted by the owner on 31 December 2026, see [[Decision-Log]] · Fifth part of the technical design of [[First-Release]]. It lets nobody build, and nothing here has been tried.

**A new version is proposed.** On the same day the owner gave [[Design-Principles]]. They change the form of a call here, and let a program act for a customer. [[API-Contract]] has the new form. [[Platform-Architecture]] opens the new version, and [[Platform-Changes]] lists each change. This text stands as it was accepted until the owner decides.

This note lists the functions that the bank and the service offer to their screens and to programs, who may use each, and what each records. [[First-Release-Screens]] says what a person sees and does. [[First-Release-Supplement]] adds the rows for a reported key, a cancellation, a denied payment and four more texts. [[First-Release-Design-Choices]] names the actions that this design adds. In every other difference those two count.

## The form of a call

A screen or a program calls a function over HTTPS with a body in JSON. Each party has one address of its own. A function either reads or does one thing.

| Part of a call | Meaning |
|---|---|
| Session | An opaque value in a cookie for a screen, and in a header for a program. It belongs to one login at one party and to one kind, screen or program. The server fixes the kind at the sign-in |
| Call ID | Only for a function that changes something. The caller gives it. For an order it is the order key. It counts for one party and one person |
| Expected state | Only for a function that changes something: the number of the state that the person saw |

**The tests before every function,** in this order. The first one that fails ends the call.

1. Party, session and its kind.
2. The right of the person at this moment, also to this account, case or check.
3. The call ID. If it was used with the same content, the recorded answer comes again and nothing else happens. With other content the answer is *used before*. The content of an order is its terms only, and never the page, the proof or the session (MSG-02).
4. Whether the thing or case exists.
5. The expected state. If it has changed, nothing is done and the new state is shown.
6. The rule.

A call that ends at any test before the rule, or because the store cannot be written, does not use up its ID (MSG-02). An order that gets a new page leaves its key unused too. A read has no ID and always shows the present state.

| Answer | When |
|---|---|
| Done, with the new state | The change and its event are stored, and the event stands outside |
| Done, the outside record follows | While the outside record cannot be written, only for what stops something: a suspension, a block of a login and the report about it, a restriction of an account, a freeze, an opposition, an event of HND-01 that stops an account, a denied payment with all that the **ground for a refund** reads, and the decision that money must go back under SCT-18 (SYS-02, OPS-01, LAU-05). The event is stored and waits for its place outside |
| Waiting for a second person | A proposal is stored. Nothing else has changed |
| Refused, with a reason | A rule refuses. The reason is one that this person may read |
| Used before | The call ID or key belongs to other content. This call did nothing |
| Not found | The thing does not exist, or this person may not know that it does. Both look the same and take the same steps (SEE-01) |
| Sign in again | There is no valid session. It never says why |
| Sign-in did not work | A wrong device or secret, an unknown login, or a login of the other bank. The words are the same in every case (CUS-05) |
| Login blocked | The sign-in, or a session that ended because of a block. It says only that the login is blocked and how to reach the bank (CUS-05, CUS-06) |
| Not possible at the moment | The call needs a record that cannot be written now |

A closed bank refuses only new orders and admissions. Set-up, reports, blocks, cases, cuts and views go on (LAU-05). In a bank that administrators have suspended, they can only do what SYS-02 names: end or review the suspension, suspend something else, replace a missing administrator, and take the steps of [[Signing-Keys]]. If the store must not be used, only the function for LAU-06, the words to the others and N28 work. They are done at the desk, which also takes reports of customers and of the other side, blocks of a login, restrictions of an account and denials of a payment.

Each call that shows or changes something, and each refusal, is an event with the login, the time and the mark *by program* if it is one (CFG-05, OPS-01, OPS-05).

**Two people.** A function marked *two* makes a proposal, and *approve* or *refuse* is a call of its own. The server compares the people and not the logins, because somebody with two logins counts once. It refuses an approval by the person who proposed, by the person who would get the right, and by anybody whom the rule excludes. A proposal and an unused approval end when the right behind them ends (SYS-02, CFG-07).

## The answers to an order

| Answer | When | What the screen shows |
|---|---|---|
| Accepted | All eight gates passed, and then the tests of ENT-10 on a block, the limit and the money | The first notice |
| Refused | A gate or one of these tests refuses, and this is recorded | The text of **Refusal** in [[Payment-Notices]] |
| Refused because of a check, a block or a restriction | The same, with a ground that nobody may name | The first text of **What the customer is told** in [[Payment-Checks]] |
| FORBIDDEN | The person has no right to the account. The key stays unused | That this attempt did nothing and that an earlier order may exist |
| CONFLICT | The key was used for other terms | Reference and state of the first order, and that this attempt did nothing |
| Still being decided | The decision has begun and is not recorded yet | That the order may still be paid |
| May still pay | The records cannot be written or read | The same, and where to look it up |
| None has reached the bank | A question for the key, and the bank can read its records | That none has reached the bank so far, and how to ask |

If no answer arrives, the screen treats it as *may still pay* and sends the same order with the same key again. A repeat is found by its key at test 3, before anybody looks at the page or its dates.

## Functions for customers

Only a screen can call them. They work only on the own account.

| Function | Does | Screen | Rules |
|---|---|---|---|
| Sign in, sign out | Leads to the provider and back. Opens or ends a session | C1 | CUS-05 |
| Read account | The three figures of one instant, the held amounts, the entries with a range of days | C2 | SEE-01, SEE-02, SEE-03, SEE-05, SEE-06 |
| List payments | Every recorded order with its state, also a refused one | C2 | SEE-03, SEE-04 |
| Preview payment | Runs every gate for which a field is filled in, also the one on the amount. As soon as name and number are there it asks the other bank once for the name. A new amount brings no new question. Holds nothing and is no order | C3, C4 | ENT-07 to ENT-09, VOP-01 to VOP-04 |
| Check the name again | A new question with a new check ID, after *not checked* | C4 | VOP-04, NCK-01 |
| Record the choice | *Go on*, *take over the returned name*, *correct* or *stop*, for one result of the check | C4 | VOP-01 to VOP-04, ENT-07 |
| Show terms | Every item that NTC-01 names, with the result of the check. The page gets a number | C5 | NTC-01, ENT-10 |
| Authorise the page | Leads to the provider for both elements. The provider returns a proof for one use, bound to account, payee, amount, currency, service and the number of the page | C5 | CFG-05, ENT-09, CUS-05 |
| Order | Takes the key, the number of the page and the proof. It never takes the elements themselves. If a date on the page is no longer right, no order is taken and the new page is shown. If the page rests on no check of this name and number, the order is refused with PAYEE_CHECK_MISSING. On a screen this happens only after a report about the key of the check link. The test caller can bring it about, because it can ask for the terms without a check or after a changed name | C5 | ENT-08 to ENT-10, MSG-02, SCT-01, VOP-04 |
| Read order by its key | One of the answers above | C5, C6 | MSG-02, SEE-03, SEE-04 |
| Read payment | State, money, dates, parties, reference, and what can be done | C6 | SEE-04 |
| Ask to withdraw | Records the request with its time | C6 | SCT-02, NTC-02 |
| Ask to trace | Starts a trace, or joins the one that is running | C6 | SCT-14, REC-05 |
| Report as not ordered | Records it at once | C6 | EXC-07 |
| Ask for the money back after the sending | Records it and gives it to a person | C6 | HND-01 |
| Read notices | The unchanged text with its ID and version | C7 | NTC-05, NTC-06 |
| Read the contract | The version that the customer accepted | C7 | INF-01 |

**Which text a screen shows.** The texts are those of [[First-Release-Notices]].

| Answer | Text |
|---|---|
| Accepted, or refused after the confirmation | S06 with the notice N01, or N17 to N20 |
| Refused in the form | S03 to S05 |
| A new page because a day has changed | S02 above S01 |
| Still being decided | S07 |
| FORBIDDEN | S08 |
| May still pay, or no answer | S09 |
| CONFLICT | S10 |
| None has reached the bank | S19 |
| Sign-in did not work | S12 |
| Login blocked | S13 for one hour, S14 in every other case |
| Not possible at the moment | S15 at the sign-in, S17 or S18 for figures |
| Sign in again | S16 |

## Functions for the staff of a bank

A screen or a program can call them, except those of B10. *Assigned* means that the person has this case or check. **Approver** is empty if one person is enough. *Another* means another person with the same right. In B1 and B2 it is a second administrator, or a reserve approver if none can act.

**Everybody:** sign in and sign out (CUS-05). **Everybody except the auditor:** read the own work list, acknowledge an alert, become its owner, and resolve it with its evidence. Only its owner adds another operator (OPS-03, CFG-05).

**Set-up and opening (B1, B2)**

| Function | Who | Approver | Rules |
|---|---|---|---|
| Use the first proof | Whoever holds it, on an empty bank | | SYS-01 |
| Read settings, rights, keys, links and the marked steps | Administrator, reserve approver | | SYS-02 |
| Propose the second administrator | First administrator | One reserve approver, who approves both appointments after the check of the identifiers | SYS-01 |
| Propose a version, a person, a right or its removal | Administrator | Another | SYS-02, CFG-01 |
| Do such a step alone, before the opening | First administrator. Never for a signing key, an administrator or a reserve approver | It is marked and works at once | SYS-01 |
| Approve the steps done alone, before the opening | Second administrator | | SYS-01 |
| Confirm that a right is still needed | Administrator | | SYS-02 |
| Propose a key, compare a fingerprint, confirm it | Administrator | Another | KEY-01, KEY-02 |
| Decide on a link check and record its result | Administrator | Another | LAU-04, NCK-04 |
| Record why a reported key was in nobody else's hands. The function refuses everybody whom a report suspects | Administrator | Another | STK-01 |
| Suspend a right, a product or the bank | Administrator, alone and at once | | SYS-02, LAU-05 |
| Review a suspension by the end of the next business day | Another administrator or a reserve approver | | SYS-02 |
| End a suspension of a right, a product or the bank | Administrator | Another | SYS-02 |
| End the suspension of an administrator, suspend the other administrator as well, or both | Reserve approver | The other reserve approver. The suspended person takes no part | SYS-02 |
| Read the nine points, the facts, flags, tries and the result of a start | Administrator | | LAU-01 to LAU-03, LAU-06 |
| Confirm the facts and the start of the link with the service | Administrator | Another | LAU-02 |
| The same for the check link | Administrator | Another | NCK-04 |
| Set an own flag off | Administrator | Another | SYS-02, LAU-02, CFG-02 |
| Tell the others that an own flag goes off, at the time of the run | Administrator | | LAU-02, CFG-02 |
| Confirm the word of the other bank that a flag is off. The software counts the word at once and does not wait for this | Administrator | | LAU-02, CFG-02 |
| Confirm with the others the time from which a flag is on again. It changes only when all three sides have confirmed | Administrator | Another | LAU-02 |
| Confirm a step of the rehearsal | Administrator | Another | LAU-03 |
| Confirm the result of the passed rehearsal from the report of the lab | Administrator | Another | LAU-01, LAU-03 |
| Test a sign-in, send a test alert to both recipients | Administrator | | LAU-01 |
| Confirm the instant of the opening | Administrator | Another | LAU-01 |
| Record the finding on an old or damaged store and the last proven time. This works at the desk | Administrator | Another | LAU-06 |
| Send a declared test question about a name, only in a rehearsal | Administrator | | LAU-03, NCK-04 |
| Say a word of [[First-Release-Agreements]], record a word that was heard, answer it | The person whom its rule names. Administrator for A01, A02, W01 to W05, W12, W13, W15 and W23, operator for W06 after a report about a key and for the others | Another, where the words or the rule name two people | LAU-02, LAU-05, KEY-02, KEY-03, NCK-05, HND-02 |

**Customers and logins (B3, B4, B5)**

| Function | Who | Approver | Rules |
|---|---|---|---|
| Enter a person, read the entry beside the declaration | Operator with the right to admit | Another. Nobody admits themselves | CUS-01 |
| Record when the contract was handed over, and its acceptance | Operator with the right to admit | | CUS-02, INF-01 |
| Read the record of the holder, start an activation, or end the visit with a doubt | Operator with the right to admit | | CUS-03, CUS-04 |
| Report a login and block it | Any operator. The person enters what the reporter names. The software matches it and answers with the time of the report and a case number. It never says whether such a login exists. Reports, wrong attempts and blocks are kept by the identifier as it was entered, also if no login has it, so that a later sign-in or report gets the same answers in both cases | | CUS-06 |
| Read a block and its ground, record which waiting orders are the holder's | Operator, assigned | | CUS-06 |
| Record that a person who denies a payment has proved who they are, or has not. *Has not* starts nothing, and the check stays open. After *has proved* the software ends an order that was denied and not sent, or tests the **ground for a refund** below. A late report goes to REVIEW, as **After 13 months** in [[Payment-Exception-Basics]] says. If the key of the bank or of the service was reported, two people ask for the cancellation with W14 of [[First-Release-Agreements]] over the second path | Operator, assigned | | EXC-07, HND-02 |
| End the block of a customer | Operator, assigned | A second operator whom the owner of the case adds | CUS-06 |
| End the block of an employee | Operator | Another | CUS-05 |
| Record what the person says about the payment, at first and each later time: not ordered, ordered or unclear. After each statement of a verified payer the software does the same as after *has proved*: it ends a denied order that was not sent, or tests the **ground for a refund** below | Operator, assigned | | EXC-07, **What the payer says** |
| Record that the bank itself found that nobody with authority ordered a payment | Operator, assigned | Another, assigned | EXC-07 |
| Write the reason that N04, N20 or N27 leaves to a person | Whoever decided the case, for N27 its operator | Another reads it before it goes out | NTC-02, NTC-03, HND-03 |
| Correct a wrong notice with N23. Whoever found the mistake writes the wrong and the right sentence, and the software adds the rest | Operator | Another reads both sentences | NTC-06 |
| Send a missing notice late. It keeps its line and its number, and the software makes its own text with the line *late* | Operator, assigned | | NTC-06 |
| Write a text that no approved text covers, for the cases in **Texts that a person writes** of [[First-Release-Notices]], such as the answer to a complaint or the refund of a denied payment | The operator or decision maker of the case | Another reads it before it goes out | NTC-05, HND-03 |
| Give the holder on request the proof L07 of a report about a login, with the same time and case number | Operator | | CUS-06 |
| Record which words were read out on the telephone, to whom and when | Operator | | CUS-06 |
| Read N26 to the customer by telephone, enter the answer and add papers. The operator sees the order and the four questions, not the reason. The answer goes to compliance at once | Operator, assigned | | CHK-05 |
| Enter the value that a text lacks, with the record from which it comes | Operator, assigned | | NTC-05 |
| Record a new address, e-mail address or telephone number that a customer names, or that a text reached somebody else. The software keeps it with its time and does not use it. If the old address is reported as wrong, or a text reached somebody else there, nothing more goes there until a person has decided | Operator | | NTC-06, HND-02 |
| Record an event, with what the reporter names | Any operator | | HND-01, EXC-07 |

**Ground for a refund (EXC-07).** One of three is enough for a payment that was debited:

1. A denial by the payer is open and in time, and the bank has verified who made it.
2. A statement of the verified payer is still unclear at 23:00 on the last day of its deadline or later.
3. The bank itself found that nobody with authority ordered the payment.

The software tests this after each statement, after the check of the person, after a finding of the bank and at the time before the end of each deadline that [[First-Run-Values]] names, whichever comes last. If there is a ground, the refund is due and waits for no decision. It runs at once, unless compliance has recorded that it sent a written report of a suspicion of fraud. Then it waits for the proof of receipt, at most until 23:00 on the last day of its deadline. In every test from then on, a hold without this proof no longer counts. EXC-07 allows a hold only for grounds that were reported in writing and asks for the proof before the deadline. That the refund already waits between the two is a choice of this design.

The deadline is the end of the next business day after the first statement that denied the payment or was unclear. If the verified payer said in between that the payment was knowingly ordered, only statements after that count. For a finding of the bank it is the end of the next business day after the first of the two people recorded it. It does not wait for the check of the person. If this check ends later, the refund is made on that day and recorded as late. A denial ends only if the verified person who made it says before the refund that the payment was knowingly ordered. That ends the duty only if no other ground is left. A report after 13 months goes to REVIEW, apart from what **After 13 months** in [[Payment-Exception-Basics]] says.

In the same test the software asks the service once to cancel the item, if a verified denial is there and no result of the item is proven (HND-02). It does not matter whether the denial or the check of the person came last. After a finding of the bank alone HND-02 names no such request.

What this test reads can always be recorded: each statement, the check of the person, the finding of the bank, and what holds a refund back or lets it go. This holds also while the outside record cannot be written. If the store cannot be written, the desk takes it, and its list is entered before any refund runs.

A closed or suspended bank makes a block itself. The desk stands in only while its records are lost or cannot be read or written (LAU-05).

**The day and the check link (B5)**

| Function | Who | Approver | Rules |
|---|---|---|---|
| Read the dated steps | The owner sees the own ones, the people of [[Bank-Day]] all of them. A restricted ground shows only a case number and a time | | BOK-08 |
| Answer a question of the start of the day | A declared person. Compliance for the one on names | | BOK-05 |
| Give an operator the task to ask with W18 whether something has arrived | Administrator | | LAU-05 |
| Decide to ask again for a missing statement | Operator, assigned | | SVC-07, MSG-05 |
| Decide whether a login is misused | The named operator | | NCK-05 |
| Read the list after a reported key, record the finding on a wrong payee | Operator, assigned | | NCK-03 |

**A case of a payment (B6)**

| Function | Who | Approver | Rules |
|---|---|---|---|
| Read the payment, its questions and answers | Operator, assigned | | SEE-01, SEE-04 |
| Request a linked question | Operator, assigned | | SCT-21, MSG-05 |
| Report the result of the task, as a proposed finding. The end of the investigation does not close the case of the payment while a task in it has no report, so the operator stays assigned until the report is stored | Operator, assigned | None is needed. Another assigned operator may confirm or refuse it | CFG-05, OPS-04 |
| Propose what more the bank owes | Operator, assigned | Another, assigned | CFG-05, SCT-04, SCT-14 |
| Escalate | Operator, assigned | | CFG-05, HND-02 |
| Confirm that an own isolated instruction is genuine. The function refuses everybody whom a report about its key suspects | Operator, assigned | Another, assigned | KEY-03 |
| Read an isolated message, propose its finding | Operator, assigned | Another, assigned | MSG-09, KEY-03 |
| Enter each line of the list, each result, funding event or statement of midnight while the service reads it out over the second path. Each of the two enters it alone. A line counts only if both entries are equal, and then the software books a result once under its own rule | Operator, assigned | Another, assigned, with an entry of the own | STK-01 |
| Compare the list of an own reported key with the stored instructions, and record for each line *genuine*, *forged* or *cannot say*. Add what the list lacks. *Genuine* from somebody whom the report suspects counts as *cannot say* | Operator, assigned | Another, assigned | STK-01 |
| Compare the list of a reported key of the service with what arrived and what was booked, and record for each line *the same*, *never given by the service* or *not received here*. The same limit holds for *the same* | Operator, assigned | Another, assigned | STK-01, REC-07 |
| Ask for the cancellation of an own item, with its ground and the evidence. The software does it by itself after a verified denial, a second sending that it finds, an item without an order, or money that was given back on a false result. If a key of the link was reported, two operators ask over the second path | Operator, assigned | | HND-02, STK-01 |
| Ask the service for a result over the second path while a key is stopped. The due question becomes a task. *Waits*, *is set apart* and *is not known* book nothing | Operator, assigned | Another, assigned | STK-01, SCT-21 |
| Ask the other bank once for the money of a forged item, and record its answer | Operator, assigned | Another, assigned | STK-01, HND-02 |
| Record that the other bank says that an item was forged, and say W30. The word goes to compliance at once | Operator | | STK-01, HND-02 |

**Checks (B7),** only for compliance

| Function | Approver | Rules |
|---|---|---|
| Read the daily comparison, settle its alerts | | SUS-01 |
| Hold back a refund, because the bank has sent a written report of a suspicion of fraud by the payer. The function needs the time at which the report was sent, an owner and the date of the next check. The proof that the authority received it can follow until 23:00 on the last day of the deadline. Without this proof the refund runs | | EXC-07, **A refund that is held back** |
| Record at a check of a refund that is held back that the grounds still hold, with the next date, or that they no longer hold. The refund is then due at once | | EXC-07 |
| Read an assigned check, disprove or confirm the match | | SEE-01, CHK-03, CHK-04, CHK-10, CHK-11 |
| Record a suspicion or that there is none. After the word of the other bank about a forged item this is due by the end of the next business day | | CHK-05, CHK-12, STK-01 |
| Ask the customer at FR with N26, read the answer and decide | | CHK-05 |
| Record that a report was sent and that it arrived | | CHK-06, CHK-12 |
| Send or refuse after a silent unit | A second one | CHK-06, CHK-08 |
| Enter an opposition or an instruction of the unit | | CHK-07 |
| Record a question to the authority, on the next business day and every fifth | | CHK-04 |
| Review an open match every tenth business day | It is done by a second person | CHK-04 |
| Record whether the payer is linked to a confirmed name | A second one | CHK-04 |

**Books and decisions (B8, B9)**

| Function | Who | Approver | Rules |
|---|---|---|---|
| Read a cut and its comparisons, propose its result | Close operator | The reviewer, who accepts it or sends it back. [[Bank-Day]] says who cannot be the reviewer | BOK-04, BOK-06, BOK-07 |
| Propose a correction | A person of [[Bank-Day]] | Another, but not the close operator who explained the difference | BOK-02 |
| Read the declared first money, confirm it | The two people whom the run names | The second of them | BOK-03 |
| Read the free money and the mark | The people of [[Bank-Day]] and the two whom the run names | | BOK-05, BOK-09, BOK-10 |
| Set the mark | The two people whom the run names | The second of them | BOK-10 |
| Read the record of a handed-over case, decide it | Its decision maker or the deputy, never in an own case | A second one if money is taken from a customer | HND-01 to HND-03, SCT-07 |
| Read a long closing, record what follows | Last decision maker or deputy | | LAU-05 |
| Enter the time of the closing and the expected opening, or that none is known, and send N28 to all customers. Send it anew if a fact of it changes, and N29 after the opening. The software says whether the records can be used | Last decision maker or deputy | | LAU-05 |
| Read a late cut, record its cause and what is done | Last decision maker or deputy | | BOK-07 |

**Records (B10).** The auditor reads the alerts that a rule names, only on a screen (OPS-04).

The check of who was appointed first has no function. The last decision maker writes its result with the keeper into a part of the outside record that holds no events, and B1 only shows it. A decision maker sees no account and no payment, only what an assigned operator put in the case.

**States that only the case runs need.** Approved rules name these states, and no screen has an action for them. The four runs do not use them. Each function records what is said to have happened, with its document. It does not decide whether a bank may do it. The functions are part of the normal program, so staff with the right could use them in any run.

| Function | Who | Second person | Rules |
|---|---|---|---|
| Record an attachment with its amount or that it is not known yet, a seizure, another legal restriction, a bank block or a block of debits, with its source and start. It stops at once. While the amount is not known, an order goes to REVIEW and holds nothing. While the bank program cannot take it, the desk does | Any operator | Another operator confirms it afterwards. The stop does not wait for this | ACC-01 to ACC-03, ACC-25, HND-01 |
| End such a restriction, or free an amount | Operator, assigned | Another, assigned, before it counts | ACC-01 to ACC-03, ACC-25 |
| Record or end a restriction that follows a freeze, an opposition or a sign of crime money. No operator sees its ground | Compliance | A second one to end it | CHK-07, CHK-08 |
| Record the time at which the closing of an account takes effect, after the decision of the case. The rest becomes a debt to the former holder. This release has no function to pay it out | Operator, assigned | Another, assigned, before it counts | ACC-01, ACC-26, SCT-06, HND-01 |
| Decide that the bank must give the money of a sent payment back, although nobody denied it and no result is proven | Last decision maker or deputy, never in an own case | | SCT-18, HND-03 |
| End the assignment of a person to a case or a check, by case number and person, without seeing the case. It works at once, also in an open session. The owner of the case cannot add this person again, and a new alert does not either. Two administrators can. An open proposal of this person and an unused approval lapse, and so does an entry that counts only with the equal entry of another person. What already counts or has started a time limit stays, such as a restriction, a statement of a payer or the deadline of a refund, and somebody else confirms it. If fewer than two operators are left on a case, there is an alert | Administrator | | CFG-05 |
| Place or release a hold on the evidence of a payment or a case | Last decision maker or deputy, who see none of it | | OPS-05 |
| Hand out a copy of the evidence of a payment or a case to a named person for a purpose and a period. The software tests the right of this person again, makes a sanitized copy and records it. Without a readable plan, right or state of the holds it makes none and records the refusal. The remover deletes the copy with the rest | Last decision maker or deputy, who see none of it | The other of the two, before it counts | OPS-05 |

## Functions for the people of the service

| Function | Second person? | Screen | Rules |
|---|---|---|---|
| Sign in, sign out | | All | CUS-05 |
| Read the start, the members and flags | | V1 | SVC-01, SVC-02 |
| Confirm the opening, an entry, a new time, a step of the rehearsal, the result of the passed rehearsal | Yes | V1 | SVC-01, SVC-02, LAU-02, LAU-03 |
| Say a word of [[First-Release-Agreements]], record a word that was heard, answer it | Where the words or the rule name two people | V1, V3, V4 | LAU-02, LAU-05, SVC-02 to SVC-04 |
| Switch a flag off for a reason of security, record that both banks were told | Yes | V1 | SVC-02 |
| Propose a key, compare a fingerprint, confirm it | Yes | V1 | KEY-01, KEY-02 |
| Decide on a link check and record its result | Yes | V1 | LAU-04 |
| Read items, passes and positions | | V2 | CLR-01 to CLR-08 |
| Read an isolated message, propose its finding | Yes | V3 | SVC-04, CLR-05 |
| Record a report about a key and whom it suspects. The key stops at once. While the service is closed this works at its desk | | V3 | STK-01 |
| Read the list of a reported key and record that it was given | Yes | V3 | STK-01 |
| Record what the operators of a bank say about a line: genuine, forged or cannot say, the same or not received, what the list lacks, please cancel, or a question | Yes, after a call back to the recorded contact. The word counts from the confirmation of the second person | V3 | STK-01, HND-02 |
| Read out a result or the position of midnight while the own key is stopped, answer a question of a bank | Yes | V3 | STK-01 |
| Record why the own key was in nobody else's hands. The functions refuse everybody whom a report suspects | Yes | V3 | STK-01 |
| End the stop of a key | Yes, and only with both proofs | V3 | STK-01 |
| Read the last start, the numbers and the notices without proven delivery | | V4 | SVC-03, SVC-05 |
| Record that a store is lost and that the banks were told | Yes | V4 | SVC-03 |
| Confirm the last statement | Yes | V4 | SVC-05 |
| Read, acknowledge and resolve an alert | | V5 | OPS-03 |

No function moves an item, a position or a booking by hand, at a bank or at the service.

## An agent

A person signs in with both elements of one operator and hands the session of the kind *program* to the agent. The agent gets no session of anybody else, so it cannot confirm what it proposed. It sees a list of the functions that this operator can use at this moment, each with its fields in words. It is told the task and the time by which its report is due, and nothing about the plan of the run.

The clock stands between an answer and the next call of the agent. Each call takes the declared length of time. To wait, the agent asks the lab and not the bank to go on until a time. A session ends after five minutes without activity, also for an agent. The task lasts from 16:30 until the report, which is due at 17:30, so the person signs in again when the agent asks for it. The agent never holds the elements.

A refusal to the agent has the same words as on the screen. What the agent reads can hold text from outside, such as a name. The interface marks such a field as *entered by others*, so that the task can say that nothing in it is an order.

## The kinds of events

Every change in **What counts together** in [[First-Release-Data]] is a kind of event, and so is each proposal, approval, refusal, access, message that arrived or left, try to deliver, and raised or ended fault. The builder writes the list with these names. An event names the function, message or due step that caused it.

## What the interface does not have

- a function for a customer to a program
- a field for a text to the payee, a saved payee or a copy of an earlier payment
- a search over customers or payments. A person of the staff finds only what is assigned
- a function that shows a balance to somebody who may not see it, also not as a number of errors or a longer answer time that the software causes
- a function for the judge, who uses the readers
