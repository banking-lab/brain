# Lifecycle audit

29 December 2026. Public specification audit of accounts, people and closing records that change while a payment is outstanding. It covers the three queued tasks after [[Book-Review]]. See [[Lifecycle-Evidence]], [[Account-Lifecycle]] and [[Lifecycle-Cases]]. No legal clearance, policy approval, execution or builder release.

## Method

An independent reader derived counterexamples from primary texts before opening the drafts. The lookup from ACC-01 on main does not list ACC-05 or ACC-06, so the reading used the improved lookup in pull request 15, which names both as unlinked rules in the same note. That change is not part of this work.

## Findings

| Counterexample | Earlier drafts | Now |
|---|---|---|
| One word “frozen” for sanctions, attachment, bank block and card block | Undefined, although the outcomes differ | ACC-08 records the kind and decides debit, credit and release separately |
| Restriction before sending | Sending rechecked the account, but release did not say the money stays restricted | ACC-09 and ACC-11 |
| Restriction after sending, then success | ACC-06 debited without considering the restriction | ACC-10 keeps the amount contested. G015 holds the legal question |
| Restoration or remedy to a restricted account | SCT-18 allowed access without an exception | ACC-11 restores the balance, not spendable money |
| Payer closes, then the debit is rejected | SCT-04 credited the deposit, SCT-06 used suspense | One path under ACC-11 |
| Frozen payee after settlement | SCT-05 needed an eligible account and SCT-06 covered only closure | ACC-12 |
| Ordinary payment already debited, then frozen before settlement | Nothing between dispatch and result | ACC-10 keeps the payable and escalates |
| Instant payment to a frozen payee | Success needed usable funds | Restricted credit evidence, effect under G015 |
| Freeze and closure together | No precedence, a payout could follow closure | Strictest kind applies and the restriction follows the money |
| Holder closes with a hold outstanding | No rule | ACC-13 |
| Correction on a restricted account | Safe stop only, no approver or closed-account outcome | ACC-14 |
| Signatory loses authority after a valid order | “Recheck permissions” could be read as cancelling it | CFG-06 |
| Approver or agent loses a grant with a task open | Later requests denied, unused approvals and the open duty not covered | CFG-07 |
| Closed or contested items at closing | Rosters did not name them | BKS-05 |

## Independent review

A second reader, who had not written the draft, reported four blocking and eight further defects against the first version, then two blocking and four further defects against the correction. The first version missed the ordinary debit already booked, the frozen instant payee, combined freeze and closure, and refused valid orders during a notice period. The second round added the gap between a known result and the final posting, and a paused sender that could still deliver. The same reader confirmed the corrected text before the fingerprints in [Reviewed scope](Reviewed-Scope.json) changed.

The Belgian ruling and code text were found after that review. They added two sources and one case and made ACC-12 record the settlement time. A separate review of the pull request then found that a new order could still spend attached money, that the balance formula caught later credits and that two correspondent rules disagreed with ACC-12. These were corrected.

## Follow-up on restrictions after sending

The same day a search for the payer's own transfer in progress changed four points.

| Finding | Earlier draft | Now |
|---|---|---|
| A French ruling bars earlier transfers from reducing an attached balance | Contested until any decision | ACC-10 keeps an ordinary outflow as bank exposure at FR unless a reviewer distinguishes the ruling. Extending this to instant holds is a local proposal |
| A Belgian attachment blocks the whole claim | Limited to the debt, which left money spendable that should be blocked | Whole balance until a recorded limit |
| A French ruling covers a transfer made before the attachment | Reach open | ACC-12 records the sending time as well |
| French guidance asks for authorisation before a frozen account is closed | Closure could end the account | ACC-13 waits for the authority |

Belgian commentary is divided on an outgoing order and no ruling on that case was identified. No Moroccan ruling was found, and the case law site tried refused access. A freeze after sending is not addressed by the guidance found. Those cases stay contested.

An independent agent then read the sources and reviewed this follow-up. It found that the French limit to the debt had been dropped after the first 15 working days, that unavailable money was treated as attached money, and that the ruling was stretched to instant payments. It also found overstated or undated source descriptions. These were corrected, and the pull request records the review of the corrected version.

## Independent challenge of G015

An independent agent challenged G015 at 8bd49b1 and objected. Each point was checked in the source before a rule changed. All six held.

| Objection | Source | Change |
|---|---|---|
| The European Account Preservation Order was missing | S346 Articles 24 and 25 | Separate kind in ACC-08, ACC-10 and ACC-12. Specified amount only, with its own rule for pending payments |
| Any recorded decision could allow a frozen debit | S332 Article 6, S349 | ACC-10 needs the competent authority or a recorded finding that none is required |
| Protective and enforcement attachments were merged in France | S334 L523-1, S348 | Form recorded. The same 15-day treatment rests on administrative guidance |
| French tax guidance on incoming transfers was not used | S347 | ACC-12 records when the order reached the payee's bank |
| The rule on listed operations was not cited | S334 L162-1 | Added to the €120 case |
| A view on the bank's claim in the distribution was omitted | S343 note 1543 | Recorded with its limits |

Filling the missing records found three more points. Council guidance lets a bank correct its own accidental transfer to a frozen account, so ACC-14 now separates that from other mistakes. Morocco replaced its code of civil procedure in 2026. Law 58.25 voids payments to the debtor and limits only the bank's declaration to the attached amount, so the draft now blocks the whole balance until a recorded limit. A Moroccan author, writing under the old code, treats an earlier order to transfer money to a creditor as still payable, unlike the French ruling. That is one academic view, so the outflow stays contested.

A second agent then reviewed these corrections. It found that the Moroccan author's passage on transfer orders had been missed and the Moroccan limit overstated, that the European case left the declared amount unstated and that a newer text of Regulation 269/2014 was available. These were corrected.

A third agent, new to the text, found that a refused debit could restrict more than the order covers and that the time limit for the declaration was missing. Both were corrected, with cases for a late declaration, a credit under a European order and a Moroccan attachment after sending. A fourth reader found no rule for a restriction that narrows or ends while an outflow is contested. An automatic retest still allowed two readings, so the rule is now simpler. Only the end of every legal restriction settles a contested amount. Anything less needs a decision.

The European order was missed because the first search went country by country. The discovery review that asks for the kind of instrument had not been done, and `--work G015` had listed it as missing.

## Second independent challenge of G015

A new agent challenged G015 after those corrections and objected again. Each point was checked in the source. All held.

| Objection | Source | Change |
|---|---|---|
| The end of an attachment released the debit even if the creditor had been paid | S334 L211-2, R. 211‑6, S337 Article 1543 | Record how a restriction ended. Only a release or expiry with nothing paid settles contested money. A payment rule was added. It asks for a recorded decision, because the documents and the effect of an objection differ by country |
| The European order does bear on later credits | S346 Articles 24(2) and 24(6) | ACC-12 contests at most the missing part. The draft had wrongly said the text was silent |
| Insolvency changes the attachment itself | S403, S377 L622-21, S250 Article 686, S346 Article 46 | A “suspended by insolvency” mark and one line per country and form |
| A restored payer may also be discharged | S333 question 42 | Stated as a risk under G015 |
| The order may reach the bank as a national instruction | S346 Article 24(2) | ACC-10 wording |
| Protection for someone unaware of a freeze was not cited | S332 Article 10(2) | Added to “Two times”, with its limit |

The tax attachment the reviewer named was then read for all three countries. France limits the block to the claimed amount below €2,000, so the same €50 is debited there and contested in Belgium.

The first correction looked at how a restriction starts and narrows and never followed it to payment. A legal question has no simulation that could settle it, so no experiment is recorded for G015.

## Third independent challenge of G015

A third agent found the earlier points answered, except the discharged payer, and objected on four others. Each was checked in the source. All held.

| Objection | Source | Change |
|---|---|---|
| A later credit of protected income was contested in full | S337 Articles 1411bis and 1411ter, S334 L112-4, S424 | The protected part is computed and freed first at BE and FR. Morocco and a European order need a decision |
| Nothing said what proves that a restriction ended | S420, S421, S337 Articles 1458 and 1459, S334 R. 511‑7 and R. 511‑8 | Proof is named. A lapse shown only by the bank's calendar counts as an unknown ending |
| The opinions left out the discharged payer | S333 question 42 | Weighed in both availability opinions, with its limit |
| Two French rulings were missing | S422, S423 | Added. A transfer both sent and received later points to staying free |

Smaller points were added too: a notice to the holder, an enforcement measure that replaces a European order, money held for an order that may still be sent, the label on the Moroccan tax notice and S425 on insolvency.

### What the three rounds have in common

Each round found a rule that treated one event as settling a legal fact. A payment, a release, an insolvency or an attachment changed the money, but the rule did not say which part of the money, on what proof or by whose decision. The other rules were checked stage by stage with those three questions.

| Stage of a restriction | Part of the money | Proof | Decision |
|---|---|---|---|
| Notice arrives | Specified amount or whole balance | Was missing. An unverified notice now counts as an unknown kind | Qualified reviewer |
| Order pending or sent | ACC-09 and ACC-10 | Durable order of the two, settlement times | Recorded legal decision where contested |
| New credit, return or remedy | Protected part, then the missing part | Code, payer or origin, and times | Recorded decision on reach |
| Restriction narrows | Recorded limit | Was missing. An official document or the creditor's notice | None for the limit. Contested debits still need one |
| Creditor is paid | Due amount only | Named document and objections | Recorded decision |
| Insolvency opens | Unchanged | Judgment, under [[Account-Holder-Events]] | Recorded decision |
| Restriction ends | Contested debits all or none, contested credits while money is missing | Served order, notified release, payment with a receipt, official act or recorded finding on expiry | None if nothing was paid and no other legal restriction remains |

The two missing proofs were added to ACC-08 and to the paragraph on proof. Both are local proposals. This check used the existing notes only and does not replace a new challenge.

Two blind readers in a later harness test found a case the check had missed. A returned payment was credited in full although the customer had never been debited, so €200 became €250. ACC-18 already prevented this after a holder event. ACC-11 now does the same through the paragraph on returned payments in [[Account-Lifecycle]].

## Fourth independent challenge of G015

A fourth agent found the earlier points answered and objected to five defects in the rules. All five held.

| Objection | Source | Change |
|---|---|---|
| A later credit was contested although a capped attachment was already covered | S334 L211-2 and L523-1 | Every restriction with an amount contests only the missing part |
| Nothing said how two amounts add up | S334 L211-2, S355, S346 Article 32 | Amounts are added up to the balance until a ranking decision, a local choice |
| Paying the creditor never lowered the restriction | S334 R. 211‑7 | Each payment lowers it, and full payment with a receipt ends it |
| Ordinary cases began with a hold after sending, which SCT-03 excludes | SCT-03 | The cases now use instant or international payments, and ordinary runs start already debited |
| The Belgian computation step was missing | S337 Article 1411quater | Cited. Freeing a later coded credit rests on a reviewer's computation, a local choice |

The challenger's examples now give these amounts.

| Example | Booked | Restricted | Contested | Spendable |
|---|---|---|---|---|
| €200 with €120 attached at FR, then €80 arrives | €280 | €120 | €0 | €160 |
| €200 at FR under attachments of €120, then €100 | €200 | €200 | €0 | €0 |
| The first of those two is released | €200 | €100 | €0 | €100 |
| €200 with €120 attached at FR, then €120 is paid with a receipt | €80 | €0 | €0 | €80 |
| The same payment at BE under a block of the whole balance | €80 | €80 | €0 | €0 |
| Ordinary €50 already debited, then €200 is attached | €150 | €150 | €0 | €0 |
| The €50 is then returned | €200 | €150 | €50 | €0 |

The stage table from the third round asked one question at a time and always with one restriction. It missed states that need two rules together, and it did not check that a case can start where it says it starts.

Before review a throwaway model followed one €50 payment and one €80 credit through every allowed order of two French-style attachments, settlement, return, payment to the first creditor, release and a decision for or against the debit, up to six events long. The text then had no single answer for a contested credit after a payment or release. With the corrected wording the spendable amount depended only on which events had happened, never on their order. The model covers capped attachments only and leaves out protected income, asset freezes, European orders and insolvency.

## Fifth independent challenge of G015

A fifth agent, new to the notes, objected to one defect in the rules. It held. The interpretations stood.

| Objection | Source | Change |
|---|---|---|
| Two attachments could restrict the same reachable euros twice when part of the balance is protected | S334 L162-2 and R. 162‑3 | The total stops at the money they can reach together. **Shared money** says how a payment, a release, spending and a later credit change it |
| A European order that leaves a payment uncovered was not named | S346 Article 24(5) | Treated like an attachment that leaves it uncovered |
| It was unclear whether a later Belgian computation reopens the test of a sent payment | S337 Article 1411quater | It does if it covers the time of the attachment, a local choice |
| The report on an instant credit covered only asset freezes | None found | The same treatment applies when any part is contested, a cautious local choice |
| It was unclear whether a mistaken credit counts toward the missing part | None found | It does not, a local choice |

The amounts are in five new cases in [[Lifecycle-Cases]]. The fourth-round model left out protected income, and that is where this defect was. A second throwaway model added a protected sum, spending by the holder and a protected share of the balance. It ran two capped attachments, one credit, spending, a payment to the first creditor and a release in every order, up to six events. A payment or release gave the same spendable amount at any point, except where the release let the holder spend more freely before the second attachment arrived. That exception is expected, because an attachment reaches only what is there. Review then found gaps in returned spending and in different protected amounts for each creditor, which that model left out. The text now covers both.

A third model put two attachments, a European order that also reaches the protected sum, an asset freeze, an instant payment sent under a hold, a later credit, a payment to a creditor and each release in every order, up to seven events, on five starting balances. The payment always existed before the restrictions. The spendable amount depended only on the events and on which restrictions stood when the payment settled. The exceptions all have a release before settlement and a new attachment after it, where the holder's money had already left. The trace also exposed one conflict. A restriction that left an order uncovered was said to change nothing, yet it kept the order contested after a freeze ended. **When a restriction ends or narrows** now counts only restrictions that covered the order.

Insolvency was traced by hand. It stops payments to a creditor whose attachment is suspended and changes no restricted amount, so the results above hold. [[Account-Holder-Events]] then decides who may use the rest. The early debit under a European order, protected income arriving as a credit and returned spending were checked by hand too.

## Sixth independent challenge of G015

A sixth agent, new to the notes, found the fifth answers sound and objected to two gaps in the rules. Both held. The interpretations stood.

| Objection | Source | Change |
|---|---|---|
| A replaced, converted or widened restriction had no stated time, amount or reach | S346 Article 20, S334 L523-2, S337 Articles 1491 and 1497 | A conversion stays the same restriction. A replacing measure and an added amount are new ones. The order stays recorded beside its measure until a decision ends it, a cautious local choice. The rules had called a replacement a conversion, which Article 20(c) does not support |
| A returned payment to the creditor left the amount lowered | S334 R. 211‑7 and R. 211‑8 | The payment counts only as far as it has not come back, a cautious local choice |
| A freed benefit beside a European order could be contested in part or in full | None found | Each euro counts toward one restriction, first where the fewest others reach |
| A freed credit that is spent and returned had two results | None found | It stays free, a local choice |

The amounts are in five new cases in [[Lifecycle-Cases]].

The first draft of these answers made the replaced order end in part. A reader new to the notes found that it still gave two amounts when the measure was smaller than the order or was released first. The rule now keeps the order until a decision ends it and counts both for one claim.

A fourth throwaway model then ran an attachment, a European order, its replacement, an added amount, an asset freeze, an instant payment under a hold, a credit, a payment to the creditor, its return and the releases. It covered every order up to six events on seven sets of amounts, some with protected money, one with a block of the whole balance and three with a measure smaller than the order. A replacement never lowered the restricted and contested money. A creditor payment that came back in full always led to the same spendable amount as no payment. The spendable amount otherwise differed only where money left the account before or after a restriction ended and another arrived.

The model left out a block of the whole balance beside protected money, the French 15-day block, conversion, insolvency, returned customer payments, partial returns, the early debit under a European order, and a creditor payment while a customer payment is still on hold or while a freeze is in place. The cases show the first three and partial returns by hand.

## Seventh independent challenge of G015

A seventh agent, new to the notes, found the sixth answers sound in the cases they cover and objected to two gaps in the rules. Both held. The interpretations stood.

| Objection | Source | Change |
|---|---|---|
| A block of the whole balance that resumes after a returned creditor payment had no stated reach | None found | It covers the returned sum and nothing else, a local choice |
| The limit for one claim named one order and one measure only | S346 Articles 16 and 20 | It now applies to every restriction for the claim, a local choice |
| The French 15-day block could be added to a claim | S334 L162-1 | It stands outside the limit |
| A payment debited before a restriction and then returned had two results | None found | The return of an earlier payment is a new credit, tested for protected income like any other, a local choice |
| Paying in full during the French 15 days | S334 L162-1 | The block runs to its end, a cautious local choice |
| Paying from frozen money | S332 Article 5 | Only with the authority's authorisation |
| A creditor payment returned in part | None found | It counts net |
| An amount added to a European order at a French bank | S346 Article 24 | No 15 days |

Each round had found a combination that the text did not foresee, and each answer had added sentences. The reviewing thread proposed one fallback. **When the rules leave a doubt** in [[Account-Lifecycle]] now gives nobody the difference until a decision names the amount. It says what caution means for the customer, the creditor and the bank, because each bears part of the wait. The customer cannot spend the difference, the creditor is paid later and the bank carries a sent payment. Money already freed as protected stays free, and possible protected income is decided first. The rule also covers [[Account-Holder-Events]] and [[Joint-Account-Events]], so that it is written once. It and its limits are proposals for the project owner to decide. The rule can restrict more than the law requires. It does not hide a conflict between two express rules, which is still a defect to correct.

The first draft of these answers refused protection to the return of a payment made from benefits before the attachment. A reviewer new to the change found that this contradicted **Protected income**, and it was corrected.

The new amounts are in five new cases in [[Lifecycle-Cases]] and were worked out by hand. No new model was run.

## Eighth independent challenge of G015

An eighth agent, new to the notes, found every answer to the seventh sound. It completed its challenge of the opinions with one objection, on S346 Article 27(1)(b), and none has to be revised. It objected to one conflict between express rules, so the fallback did not reach it. The objection held.

| Objection | Source | Change |
|---|---|---|
| New money for an attached account that has closed was returned by one rule and kept by another | None found | It is tested as if the account were open. If the restriction could take any part, nothing goes back before a decision, a cautious local choice |
| A payment sent before an attached account closed was completed by one rule and contested by another | None found | ACC-10 applies as if the account were open, a cautious local choice |
| Two notices, or a freeze beside an attachment, had no express answer | None found | A verified kind repeats the test. An authorisation answers only the restriction it names |
| The rules let the bank free the excess of a European order that follows a national attachment for one claim | S346 Article 27(1)(b) | Both count separately until the authority instructs a release. This changes an answer to the seventh challenge |
| Several accounts under one European order | S346 Article 24(7) | The legal sequence is stated |
| What to declare to a French creditor | S334 L211-3, R. 211‑4 and R. 211‑5 | Stated, with the contested payment included |
| The fallback case named two results and no facts | None found | It now gives facts from which a reader must see the doubt |

The other four combinations fall to the fallback, and the four legal questions are recorded as open in [[Lifecycle-Evidence]]. The challenge also found that the fallback had no final end, because a missed limit only moved the case up a level. [[Account-Lifecycle]] now proposes one under **How the fallback ends**, and [[Held-Money-Options]] prepares the choice for the project owner. The first draft of these answers let part of a payment be paid out while the whole could still go back, and its rule on released income did not match its own case. An independent reviewer found both, and they were corrected. Working through the orders also showed that a restriction can arrive between the settlement and the return, which the text now covers.

A throwaway model then ran two restrictions for separate claims, a release, the closing, the settlement of a sent payment, a new credit and the end of the time for a return. It covered 18,900 orders on 15 sets of amounts. The money added up after every step. Where the new credit was not sent back, the restricted and contested money and the bank's exposure were the same with and without the closing. The model left out protected income, one claim with several measures, freezes, currency, payments to a creditor and decisions. The new amounts in the cases were worked out by hand.

## Subsistence sum under a European order

The joint account research found France's official notice for S346 (S466). Point h says that the subsistence sum escapes attachment by law and that the bank leaves it without a request. That it does so under a European order is an inference from the purpose of the notice. The draft had let a European order reach the sum until a decision. [[Account-Lifecycle]] now leaves it free, and two cases in [[Lifecycle-Cases]] and one in [[Joint-Account-Cases]] have new amounts, worked out by hand. An independent reviewer found the third. The person with €700 now has €650 spendable instead of €550 or €600. Other protected income still waits under a European order, although the notice describes an immediate payment by the bank. The Belgian notice (S465) lists the protected income but does not say who frees it. Both notices also describe the rank of a protective attachment, which a European order shares. That is recorded as evidence and changes no amount.

## Ninth independent challenge of G015

A ninth agent, new to the notes, confirmed the closing rules in all three countries and the French subsistence sum under a European order. It objected to the proposed end of the fallback. The objection held.

| Objection | Source | Change |
|---|---|---|
| A protected one-off sum at FR was held without an end or released after three working days | S334 R. 162‑5 and R. 162‑6 | **One-off sum** in [[Account-Lifecycle]] gives the legal steps. Time alone never shortens them. The day to escalate a step that never comes is a proposed value |
| The same defect at BE, found when the other countries were checked | S337 Article 1411quater | Coded money credited in the 30 days before an attachment waits for the copy of the computation |
| It was unclear whether a rule that asks for a decision without a time starts the limits | None found | It does for held or contested money, unless the rule says what applies without a decision. Waiting for an event that a rule or the law names is not a late decision |
| A payment sent before closing stayed contested although a European order allowed its debit | S346 Article 24(2) | ACC-10 decides, as if the account were open |
| The fallback did not end every case | None found | A review every ten working days is proposed. [[Held-Money-Options]] now says that money can stay held |

No waiting period was found in the Moroccan text read, and time alone releases nothing there. The amounts in the new cases were worked out by hand. The other combinations that the challenge listed fall to the fallback. Its legal questions are recorded as open in [[Lifecycle-Evidence]]. The first draft of the steps looked at one attachment at a time and would have paid €50 of protected money to two creditors. It also held a later one-off sum longer than unprotected money. It gave no day to escalate a step that never comes, and two results for Belgian income without a code. An independent reviewer found these four points and seven smaller ones. The corrections then freed too much of a later one-off sum and released income claimed too late, which the same reviewer found in a second round. All were corrected.

## Tenth independent challenge of G015

A tenth agent, new to the notes, confirmed the steps for a one-off sum, the Belgian computation and the end of the fallback. It objected to one conflict that is older than them. The objection held.

| Objection | Source | Change |
|---|---|---|
| ACC-10 completed a sent payment as soon as the origin of money was shown, while other rules still held that money | S334 R. 162‑5 and R. 162‑6, S346 Article 31(3) | **Proof of protection** in [[Account-Lifecycle]] says which proof counts and when. It stands below the table, because the ACC-10 row belongs to an approved review |
| A contested payment had no place in the steps for a one-off sum | None found | The kept part is counted once inside the contested money |
| Four statements in the note for the owner were incomplete or wrong | S334, S337, S350 | [[Held-Money-Options]] separates legal periods from proposed ones, lists all income that waits and says why the countries differ |
| A decision asked for at once, and heirs with no court behind the restriction, had no clear limit or addressee | None found | Both are stated |

Before this correction every older rule and public case on attached accounts was compared with the new steps. ACC-09 had the same gap for an unsent order, and **Paying the creditor** did not name the kept part. Both now follow the steps. An independent reviewer then found that the first draft let proof free Belgian income under a European order, let a later credit change the test and kept too much after a payment came back. All were corrected. The amounts in the two new cases were worked out by hand.

## Eleventh independent challenge of G015

An eleventh agent, new to the notes, traced the proof of protection and the one-off sum in ten cases and found one result in each. It objected to the end of the fallback and to the note for the owner. The objection held.

| Objection | Source | Change |
|---|---|---|
| The release after the third working day had no safe amount in Belgium, where the protected part falls each day | S337 Article 1411ter | The release by time is removed from [[Account-Lifecycle]]. **Belgian computation** says which amount counts, who finds it and as of which day |
| The note for the owner described its own option too well and left out the variant without a release by time | S334 R. 162‑4 and R. 162‑8, S337, S401 | [[Held-Money-Options]] is rewritten. It shows that variant and now recommends it, and refunds on time are a separate choice |
| The creditor's 15 days to contest periodic income were missing | S334 R. 162‑4 and R. 162‑9 | **Protected income** says when the creditor is told and what the holder must return |
| Step 2 of a one-off sum named only contested payments | None found | It also covers held money and a payment that fails |

The release by time was the cause of the ninth objection as well. It helped only when the rules left a doubt about income and nobody decided for three days, so removing it costs less than another exception. One older case and one sentence in [[Joint-Account-Events]] relied on it and were corrected. One Belgian case was added. An independent reviewer then found that a returned payment had two results and that one older amount did not fit Article 1411ter. Both were corrected, and the amounts were worked out by hand.

Other readers without access to these notes then read the rules on older commits. Four of their points were still open and are corrected here.

| Objection | Source | Change |
|---|---|---|
| With two protected one-off sums the subsistence sum could be deducted twice | S334 R. 162‑7 | It is deducted once in total, and so is each debit |
| A request can be late for one creditor and in time for another | S334 R. 162‑6 | It is tested for each creditor |
| A part kept later could be released before the creditor heard of it | S334 R. 162‑5 | The 15 days for an added part start when the creditor is told |
| The SEPA return days applied to a Moroccan payment, and the bank could end a frozen French account that the holder could not | S253 and S340 | **Closed under a restriction** excludes MA from the three days and extends the limit of ACC-13 to the bank |

Two points on closing are not about attached money and remain to be corrected: whether an unsent order is stopped when the holder's own closing takes effect, and how a correspondent payment booked in France before the closing ends.

## Limits

- G015 is open in part. See the follow-up above for what is answered. French and Belgian code texts are unofficial reproductions and sanctions amendments after 16 November 2026 were not reviewed.
- ACC-10 and ACC-11 now sit under ACC-05 and ACC-06, so rules that depend on a release or final debit inherit G015. That is intended.
- Changed inputs make the recorded challenges for G002, G003, G004, G007 and G014 stale. They need a fresh independent challenge before reliance. No fingerprint was copied forward.
- G015 now has its discovery review, interpretations and wider search. No position is direct authority. The objections above are answered in this note but the corrected version needs a new independent challenge before reliance.
- Criminal seizures, confiscation and pledges can also restrict an account. They were not searched. Tax attachments were read in one text per country. ACC-08 sends an unknown kind to REVIEW.
- Structured review of BKS-05 stays blocked by open gaps in its dependencies.
- Choosing between a contested hold and another safe treatment, closing order and lapse of unused approvals are proposals for the owner.
- Death, incapacity, insolvency and closure by the bank were outside this audit. They now follow [[Account-Holder-Events]] under G016.
- The existing payment examples were not executed. Tags and structure checks do not show that a case is legally correct.

Reopen on a ruling on transfers in progress, a new restriction kind or a change to the closing model.
