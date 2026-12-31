# When a bank is stopped for a time

Draft for owner review · 2026-12-31 · Apply the shared evidence and failure rules in [[Business-Specifications]].

An authority or a clearing service can stop the payments of a bank that is alive, answers and will probably come back. This note says who tells whom, what happens to payments in the meantime and what must be shown before payments start again. It covers BE, FR and MA as the stopped bank. Everything is simulated. Sources and limits are in [[Stopped-For-A-Time-Evidence]]. Public cases are in [[Stopped-For-A-Time-Cases]].

**What it leaves to others.**

- A bank that gives no answer, or that has failed, follows [[Failed-Banks]].
- A bank that closes or suspends a product by its own decision follows [[Bank-Start]], [[Bank-Installation]] and [[Withdrawn-Products]].
- A key that may be in other hands follows [[Bank-Keys]], and in the first release [[Stolen-Key-Stop]]. A lost site follows [[Site-Loss]].
- The limits on one customer or one payment follow their own rules, such as a freeze or an attachment.

If two of these apply at once, each keeps its own effect. Payments start again only when every one of them has ended.

In [[Failed-Banks]] a *stopped* bank is one that is silent or has failed. Here the bank is alive and answers. A rule there applies only where this note names it.

**Words.**

- A *stop* is a decision that a bank may not send, may not receive, or both, for a time. An *authority stop* comes from the simulated authority of the country of that bank. A *service stop* comes from one clearing service and reaches only the payments through this service.
- The *issuer* is the authority or the service that decided. The *others* are the other banks and services.
- The *stop word* is the message that tells of a stop. It names the bank, whether it covers sending, receiving or both, the start, the end or the day of the next look, and whom to ask.

| Rule | Condition | Proposed decision |
|---|---|---|
| PAU-01 | A service wants to stop a bank, or somebody receives a stop word | Follow **Who stops, and who is told**. |
| PAU-02 | A customer orders, or has ordered, a payment that the stop covers, and it has not left the bank | Follow **Orders that have not left**. |
| PAU-03 | A payment is already at a clearing service, or has settled | Follow **Already at the service**. |
| PAU-04 | Money should go back to a stopped bank, or from it | Follow **Money that goes back**. |
| PAU-05 | The stop touches the accounts that BE and MA have at FR | Follow **At FR as the bank between**. |
| PAU-06 | The bank itself is stopped | Follow **Inside the stopped bank**. |
| PAU-07 | A stop lasts, or its end is near | Follow **How long**. |
| PAU-08 | The issuer ends a stop | Follow **Starting again**. |

## Who stops, and who is told

1. *Reasons of a service.* The approved rule in [[Service-Setup]] lets two people of a service switch off a flag of a bank for a reason of security of the service. This draft adds one reason: the bank no longer meets a condition of joining that is written in the agreement. The service then first names the condition and gives the bank five business days to meet it. An unpaid bill, a complaint or a low position is no reason.
2. *Two people* of the service decide, record the reason and the evidence, and stop only the directions that the reason needs. The stopped bank can answer at once. The third person of the service looks at its answer by the end of the next business day. If this person does not agree, the *management of the service* decides. That is a person whom the run names and who took no part in the stop.
3. *An authority stop* is checked like a declaration under **Finding out** in [[Failed-Banks]]. Each of the others checks it for itself with the published address or number of the authority. Until the check is done, the word changes nothing. An administrator can suspend the route meanwhile, which takes no new orders and cancels nothing. A false word is no stop, and an incident is opened.
4. *Who is told.* A service tells all banks that it serves at once over the second path. A bank or a service that has an authority stop tells the others, and the stopped bank tells everybody itself. If BE or MA is stopped, FR passes the word to the other one over the contact channel, because these two have no service in common.
5. *When it counts.* A service stop counts at the service from its record and at a bank from the word. An authority stop counts from the time that it names, but for each of the others not before its check is done. What a bank or service did before that stands.
6. *At a service* an authority stop is carried out by two of its people. They switch off the flags for the directions that it covers. The link stays on, so messages and money that goes back still pass.
7. *An unclear word.* If the word does not say what it covers, the others treat sending and receiving as stopped and ask at once. If a word stops all payments and names neither the money that goes back nor payments between the own accounts of the bank, the bank asks the authority at once. Until the answer both count as banned, and the bank records their last days. A new order between own accounts then gets ROUTE_UNAVAILABLE and no hold. An accepted one waits until its **Time limit** and ends once. The bank repeats the question on every fifth business day. Nobody reads into a word that the bank has failed, that an account is frozen or that the money of a customer is lost.
8. *What customers hear.* The other bank says which direction to or from this bank is stopped for now, since when, and when the next news is due. It gives a reason only if the issuer has published it.

## Orders that have not left

1. *New orders* to a bank that may not receive get ROUTE_UNAVAILABLE and no hold. This holds for each product and route that the stop covers. A service stop of ordinary transfers leaves instant and international ones as they are.
2. *Accepted, not sent.* The order waits under SCT-03. This is no lost route under CFG-04 and cancels nothing. The bank tells the payer on the same day that the order waits, the last time at which it can still leave, and whether it can still be withdrawn under the rule of the product. An instant order does not wait. It ends by its own clock.
3. *Debited, but proven not to have left.* The stored instruction is delivered as **After a crash** in [[Ordinary-Transfers]] says. If a flag is off, the service rejects it, and SCT-04 gives the money back. If an authority forbids this bank to send, the bank does not deliver it. This comes before **After a crash**, which names no such case. When its last window has passed and nothing can leave any more, the payable goes back to the payer once under the same part, and the review of what the bank owes opens. If it is not proven that nothing has left, SCT-21 applies.
4. *The time limit does not move.* If the stop has not ended when the **Time limit** in [[Stopped-Payments]] passes, the order ends once, the hold is lifted once, and the payer is told why. An ordinary order follows **When an order can no longer be sent** in [[Ordinary-Transfers]], with its review of what the bank owes. An international one follows UNF-02.
5. *Later and repeated orders* are not deleted. Each is tested on its own day. If the stop covers that day, it is refused with the reason, and the later ones stay.
6. *No other way.* The bank does not send the payment by another product or through another bank unless the payer orders that anew.

## Already at the service

1. *Accepted before the stop.* The approved rules go on: an accepted item with cover settles in its window, and that is final. Nobody holds it back or cancels it only because of the stop. This differs from a silent bank in [[Failed-Banks]], because a stopped bank works and can credit its customer. An item that the service received before the stop and isolated keeps the flags of its receipt and waits for its finding.
2. *Too late.* An original that arrives after the flag is off is rejected. The payer's bank gives the money back under SCT-04 and says that the payment was not made because the other bank is stopped. It sends nothing again by itself.
3. *Instant.* The service rejects a new instant payment that the stop covers, and the hold ends under INS-17. One that was accepted before ends by its own rules.
4. *Settled.* The payee's bank credits the payee at once, also while it is stopped. If the authority has forbidden customers to use their money, the credit stands and the payee is told what they cannot do yet. For the payer the payment is made. The payer's bank gives the proof on request and warns that a second payment could pay twice.
5. *The position* of the stopped bank at the service stays where it is. Nobody takes money out of it or nets it because of the stop.

## Money that goes back

1. *It goes on.* A Return, a positive answer to a recall and unmatched money that must go back leave on the day that their own rule names, to a stopped bank and from it. At the service the flags do not matter for money that goes back for a settled original, as [[Clearing-Settlement]] says. The exception for a stop of all payments in **Who stops, and who is told** comes first. The sender does not wait for the last allowed window as it does with a silent bank.
2. *A new transfer is not a return.* EXC-03 sends unmatched money as a new transfer when the original is unknown or the days for a Return have passed. The service would reject it while the flag is off. It stays in suspense, still owed, and leaves after the restart. A payout to an account at another bank waits in the same way.
3. *A ban on this money.* If an authority stop says in words that this money may not move, it stays where it is. It is an item in suspense, with its payer, payee, original and last day. The bank that holds it tells the other bank and its own customer. If the last day passes, the bank records it as missed because of the stop. This is no refusal and no income. The item has an owner and is looked at once a month. A return that already waited at the service when the ban began settles as an accepted item, because nobody can cancel it, and both banks record that.
4. *Refunds to own customers* by the others do not wait for the stopped bank. Questions to it run with their usual days. A missing answer is recorded as missing and proves nothing.

## At FR as the bank between

1. *A stop by a clearing service* does not touch the accounts at FR. International payments through them go on.
2. *BE or MA has an authority stop.* FR rejects at once a new instruction that the stop covers, with the reason that the bank is stopped. An instruction that FR had accepted but not booked waits until the agreed time ends that it or an earlier message shows, otherwise until the end of the day on which the stop began to count at FR. If the stop has not ended by then, FR rejects it. The payer's bank gets this proof and ends the hold once. FR tells the payer's bank on the same day that an instruction waits, and this bank tells the payer that the result is open and when the hold ends at the latest. A return under UNF-05 or UNF-08 is no such new instruction. FR books it unless the word forbids it. If it does, FR rejects it, and the money stays in suspense at the bank that holds it, as **Money that goes back** says.
3. *What is booked stays booked.* The payee's bank credits its payee under its own rules.
4. *FR has an authority stop that covers these accounts.* BE and MA take no new order to each other. There is no other route (CFG-03). FR states for each open instruction whether it is booked, waits or is rejected. It says rejected only when it will never book it. As long as FR gives no such proof, UNF-03 and its days apply.
5. *The balance* stays the money of its owner. FR sends a statement as usual with its time and pays out nothing that the stop forbids. If the owner may not send, FR also starts no payment for it on its own.

## Inside the stopped bank

1. *What stops* is only what the word covers. A stopped bank is not closed and goes on with everything else, also with instant payments that the stop does not cover. The bank refuses new orders of its customers in that direction with ROUTE_UNAVAILABLE. Payments between two of its own accounts, reports of a lost login, blocks, statements and complaints go on. Payments between own accounts and payouts stop only if the word of an authority says so, with the exception for a stop of all payments in **Who stops, and who is told**.
2. *Accepted orders* that have not left follow **Orders that have not left**. A stop by an authority can be a legal ban under SCT-13. A service stop is none. REVIEW decides which it is before the bank tells a customer that it owes nothing.
3. *What goes on.* The bank does what **While a bank is closed** in [[Bank-Start]] and [[Bank-Installation]] names, as far as the word allows it. No period of a customer or another bank stops. What the word forbids is recorded with its due day. Refunds and entries inside the bank are made at once when the stop ends. Money that must leave follows **Starting again**.
4. *Its customers* hear on the same day what does not work, since when, what still works and when the next news comes. They hear again after each look under **How long**.
5. *Nobody works around it.* The bank does not send through another bank, open a second entry at the service or ask a customer to do so.

## How long

1. *The end.* A stop ends by a word of its issuer, or at the end that its checked stop word or a law names, unless the issuer has prolonged it before. It does not end because the day of the next look passes, a repair is done or nobody answers. From the end duties are due again, and **Starting again** still comes before the first new payment.
2. *A service looks again* by the end of the next business day, and then at least every five business days. Two people record whether the reason still stands. If it does not, they end the stop. After 20 business days the management of the service and that of the bank decide in writing whether the stop goes on for a stated time or the bank leaves. Leaving is question 75 in [[Owner-Choices]]. Without a decision the stop stays, is marked overdue and goes to the management again on every open day.
3. *An authority stop* without news is asked about on every fifth business day.
4. *A new stop* for the same reason within five business days after the end continues the old count.
5. *It becomes something else.* If the bank gives no answer, the hour in **Finding out** in [[Failed-Banks]] starts as with any bank. A stop word is no declaration. If a declaration comes, [[Failed-Banks]] applies from then on, and what happened under the stop stands. The stop stays recorded. If the declaration is withdrawn, the stop applies again unless it has ended.

The five and 20 days are proposals.

## Starting again

1. *The end word* comes from the issuer and is checked like the stop word. An end that was named beforehand needs no further word. A word of the stopped bank alone ends nothing. If two issuers have stopped the bank, both must end it. An end for one direction opens only that one.
2. *What the bank shows.* First, that the reason is gone, with the evidence that the issuer named when it stopped the bank. Second, that its books agree: it compares its position or balance and all open items with each service and bank that it pays through. Each difference is a case with an owner. A difference in the position or balance that no named open item explains keeps the route closed. Another one keeps only its own item waiting.
3. *What has changed.* If a key, an address or the release is new, the link check of LAU-04 comes first, or KEY-07 for a link that it covers. A bank that started from an older copy follows SYS-08 first. If nothing has changed, one link check in each direction is enough. The check moves no money and can be made during the stop, so that money going back does not miss its last day.
4. *One time.* All three sides of a service confirm the same instant for each flag, as [[Service-Setup]] asks. At FR the owner of the account and FR confirm it. No flag is on before, and there is no trial with real money of a customer.
5. *Not open yet.* From the end of the stop until the flags are on, new and waiting orders are treated as under the stop, and customers are told so. Two people on each side look at what is missing by the end of the next business day and then at least every five business days. The 20 business days of **How long** run on without a new start, and the managements then decide in writing.
6. *What leaves then.* Orders that still wait and whose time limit has not passed are tested again under the checks of their product and sent once. Money that a ban had held back needs the end of the stop, a working key and a link. A return needs no flag, also if it is late. A new transfer under EXC-03 and a payout to another bank also need the flags. The money goes at the next possible time, also if it is late. What was rejected, refused, cancelled or ended stays so. The customer can order anew.
7. *Tell the customers* whose order ended or waited that payments work again. A text that says so never asks for a login or a new order.
8. *Afterwards* each bank lists what it paid late or not at all because of the stop, and reviews what it owes. *Compensation* in [[Customer-Information]] covers proven harm. Who bears a wrong stop between a service and a bank stays open.

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each, numbers 139 to 141. They concern the reasons for which a service may stop a bank, payments that already wait at the service, and the longest time without a decision of the management.

## What stays open

- **Holding instead of settling.** The accounts for large payments in the Union and the gross settlement system in Morocco hold the payments of a suspended bank. The instant service of the Union's central banks still carries out a payment whose money was reserved before the stop. The approved rule in [[Clearing-Settlement]] settles what was accepted. If the owner prefers holding, that rule needs a change with a new review and approval.
- **The approved reason.** [[Service-Setup]] names only security. The added reason and the authority stop count only once the owner has approved this note. Until then a service has no rule for them.
- **Acts against a ban.** In Belgium an act against a published authority stop is void, and a court can declare this. Whether that reaches an item that a service accepted before and settles afterwards was not found. The rule on settlement finality speaks for the settlement. Counsel must check it.
- **Customer orders during a service stop.** Such a stop is no legal ban. In Belgium and France a refused or late order can breach S077 Articles 79(2), 83(1) or 89, at the stopped bank and at the others. Counsel must check this. Moroccan law was not compared on this point.
- **A payment duty that is due during a stop.** Which penalties and interest run on is not the same in the three countries and needs counsel. The lab reviews each case and promises nothing.
- **A wrong stop.** No text read says who pays for the harm of a service stop that was not justified.
- **Money for daily needs.** An authority can fix an amount that customers may still take out. The lab simulates none.
