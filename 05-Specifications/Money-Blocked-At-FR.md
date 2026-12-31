# Money that is blocked at FR

Draft for owner review · 2026-12-31 · Apply the shared evidence and failure rules in [[Business-Specifications]].

BE and MA each have an account at FR, and FR books the payments between BE and MA and between FR and MA there. This note says who can block a part of that money, for what, how long and what it does to payments. It is needed because the rules at FR count only free money and no rule said how money stops being free. The same money could then be promised twice, or stay blocked without an end. Nothing here is approved. Sources and limits are in [[Money-Blocked-At-FR-Evidence]] and public cases in [[Money-Blocked-At-FR-Cases]].

**The main idea.** Nobody reserves money at FR for a payment. FR books an instruction or refuses it, and there is nothing in between. Only a decision of an authority or a court, an attachment, or a wrong credit that FR has found can block a part. Every block has an amount, an owner and an end that somebody has to prove. No customer pays for it.

**What it leaves to others.**

- The rules on a bank that has failed, is silent or is stopped come first: [[Failed-Banks]] and [[Stopped-For-A-Time]]. So does [[Account-At-FR-Ends]] after the closing day of the account.
- The hold on the account of a customer of FR who pays to MA is a hold on that customer's account. It is no part of the deposit of MA. The same is true of the holds that BE and MA place on their own customers.
- How much a bank keeps at FR and when it asks for more is in [[Settlement-Money]].

**Words.**

- The *owner* is BE or MA, to which the deposit at FR belongs.
- *Blocked money* is the part of the deposit that a recorded block covers. *Free money at FR* is the booked balance less the blocked money, and never less than zero. COR-02 and COR-07 test an instruction against it. A sentence in another note about money that is reserved in a deposit at FR means blocked money.
- A *legal block* follows from an attachment, a freeze, an opposition or another decision of a court or an authority. A *block for a wrong credit* follows from a mistake of FR.

| Rule | Condition | Proposed decision |
|---|---|---|
| COR-09 | BE, MA or somebody at FR wants to keep a part of the deposit for a payment, a customer, a claim of FR or a later day | FR blocks nothing for this. Follow **No reservation in advance**. |
| COR-10 | A decision, an attachment or an opposition reaches the deposit, or FR finds that it credited the deposit wrongly | Follow **What can block money**. |
| COR-11 | A part of the deposit is blocked and a payment needs it, or money arrives | Follow **Payments during a block**. |
| COR-12 | The reason of a block ends or changes, a creditor has to be paid, or nobody decides | Follow **How a block ends**. |

## No reservation in advance

1. *One step.* FR checks an instruction and books it in one durable step, or refuses it (COR-07). It tells nobody before that the money is kept for them. An answer about the balance is a fact about that moment and no promise.
2. *Instructions that wait.* If a check or an opposition at FR stops an instruction, or a record is missing, FR books nothing and blocks nothing for it. When it goes on, FR tests the free money again. The money cannot be promised twice in the meantime, because the owner itself counts every payment that it has sent as money that is gone (LIQ-01). An opposition that names the deposit is different, see the next part.
3. *The owner's own plans.* A bank that wants to keep money for a return or a payment does so in its own count under [[Settlement-Money]]. It does not ask FR. FR refuses such a request, and it changes nothing.
4. *No claim of FR.* FR never blocks or takes money for a claim of its own against the owner, also not for a fee or for a claim that it expects. It reports the claim. This is the same as in [[Account-At-FR-Ends]] and [[Failed-Banks]].

## What can block money

**A legal block.**

1. *From when.* The block counts from the time at which the decision reaches FR, or from a later time that it names. FR records both that time and the time of the entry. The entry and the bookings on this deposit stand in one order. A booking before the block stands. If FR booked a debit after the decision had reached it and before the entry, that is a mistake of FR. It becomes a case, and neither the owner nor a customer pays for it.
2. *First everything.* One authorised person at FR blocks the whole deposit against debits at once. On the same business day two people from compliance check where the decision comes from, whom it names and how much it covers. FR then blocks what **Restricted amount** in [[Account-Lifecycle]] gives for the account of a company at FR without protected money. For an attachment by a creditor this is the whole balance for the first 15 working days, and then only the attached amount.
3. *Wrong bank.* A decision that names a customer of BE or MA, and not the bank, blocks nothing in the deposit. The money there belongs to the bank. FR tells whoever sent the decision that it has no account of this customer. It names neither the bank nor a payment unless the law asks for that. An opposition or a freeze that names one payment follows [[Stopped-Payments]].
4. *A freeze of the bank itself.* If BE or MA is on a list, the whole deposit is frozen, together with everything that would be added. FR also takes no new instruction for or against it, see the next part.

**A wrong credit.**

5. *Which part.* If FR finds that it credited the deposit twice, with too much or for the wrong bank, one operator can block this amount at once. The block covers at most the money that is free at that moment. It never covers a later credit. FR tells the owner at once which booking it doubts and why.
6. *Two business days.* The owner answers by the end of the next business day with the entry in its own books and the payment that it belongs to. By the end of the business day after that, two people at FR who did not make the booking decide. They compare the instruction, the journal and the answer.
7. *Result.* If the mistake is proven, FR corrects it once by a new linked entry in the deposit and in the account that was wrong on the other side, and the block ends in the same step. If it is not proven, or the owner disagrees with a reason that FR cannot refute, the block ends and the booking stays. The difference is an open item of FR (OWN-02).
8. *Too late.* If the owner has already used the money, FR does not wait for the next credit to take it. The missing part is an open item of FR and a claim against the owner. The owner pays it with money from the source, and only after its own people have confirmed the mistake.

**What every block says.** The deposit, the kind, the issuer or the doubted booking, the amount, both times, who entered it, who confirmed it, the person in charge and the next day on which somebody looks at it. Two blocks never count the same euro twice, as **Shared money** in [[Account-Lifecycle]] says.

## Payments during a block

1. *The owner knows.* FR tells the owner on the same day the amount, the time and the kind of block, by the normal link. If the law forbids to name the reason, FR says only which amount cannot be used. If it forbids even that, the statement shows the booked balance, and a refusal says that too little usable money is there. The statement of FR shows the booked balance, the blocked and the free money.
2. *The owner counts.* From the notice on, the blocked money is no cover under LIQ-01. The owner sends no instruction that FR would refuse, and asks the source for what is missing under LIQ-03. It does so only if the block does not reach new money. If it does, or if the owner does not know, it asks for none and takes no new order that needs this deposit. The customer gets ROUTE_UNAVAILABLE.
3. *Instructions that are already on the way.* FR books those for which the free money is enough, in the order in which it received them. It refuses the others under COR-02. The payer's bank then ends the hold of its customer once. The notice under LIQ-07 says that the bank could not use enough money at FR, and that neither the customer nor the payee did anything wrong. It does not name the creditor or the decision.
4. *Money that arrives.* A payment for a customer of the owner is booked as always, unless the deposit is frozen. Whether the block then also covers the new money follows from the decision. The owner credits its customer in either case and on the normal day. The block concerns the money of the bank. What the bank owes its customer does not get smaller.
5. *A frozen deposit.* From the freeze on FR books nothing for or against it. It refuses at once each instruction that is not booked, in both directions, so that no payer's money lands behind the freeze. This differs from the frozen account of a customer, which is credited, because here the payee is a customer of another bank. BE, MA and FR take no new order that needs this deposit. What was booked before stays booked, and the owner credits its customer if its own country allows it.
6. *Returns.* A return needs free money like a payment. If the block prevents it, the money stays in suspense at the bank that owes it, and the periods of [[Unfinished-Payments]] run on. A refund that a bank owes its own customer never waits for a block.

## How a block ends

1. *A legal block* ends only with the proof that **Proof of an ending** in [[Account-Lifecycle]] asks for. The end of the 15 working days after an attachment narrows the block to the attached amount and needs only its date. Time alone ends no other legal block.
2. *Paying a creditor.* FR pays a creditor only when **Paying the creditor** in [[Account-Lifecycle]] allows it. FR debits the deposit once and credits simulated funding, and the block falls by the same amount in the same step. The owner debits simulated funding and credits its account at FR when it has the proof. The debt that was paid is outside the lab. No customer's account is touched.
3. *A block for a wrong credit* ends with the decision, and at the latest at the end of the second business day after FR told the owner. If nobody has decided by then, it ends by itself. The booking stays, FR alerts its last decision maker, and the difference is an open item of FR.
4. *Somebody looks.* Two people at FR look at every legal block on every fifth business day. They ask the issuer or the creditor whether it still stands and record the answer. After 20 business days the managements of FR and of the owner look at it once a month. A block without a document that names this owner and an amount, or the whole deposit, is a mistake. FR ends it at once with the reason, if the two people of point 2 under **What can block money** agree.
5. *After the end* the money is free in the same step. FR tells the owner at once. FR does not take up instructions that it refused. The owner works out its cover anew, and orders that still wait there leave as **What leaves first** in [[Settlement-Money]] says.
6. *At each cut* both banks compare the booked balance and the list of blocks (OWN-04). A block that only one side knows is a difference with an owner. If the law forbids FR to tell, FR lists it for its own auditor only.
7. *A restart from an older copy.* FR enters the blocks again from the decisions and its records outside the bank before it books any debit on the deposit.

The two business days, the fifth day and the 20 days are proposals.

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each, numbers 156 and 157. They concern a reservation on request, and what FR may do when it finds a wrong credit.

## What stays open

- **Whether such a deposit can be attached like any other account.** No text or ruling was found that treats the account of a bank at another bank differently, and none that says it is the same. The draft blocks the money. If counsel finds that it may not be attached, FR would have blocked payments without need.
- **A payment that was sent and not booked when an attachment arrives.** The draft refuses it if the free money is not enough. French rulings on customers' accounts point the same way (S338). A creditor or a payer could argue otherwise.
- **What the owner may learn.** Which decisions FR must keep secret from the owner follows from each law and was not looked at one by one.
- **MA's money in euros.** Whether a Moroccan bank has to report a block abroad to its authorities was not found.
