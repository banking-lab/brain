# Messages under a reported key

Draft for owner review · 2026-12-31 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Somebody reports that a signing key between a bank and the ordinary service may be in other hands. [[Handed-Over-Cases]] says what the bank then stops and tells. This note says what the service does, and what happens to messages that it received, still holds or has settled before the report. It is for the first release: an ordinary payment in euros between BE and FR. It stops safely and does not solve the case. Public cases are in [[Stolen-Key-Cases]]. Everything is simulated.

**What this set leaves to others.** These points are not part of an approval of this set:

- a new key after a theft, and work that goes on with it, in [[Bank-Keys]]. No key is renewed in this release, as **Link check** in [[Bank-Start]] says
- who bears a loss between the banks, question 83 in [[Owner-Choices]]
- a key of the link on which banks check names. NCK-03 in [[Name-Check-Link]] is the rule for it
- whether the theft is a major incident, and the report to the authority and to customers, in [[Data-Leaks]]. S613 Articles 17, 19 and 23 ask for both
- instant payments and payments with MA.

If such a point occurs and no approved rule covers it, the case goes to REVIEW, no money moves on a guess, and every time limit goes on running.

**How this fits two approved notes.** [[Signing-Keys]] isolates a message that a stolen key signed, as long as no rule for it is approved. It also says that a message that passed the check keeps this result, and that only a rule on theft can change that. [[Handed-Over-Cases]] lets an item that already waits settle. For this payment the time of the report divides the two. What the service receives from then on is isolated. What it received before keeps its result, and the bank can have a forged item cancelled as long as it waits. This rule takes the place of KEY-05 and KEY-06 in [[Bank-Keys]] for this payment.

**Words.** The *owner* of a key, the *second path* and *two people* mean what [[Signing-Keys]] says. The *people of the service* are those of [[Service-Setup]]. *Isolated* means what [[Clearing-Settlement]] says. The *report* is the first word to the service, from anybody and without proof, that the key may be in other hands. A *forged* item is one that carries the key of a bank and for which this bank has no order. Two operators of a bank who are assigned to the case speak for it about its items. Administrators do not, because they may not see an order.

| Rule | Condition | Proposed decision |
|---|---|---|
| STK-01 | The service gets a report about a key of a bank or of its own on a link between them | Stop the key for new messages at once. Leave what was received before as it is. Give its owner the list of what it signed, so that a forged item can be cancelled before it settles. Follow the five parts below. |

## From the report on

1. One person of the service, or its software, records the report with its time, its source and the key. The key is *stopped* from the recorded time on. A later report about the same key joins the case and moves no time.
2. The service isolates every message that carries the stopped key and that it receives at the recorded time or later. It rejects none, acts on none and answers none over the link. The time of its own receipt counts and not a time in the message, as KEY-03 says.
3. The service tells the owner at once by the second path, also if the report came from the owner. A call back to a number that the reporter gave does not count. For the owner this is the event of HND-01. For a key of the service, the service tells the bank on that link.
4. For the rest the service goes on. Passes run, the key of the other bank counts as before, and so does the key of the service on its other link.
5. By the second path the bank can still do three things about its items: confirm an isolated one, ask for a cancellation and ask for a result. Two operators of the bank and two people of the service take part, after a call back to the recorded contact. The service records the time at which this was complete. That is the receipt of the request.
6. If the service is closed, or its store cannot be read, one of its people writes the report down with its time, and in the same way each confirmation and request under point 5. A second person confirms them before they count, and they keep the time that was written down. They are entered before the service opens, uses a message that arrived after the report or runs a pass, also a late one.

## What came before the report

1. A message that the service received before the recorded time keeps its result. An item that waits stays in the queue and settles in its pass under CLR-07. The report alone cancels nothing, because a false report could otherwise stop genuine payments.
2. Within 30 minutes of the report, and if possible before the next window, two people of the service give the owner a list by the second path. It names each item that carries the key since the start of the run, and each cancellation that the key asked for. For an item it shows the message ID, the amount, the account number of the payee, the time of receipt and whether it waits, is isolated, has settled or has ended without settlement. Items that wait come first, in the order of their next window. An item that is isolated later is added at once.
3. Two operators of the bank compare the list with the stored instructions. For a forged item that waits they ask at once for the cancellation, as HND-02 says. For an isolated one their word that it is forged is this request, and point 4 ends it. It names the item by its time of receipt and not by its message ID alone, because the ID could hit a genuine item. If the request is recorded at the time of a window or earlier, the item does not settle in that pass. The bank books nothing for a cancelled item that it never sent.
4. An isolated item gets its finding under **Messages that a service has isolated** in [[Clearing-Settlement]]. The service first looks whether it already has the same item, also one that has settled or was cancelled. Then it is *A repeat of an item that the service already has*, even if its content is genuine. If not, a genuine one is *Valid*, and a forged one is *Not a new item*. If the bank cannot say which it is, it stays isolated, and nothing settles.
5. Money going back cannot be cancelled. A forged item of this kind that was received before the report settles if it has cover. If the bank finds it on the list, both sides record it as forged at once, and **What has settled or is booked** applies.
6. A forged item can have taken the ID of a genuine one. The later one is then isolated as a conflict and never settles under this rule. The payer gets the money back under the rules for a payment without a result or for one that ended without settlement.

## What has settled or is booked

1. A settlement stands, also that of a forged item. The service reverses nothing, and no bank reverses an entry only because of the report.
2. *A forged item of the payer's bank.* No customer of this bank is debited for it, because there is no order. The money is missing at the service, so the statement has a change without a booking. The bank keeps it as a discrepancy under REC-07 with an owner and takes nothing from a customer. It asks the other bank for the money by the second path, once. [[Handed-Over-Cases]] has the last day for it and says that the answer is no.
3. *The bank that received the money of a forged item* books it as usual. The payee keeps the credit. It takes nothing back because it hears of the forgery. The news is a sign of crime money, so CHK-12 in [[Payment-Checks]] applies at once and comes first.
4. *A forged cancellation.* The item stays cancelled. The payer has the money back once under SCT-04 and is told that the payment was not carried out.
5. *Who bears the loss* is not decided here. The amount stays an open item with an owner at the bank that is short of it, until a person decides.

## A key of the service

1. The service signs nothing more with it. Its passes go on, and it stores each notice and statement as usual. It tells the bank by the second path within 30 minutes after each pass which items of this bank settled, were rejected or came for it, and each funding event, with the settlement ID, the amount and what the bank needs to book and check them, such as the name of the payer. Two people of the service and two operators of the bank take part. For the bank this is the proof that HND-02 asks for.
2. No statement goes over this link as long as the key is stopped, although SVC-06 and BOK-06 ask for one. The call after a pass takes the place of its statement for SVC-07. For the statement of midnight two people of the service read out its position and its lines by the second path on the next open day, or at the end of the run if that comes first. Until then the cut is not proven. The service answers each question that the bank asks about a payment or a statement by the second path too.
3. The bank keeps apart each message with this key that it receives after it has heard of the report. A message that it received before keeps its result until the comparison shows that it was false.
4. Within 30 minutes after the report the service gives the bank a list of all results, funding events and statements that it sent it since the start of the run. Two operators of the bank compare them with what the bank received and booked.
5. If the bank booked a result that the service never gave, the true record of the service counts:
   - *A false rejection or cancellation.* The payer has the money back and keeps it. If the item still waits or is isolated, the bank asks at once for its cancellation. This is a fourth case beside the three that HND-02 names. If it is cancelled, the payer gets no money a second time, and the bank looks at what it owes for a payment that was not carried out, under SCT-04 and SCT-14. If it settles, the credit to the payer becomes an exposure and the payable is open again, both as a correction under BOK-02. Then SCT-18 applies.
   - *A false settlement at the payer's bank.* The payable was cleared too early. The bank corrects its own entry under BOK-02, and SCT-21 goes on until the true result is there.
   - *False money at the payee's bank.* The payee was credited without money. The difference is a discrepancy under REC-07 with an owner. Nothing is taken from the payee under this set. If a true settlement of the same item comes later, it clears the difference, and the payee is not credited again.
   - *Anything else*, such as a false Return or a false funding event, is a discrepancy under REC-07 with an owner. No customer pays for it.
6. No bank gives money back, or credits a payee, only because a result cannot be signed. SCT-07, SCT-14 and SCT-18 go on with their times.

## How the stop ends

1. *The key was safe.* The stop ends only if both of these are recorded: two people of the owner say by the second path why the key was in nobody else's hands, and two of its operators, or for a key of the service two of its people with two operators of the bank, have found every message on the list genuine. Nobody who is suspected takes part. Then two people of the service end the stop with a time and tell the other side by the second path. The key signs again only after that. Messages that arrive from then on count again. Those that were isolated get their finding as before.
2. *It was in other hands, or nobody can show that it was safe.* The stop lasts until the end of the run. The time that passes ends nothing.
3. A new report after the end begins a new stop.
4. A bank whose key stays stopped, or whose link uses a stopped key of the service, sends no more payments in this run. HND-01 and HND-02 say what becomes of its orders. It can still receive.

The record shows the report, each call with its people and times, both lists, each finding and what stayed open. It holds no secret part of a key. An ordinary log holds no name and no account number. If the time of the report or of a receipt is missing, the check that needs it is inconclusive.

## Sources and choices

The advice of NIST says that a compromised key signs nothing more, and that a signature can keep some value if the receiver can show that it held the message before the theft. What was signed before the notice needs an assessment (S632). This rule divides by the time of the report instead, because the time of the theft is often not known. A message that the thief sent between the theft and the report counts until the bank finds it. This protects less than S632 advises. The Bundesbank rejects everything that a revoked key has signed (S631). The lab isolates it instead, because a rejection is a result and gives the payer the money back. [[Bank-Keys-Evidence]] examines both sources. The rest is a choice of this lab. These choices have a legal risk for a real bank or service:

- An item that was received before the report settles, although it may be forged. If the bank does not find it before the window, its money is gone. S680 protects orders of a participant in a designated system. Whether a forged one is such an order, and whether this invented service would be such a system, is open.
- There is no new key in the run. S614 Article 7 asks a bank to have a way to replace a key that was compromised.
- A bank whose key is stopped, or whose link uses a stopped key of the service, sends nothing more. Orders that it had accepted end unpaid, and so does a genuine item that nobody confirms in time or that a forged message cancelled or rejected. S077 Articles 83(1) and 89 make the payer's bank answer for that.
- One report without proof is enough for the stop, so a false one stops the sending of a bank until the owner has shown that the key was safe, and for the rest of the run if nobody can show it. The risk under Articles 83(1) and 89 is the same.
- A payee waits for money that has settled until the service has confirmed it by the second path. S077 Article 87(2) wants it available at once when the payee's bank has it.
- A payee can keep money that no customer sent, and can use it until compliance has recorded a suspicion. A payer can keep money that was given back although the payment settled. A bank is short of it until somebody decides, also a bank that did nothing wrong when the key of the service was stolen. The other bank always answers no to a request for the money. S077 Article 92(1) gives a bank a claim if another provider or an intermediary caused what it owes under Articles 73, 89 or 90. This set does not carry that out.
- The release records the theft but reports it to no authority. S613 Articles 19 and 23 ask a real bank to report a major incident and to tell its customers if it touches their money.
- The account number of a payee and the name of a payer are read out over the second path. The law on personal data (S660) was not compared for this.

The 30 minutes are a proposed value.
