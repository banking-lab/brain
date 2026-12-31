# Changes that somebody outside dates

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

A scheme publishes new rules for November. A service moves a window. FR changes its terms for the banks that hold an account there. A law starts on a day. None of them asks the bank whether that day suits it. This note says how the bank learns of such a change, prepares it, and treats what is open on the day. All choices are proposals. The sources are in [[Outside-Change-Evidence]] and the public cases in [[Outside-Change-Cases]].

**One way for all.** The same seven rules serve all four kinds. The table **What differs by kind** holds the rest. The steps themselves mostly belong to other notes: messages to **Across releases** in [[Message-Contracts]], customers to INF-02, administrators to SYS-02, a new release to SYS-06, a link to KEY-07, dated steps to DAY-04. If one of them says something else, it wins. For an ordinary payment between BE and FR, LAU-02 to LAU-04 in [[Bank-Start]] take the place of KEY-07. A new version of a freeze list is no announcement under this note, also if it stands in an official journal. [[Freeze-Lists]] owns it, with a look every 15 minutes.

**Words.**

- The *announcement* is what the outside party published or sent. The *day* is the date on which the change starts, and the *start* is the exact moment with its time zone.
- The *change owner* is the person to whom the bank assigns the announcement, and the *checker* a second person. Neither gets a right to book, to decide a case or to approve a configuration by it.
- An item is *open over the day* if it began before the start and ends after it. It can be an order, a message, a payment, a period or a case.
- The *last decision maker* is the one of [[Bank-Administrators]]. That person is no administrator, reserve approver or operator.

## Rules

| Rule | Condition | Proposed decision |
|---|---|---|
| CHG-01 | Somebody outside may have announced a change | Look for it, record it once and give it an owner. Follow **Learning of a change**. |
| CHG-02 | An announcement is recorded | Judge it by its last day and plan backwards from the start. Follow **Judging and planning**. |
| CHG-03 | The decision day comes, or the bank cannot be ready | The last decision maker decides whether the bank takes part. Follow **Ready or not**. |
| CHG-04 | An item is open over the day | Follow **Which version counts**. |
| CHG-05 | The outside party moves the day, withdraws the change or alters it | Follow **The day moves**. |
| CHG-06 | The bank learns of a change after its start, or too late for a step of the plan | Follow **Known too late**. |
| CHG-07 | The start has passed | Check on the first business day that nothing uses the wrong version. Close the change only when its last open item has ended. Follow **Afterwards**. |

## Learning of a change

1. The bank declares a list of the places where changes appear: the schemes and services that it uses, FR for BE and MA, the official journals of its country and, at BE and FR, of the European Union, and what counsel reports. For each place it holds a recorded contact by a second path. The list is part of the configuration, so SYS-02 governs it.
2. On each business day one person looks at the places of the schemes and services, and once a week at the journals. Each look is recorded with its time. An urgent change of a scheme can start on the business day after it was published, so a slower rhythm can miss it. The bank does not rely on a letter. FR tells BE and MA itself.
3. A new announcement becomes one record with its source, its content, the time at which it was found, the day and the start. The same change in two places is one record. The bank assigns a change owner and a checker on the same day.
4. The record counts only if it comes from the declared place, or if the party confirms it through the recorded contact. A message that only claims to announce a change alters nothing.
5. If two sources give different days or hours, the record holds both and is open. The bank asks the party that sets the day. Until it answers, the plan uses the earlier one, no configuration version gets a start, and no customer is told a day.

## Judging and planning

**The judgement.** The change owner writes it and the checker confirms it by the end of the fifth business day after the record. If the start is less than 20 business days away, it is due by the end of the next business day. Both are proposed values. It is always due before the start. If that is impossible, one administrator suspends the product under SYS-02 until the change is judged. It answers each of these points, also with *no effect*:

1. Which messages, data, amounts, hours or periods change, for which product and direction?
2. Does the contract with the customer, a price or a time that a customer was told change?
3. Which rules in this specification or their examples would have to change? A rule cannot be switched by configuration alone. If the change needs another rule, its new text is reviewed and approved before anybody builds it.
4. Does the bank need another release or a new check of a link?
5. What will be open over the day, and does **Which version counts** settle each kind?
6. What happens to the customer if the bank is not ready?

**The plan.** It holds these steps, each as a dated step under DAY-04 with an owner:

| Step | Last day |
|---|---|
| The agreement of each link names the old and the new version, the start, and the overlap in which both are accepted. The overlap ends after the last window of the last message from before the start and leaves time for questions about it. The agreement also says how a Return, a recall or an answer looks for an older payment that lacks data which the new version demands. Without this answer the link is not ready. For an ordinary payment both banks and the service confirm the new version or window with its start under LAU-02. Until then the old fact counts, also if a configuration version is approved | Before the rehearsal |
| If the change needs new rule text, such as another message profile, the text and its cases are reviewed and approved | Before the release is built |
| Notice to customers under INF-02 if the contract changes | At least two months before the start |
| Customers learn what they must do themselves, such as giving an address with an order | With the notice, or at least one month before, a proposed value |
| A release runs under SYS-06 that reads both versions and sends the one that the moment demands, and the rehearsal and link check of KEY-07 have passed | Before the decision day |
| The new configuration version is approved under SYS-02. Its start is the start of the change, not the day of the approval | Before the decision day |
| The *decision day* | Ten business days before the start, a proposed value |

If another setting must change before the start, two people withdraw the waiting version, and it is approved again on top of the changed one. A record *ready* is then checked again.

A step whose last day has already passed goes to **Known too late**. The rest of the plan goes on.

## Ready or not

On the decision day the last decision maker sees the judgement, the plan and the results, and records *ready* or *not ready* for each product and direction. *Ready* needs proof of the agreement, the approved rule text, the release, the rehearsal, the link check and the configuration version. If one is missing, the record says *not ready*. A late notice to a customer does not count here. It is treated for each customer under **Known too late**. The record can change to *ready* until the start if the proof arrives. A fault that is found after *ready*, or the return to an older release, is a new check of the record on the same day.

*If the bank is not ready at the start:*

1. Two people first withdraw the waiting configuration version. They then approve one that switches off this product and direction before the first order that would have to use the new version. If another product is ready, they approve a second one, which starts with the change. If there is no time for this, one administrator suspends the product, which stops both directions. For an ordinary transfer this is the first order that counts as received on or after the day. New orders are refused before a hold, and the customer is told that the bank cannot yet send this kind of payment. The customer is offered another product only if it is ready and the customer agrees to it. An order from before that moment that has not been sent waits under SCT-03 and ends at its last window. The stop limits the harm and is no legal excuse, see **What stays open**.
2. The bank tells the service and the banks on the link beforehand which of its flags go off, sending, receiving or both, and when, as LAU-02 asks for an ordinary payment. So CFG-02 stops an order before it is sent. An item that the bank sent before its flag for sending went off is rejected if it arrives later.
3. Money that arrives all the same is real. If the message cannot be read, the bank isolates it, books the settled money to suspense, alerts operations and asks the sender. It credits nobody by guessing, and the last day for a credit or a Return goes on. If that day passes, the money stays in suspense as an overdue item. It does not go back for a reason that is not true.
4. A refund to the bank's own customer, a freeze, a report and every other duty that needs no message in the new version goes on. A Return or an answer that is due goes out in the old version as long as the overlap accepts it. Only when that is impossible is it an overdue item. The other bank is told by the second path.
5. After the start the bank sends no new order in the old version, also during the overlap, and it never fills a required field with invented data.
6. *Ready later.* A switched-off product does not wait unseen. Two people look at it by the end of the next business day and then at least every five business days, and the last decision maker decides by the end of business day 20, as **An emergency** in [[Withdrawn-Products]] says for a stop. When every proof is there, the last decision maker records *ready*, and a new configuration version starts at its approval or later. For an ordinary payment a flag goes on again only when all three sides have confirmed it, and a suspension ends as LAU-02 says. Orders that were refused meanwhile are not revived.

If the other side is not ready, the bank treats its link in the same way.

## Which version counts

Never one version for the whole bank. Each item has its own answer. The rows answer different questions, such as format, terms, a right or a period, so several can apply to one item. The row on instant payments goes before the other rows on orders and messages.

| Open over the day | Version that counts |
|---|---|
| An order that the bank has not sent | The version in force when the bank sends it, as CFG-04 asks for the check. The payer's price and terms stay those of the authorisation, see INF-02. If the bank can see at entry that it will send the order after the start, it asks for data that the new version demands before the payer authorises. Otherwise it asks as soon as it sees this, for example after a crash. Data given later belong to the same order and change neither payee, amount nor order key. If they would change what a signer agreed to, all who had to sign do so again. Without an answer the order ends unsent when its own time limit does, and its hold is lifted once |
| An order of a customer whose old terms go on, because the notice was late or the customer rejected the change | The account, incoming money and refunds go on. The bank asks for the data that the new version demands. Without them it refuses this order before a hold and says that the scheme cannot carry it. Whether the bank owes the customer something for that goes to REVIEW |
| A message that the bank had stored for sending before the start, whether or not it is proven to have left | The version in which it was stored, at every later station, also if it still waits for a window or if its delivery is not proven. The question about a missing result follows SCT-21. If the service answers that it has no such item, SCT-21 decides. The stored instruction is delivered, unchanged and with its old ID, only if it is proven that it has not left the bank, nothing holds it and its last window has not passed. Without that proof nothing is delivered and the questions go on. A new version is no reason to make a second message. After the overlap nothing is delivered in the old version |
| An instant payment that runs at the start | The version of its order from the order to its result, on all links. The overlap allows it. If the scheme or service sets a pause instead, the bank refuses before a hold each new order whose deadline would lie in the pause. Customers are told of the pause beforehand |
| A Return, a recall, an inquiry or an answer that is sent after the start for an older payment | The new format, with the reference to the old message and its version. A bank that is not ready can use the old format as long as the overlap accepts it. The data come from the old payment. Data that it never had are shown as missing in the agreed way. The right to the Return, its reason, amount and last day come from the old payment |
| A new limit of the scheme, a service or a law on the amount or on eligible accounts | Counts for each order that has not been sent, as CFG-04 checks before the sending. A ceiling of the bank itself follows **The limit of the bank** in [[Ordinary-Transfers]] for an ordinary order, so the version in force when the order was placed counts. For an instant order it follows ENT-05 in [[Payment-Rules]]. A payment that was sent before is credited, returned or answered in full, also above the new limit |
| A period that runs at the start, or whose request was sent before the start | It keeps the length that it had when the request was sent, unless the new rules say otherwise in words. If the new words can be read in two ways, each bank acts by the earlier day and still accepts the act of the other up to the later one. A day that a person was told never moves earlier by this, so a bank refuses for silence only after it. No period starts again |
| A recall of an older payment that was not sent yet | The number of recalls and the last day are those of the old version, unless the new rules say otherwise in words. A recall that was sent once is not sent again because of the change |
| A last window that a waiting item names, when the window moves | The item keeps the last day it was given. The announcement must say at which moment of that day the last pass runs for such items. If it does not, the bank asks the service before the decision day |
| A time that a customer was told, such as the hour until which an order counts today | A notice first if it stands in the contract. If the service closes earlier and the customer was not told in time, the customer's hour stays, and the bank sends earlier or bears the delay |

If two rows answer the same question about an item differently, or none answers it, this question goes to REVIEW. Every last day goes on meanwhile.

## The day moves

1. Record the new announcement beside the old one. Neither is overwritten. Judge it again within the short time of **Judging and planning**.
2. *Before the start, later or withdrawn.* Two people withdraw every configuration version that waits because of the old day, also one that would switch off a product, and end a suspension that was made only for it. The version in force goes on, and its content does not change. *Ready* or *not ready* is decided again for the new day. If the bank has already told the others that a flag goes off, it tells them before that instant that the flag stays on, and the service and the other bank confirm this. Without the confirmation in time the flag counts as off, and LAU-02 says how it goes on again. An unsent order that waited for data of the new version goes in the old one. A new version gets the new start. The sides of each link agree by the second path on the new overlap, for an ordinary payment by confirming the new day under LAU-02, and until then the old version stays accepted. The old rules go on without a gap. A release that reads both versions can stay.
3. *Every last day of the plan is counted again*, also for a short delay. If the new decision day has already passed, the last decision maker decides by the end of the next business day.
4. *Earlier.* A notice to customers still counts for the day that it named. For an earlier day a new notice is needed, at least two months ahead. Until then the old terms go on under INF-02, and the bank bears the difference.
5. *Customers.* Whoever was told the old day is told the new one within two business days, a proposed value, and always before the old day. A later day needs no new two months, because the old terms only last longer. A rejection that the customer gave stays. If the bank promised a better term from the old day, it keeps the promise unless the service makes that impossible, and then it says so.
6. *After one side has started.* Nothing that was sent is taken back. The sides agree by the second path which version each accepts from now on, and the overlap is extended. Until then the bank that started sends only what the other proved that it accepts. Without such an agreement the product stops for new orders, as in **Ready or not**.
7. An alteration that leaves the day but changes the content is a new judgement for that part. What was rehearsed before it does not prove it.

## Known too late

1. Record when the announcement was published, when the bank learned of it and which looks took place in between. The change is judged by the end of the next business day.
2. *Before the start.* Go straight to **Ready or not** if a step cannot be finished in time.
3. *After the start.* The product stops for new orders until the bank is ready. The new configuration version starts at its approval and never in the past. What happened since the start is not rewritten.
4. List each item since the start that used the old version, and each message that the bank isolated or refused since then. An incoming message that was valid is processed once with its original receipt time, as [[Message-Contracts]] says. For each item that was sent ask the service or the other bank what became of it, book only what is proven, and send no payment again. If a period was counted too long, act at once. If it was counted too short for a person, reopen the case.
5. A customer who lost money, a day or a right by this is told and made whole under the rule that fits the harm, without having to complain first. If no rule fits, it goes to REVIEW.
6. *Less than two months for a change of the contract.* The old terms go on for each customer under INF-02, even if the new version of the scheme is in force. The bank changes its messages and not the customer's rights. If a law demands the new term sooner, counsel decides and the record names the law.

## What differs by kind

| Kind | Who sets the day | What is different |
|---|---|---|
| New version of the scheme rules | The scheme, by publication | All banks change at one start. A bank cannot refuse and stay in the scheme. An international payment is not part of this scheme on any of its links, so nothing changes for it |
| New hours, windows or limits of a service | The service | No new message version as a rule, so no rehearsal but a link check. Look above all at waiting items and at the hour that customers were told |
| New terms of FR for its account holders BE and MA | FR | An agreement between two banks. FR gives notice at least three months before the start, a proposed value, so that BE and MA can still give their customers two months. This is another period than the 90 days for the end of an account in COE-02. Silence is no agreement. Without a recorded yes the old terms go on. Whoever wants to end the account for this follows [[Account-At-FR-Ends]]. FR needs a reason that the agreement names, and a missing yes alone is none. An international payment that FR has booked keeps the terms of its booking |
| New law, or a new amount in a law | The lawmaker | Counsel of the country says in writing what the law means for each open item, because a law can reach older items. Until then the bank does on time what every reading asks. REVIEW holds only the part on which the readings differ, and PER-04 says how to treat two possible days. The law counts from its start, also if the software is not ready. Then the bank stops what it could only do against the law |
| A new holiday | The state | **Next year's calendars** in [[Operating-Day]] owns it |

## Afterwards

1. After the last window of the first business day after the start the change owner compares the messages sent and received, the refusals, the isolated messages and the open cases by version. An old version sent after the start, without a reason in the table, is a finding.
2. The overlap ends at its agreed moment. If the result of a message from before the start is still missing one business day before that, the bank asks the other side to agree on a later end. One bank alone cannot move it.
3. The bank keeps what is needed to read an old message for as long as such a message can still matter. For a fraud recall of an ordinary or instant payment that is 13 months after its execution and the time for the answer. This end is one dated step. Until it has passed the change stays open, while each recall keeps its own case and owner.
4. A restored copy may come from before the start. In the first release LAU-06 keeps a bank with an older copy closed, so this point counts only in a run that declares SYS-08. The outside record of [[Bank-Administrators]] holds each configuration version with its start. The bank compares them before it opens, and it never opens with a version that has ended.

## What stays open

- *An approved rule would change.* PRF-01 and PRF-02 name the message profiles of 2025, so even the new version of the examples needs new approved text. The last window at 16:00 stands in CLR-01 and CLR-02, and the 15 banking business days stand in the exception rules. The checks before sending in SCT-03 do not ask for data that a new version demands, nor for a new limit of the scheme, a service or a law. SCT-13 allows a refusal of an order that meets all agreed conditions only if the law forbids it, so the refusal of an order under old terms needs new text too. The changes in the cases are therefore only examples. To run one, the owner must first approve new text and new cases.
- *Missing data in a late Return.* The scheme guide that was read sees the problem and does not solve it. A real bank must ask its scheme or service.
- *The first release.* SVC-05 in [[Service-Setup]] allows no new release of the service within a run. A new message version or window is a fact of LAU-02, which all three sides can change within a run. That is possible there only if the release in use already reads both versions.
- *The link for name checks.* Its questions are no payment messages. Who agrees on a new format for them is not settled here.
- *A pause for instant payments.* The guide of 2023 had one. The present law sets no penalty for a planned pause of the whole scheme if customers were told in advance. It does not say that the duty itself stops, see [[Outside-Change-Evidence]].
- *A bank that is not ready.* At BE and FR a stop of a payment product can break duties to customers and to the scheme: S077, Articles 79(2), 83 and 89, and for instant payments Article 5a(1) of Regulation (EU) No 260/2012. Counsel must check this. Moroccan law was not compared.
- *The passage to a new law.* No text on it was read for any of the three countries.
