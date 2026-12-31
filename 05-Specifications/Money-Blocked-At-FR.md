# Money that is blocked at FR

Draft for owner review · 2026-12-31 · Apply the shared evidence and failure rules in [[Business-Specifications]].

BE and MA each have an account at FR, and FR books the payments between BE and MA and between FR and MA there. This note says who can block a part of that money, for what, how long and what it does to payments. It is needed because the rules at FR count only free money and no rule said how money stops being free. The same money could then be promised twice, or stay blocked without an end. Nothing here is approved. Sources and limits are in [[Money-Blocked-At-FR-Evidence]] and public cases in [[Money-Blocked-At-FR-Cases]].

**The main idea.** Nobody reserves money at FR for a payment. FR books an instruction or refuses it. It can only let one wait, for a short time and without keeping money for it. Only a decision of an authority or a court, an attachment, or a wrong credit that FR has found can block a part. Every block has an owner and an end that somebody has to prove. No customer pays for it.

**What it leaves to others.**

- The rules on a bank that has failed, is silent or is stopped come first: [[Failed-Banks]] and [[Stopped-For-A-Time]]. So does [[Account-At-FR-Ends]] after the closing day of the account. The block of the money that is still there for listed items follows this note.
- The hold on the account of a customer of FR who pays to MA is a hold on that customer's account. It is no part of the deposit of MA. The same is true of the holds that BE and MA place on their own customers.
- How much a bank keeps at FR and when it asks for more is in [[Settlement-Money]].
- Amounts, ranks and endings of attachments and freezes are in [[Account-Lifecycle]]. This note uses them for the account of a company at FR without protected money. That they fit the account of a bank is a reading.

**Words.**

- The *owner* is BE or MA, to which the deposit at FR belongs.
- *Blocked money* is the part of the deposit that a recorded block covers. *Free money at FR* is the booked balance less the blocked money, and never less than zero. COR-02 and COR-07 test an instruction against it. A sentence in another note about money that is reserved in a deposit at FR means blocked money.
- A *legal block* follows from an attachment, a freeze, an opposition or another decision of a court or an authority. A *block for a wrong credit* follows from a mistake of FR. It is a quarantine under **Balance** in [[Account-Lifecycle]].
- A *common day* is a business day of both FR and the owner.
- The *last decision maker* is the one of **When the rules leave a doubt** in [[Account-Lifecycle]], here at FR.

| Rule | Condition | Proposed decision |
|---|---|---|
| COR-09 | BE, MA or somebody at FR wants to keep a part of the deposit for a payment, a customer, a claim of FR or a later day | FR blocks nothing for this. Follow **No reservation in advance**. |
| COR-10 | A decision, an attachment or an opposition reaches the deposit, or FR finds that it credited the deposit wrongly | Follow **What can block money**. |
| COR-11 | A part of the deposit is blocked or is being checked and a payment needs it, or money arrives | Follow **Payments during a block**. |
| COR-12 | The reason of a block ends or changes, a creditor has to be paid, or nobody decides | Follow **How a block ends**. |

## No reservation in advance

1. *One step.* FR checks an instruction and books it in one durable step, or refuses it (COR-07). It tells nobody before that the money is kept for them. An answer about the balance is a fact about that moment and no promise.
2. *Instructions that wait.* If a check or an opposition at FR stops an instruction, or a record is missing, FR books nothing and blocks nothing for it. When it goes on, FR tests the free money again. The money cannot be promised twice in the meantime, because the owner itself counts every payment that it has sent as money that is gone (LIQ-01). An opposition that names the deposit is different, see the next part.
3. *The owner's own plans.* A bank that wants to keep money for a return or a payment does so in its own count under [[Settlement-Money]]. It does not ask FR. FR refuses such a request, and it changes nothing.
4. *No claim of FR.* FR never blocks or takes money for a claim of its own against the owner, also not for a fee or for a claim that it expects. It reports the claim. This is the same as in [[Account-At-FR-Ends]] and [[Failed-Banks]].

## What can block money

**The check of a letter.** One letter that nobody has checked must not end payments for good.

1. *Everything waits.* When a decision or an attachment arrives, one authorised person at FR stops all debits of the deposit at once. If it speaks of a freeze, credits wait too. FR books none of them and refuses none. It tells the owner on the same day that instructions wait, unless the law forbids it.
2. *Two people check.* By the end of the same business day two people from compliance find out where the document comes from, whom it names, what it asks and how much it covers. For a document that arrives after 17:00 or on a closed day they do so by 12:00 on the next business day. A listed name follows [[Freeze-Lists]], which is faster.
3. *The answer does not wait for this check.* A bailiff gets the declaration of point 8 within its legal time.
4. *What the check can show.*
   - The document is genuine and names the owner. The legal block counts from the time under point 5.
   - It does not concern the deposit, or a qualified reviewer records that it is false. The stop ends, and FR books what waited in the order of receipt.
   - It names the owner and a doubt is left about the sender or about whether it is genuine. A missing amount alone is no such doubt, see point 6. FR does not decide against the document. The stop goes on, and FR asks the issuer on the same day and on each business day after that. After three business days the last decision maker decides every day what goes on.
   - Nobody has finished in time. The stop goes on, and the last decision maker takes over at once.
   - *How long an instruction waits.* One of BE or MA is rejected only when its limit under UNF-03 is reached. A payment of a customer of FR that has not been booked ends at its **Time limit** under UNF-02, and its hold is lifted once. So no payer waits longer than for any other payment without a result. A return goes on waiting, and UNF-05 says when its sender asks for it.

**A legal block.**

5. *From when.*
   - *An attachment* or another decision that is served on FR counts from the time at which it reached FR, or from a later time that it names. A booking before that stands. If FR booked a debit after it and before the stop, that is a mistake of FR. If money is then missing for the creditor, it is an exposure of FR with the days of EXC-13. Neither the owner nor a customer pays for it.
   - *A freeze* counts from the moment that [[Freeze-Lists]] names for its list, also if FR learns of it later. A booking in between is a breach. FR reports it to the authority and reverses nothing without its permission. It is a case with a person in charge, who looks at it once a month until the authority has answered. The payee's bank treats a credit from that time like one that was booked before the freeze.
   - FR records the time from which the block counts, the time of the stop and the time of the entry. The entry and the bookings on this deposit stand in one order.
6. *How much.* FR blocks what **Restricted amount** in [[Account-Lifecycle]] gives.
   - A French attachment covers the whole balance for the first 15 working days, and then only the attached amount. For a protective one the 15 days rest on guidance of the tax administration. A European order covers only its amount, and so does a French tax attachment below €2,000.
   - A freeze covers everything, with everything that would be added.
   - A decision that names no amount covers the whole balance until the amount is decided. FR asks for it on the same day. This is a cautious local choice. An attachment without an amount can be void in France, but FR does not decide that itself.
   - A second attachment follows **Several at once** and **Shared money** there. The same euro is never counted twice.
7. *Whose money.*
   - *A creditor who names a customer* of BE or MA, and not the bank, blocks nothing in the deposit. The money there belongs to the bank. FR answers that it has no account of this customer. It names neither the bank nor a payment unless the law asks for that.
   - *An authority* that freezes a customer of BE or MA is no creditor. FR gives it the full answer that the law asks for. Payments that name this person follow [[Stopped-Payments]] and not this note, and so does an opposition that names one payment.
   - *BE or MA on a list.* The whole deposit is frozen. A freeze also reaches money that a listed person controls. If a listed person may control the owner, compliance decides on the same day. Until then debits and credits wait as in **The check of a letter**, and FR refuses none. If it is not decided on that day, the last decision maker takes over at once.
8. *Telling the creditor or the authority.*
   - *An attachment.* FR declares at once, or by the next working day if it was served electronically, what **Declaring to a creditor** in [[Account-Lifecycle]] asks for. It names the booked balance, a doubted credit, each earlier block and each payment that is not decided yet. French bailiffs must serve a bank electronically, so a letter on paper is a reason for doubt in itself.
   - *A European order* has its own form, due by the end of the third working day.
   - *A freeze* is reported at once to the minister in charge of the economy, with the frozen money, each credit to it, and each payment that FR refused or booked against the freeze. If a regulation of the Union asks for more, such as what moved in the two weeks before the listing, FR sends it within two weeks at the latest.

**A wrong credit.** The mistake is one of FR's own books. An amount that another person sent by mistake is none.

9. *Which part.* If FR finds that it credited the deposit twice, with too much or for the wrong bank, one operator can block this credit at once, as far as it is still there. **Balance** in [[Account-Lifecycle]] says how much that is: the owner's own money counts as spent first, and later money never fills the gap again. If the balance has been at €30 since a wrong credit of €100, only €30 are blocked, also if the balance is €530 now. FR tells the owner at once which booking it doubts and why.
10. *The one who lost money comes first.* A customer of FR who was debited without an order gets the money back under EXC-07, by the end of the next business day at the latest. A bank whose deposit was debited without an instruction, or twice for one, gets the amount back on the day on which two people at FR have found that no instruction covers the debit. The bank that should have got the credit gets it on the day on which two people at FR have found that its booking is missing. FR pays all of them from its own money, as **Items** in [[Bank-Own-Accounts]] says for a customer. None waits for the owner of the deposit.
11. *Two common days.* They count from the end of the day of the block. By the end of the first the owner answers with the entry in its own books and the payment that it belongs to. By the end of the second two people at FR who did not make the booking decide. They compare the instruction, the journal and the answer. Silence proves nothing. If the owner gives no answer, they decide with FR's own records, for example with one instruction that has two bookings.
12. *Result.*
    - *Proven.* FR corrects it once by a new linked debit of the deposit, at most what is blocked, and lowers its exposure from point 10. The block ends in the same step.
    - *Not proven*, or the owner gives a reason that FR cannot refute. The block ends and the booking stays. What FR paid under point 10 stays an exposure of FR (OWN-02).
    - FR blocks the same booking a second time only if it has a proof that was not there at the first decision.
13. *Why FR may do this alone.* A booking between the banks is final (COR-07), and no bank reverses an entry of FR alone. This is the one exception. It undoes a booking that no instruction covers, and never a payment that somebody ordered. FR may use it only if the agreement on the account says so before the account opens, both for the block of two days and for the correction. That is the recorded right to debit that ACC-28 asks for. Without that agreement FR asks the owner, and only the owner's written consent allows either.
14. *Too late.* If the owner has already used the money, FR does not take it from the next credit. The missing part is an exposure of FR and a claim against the owner. The owner pays it with money from the source, and only after its own people have confirmed the mistake. If the owner does not confirm it, **A day for every exposure** in [[Payment-Exceptions]] gives the days on which FR decides.

**A wrong credit and a legal block together.** Both marks stay, in whichever order they came. The two people still decide in their two days whether the mistake is proven.

- *A freeze.* FR corrects nothing without the permission of the authority.
- *An attachment.* The doubted credit does not count towards the attached amount, because it may not belong to the owner. During the 15 working days FR corrects nothing. After them it corrects the mistake only if the rest of the balance covers the whole attached amount. If it does not, the credit stays blocked. FR corrects at the creditor's cost only if the creditor agrees or a court decides.
- *Any other legal block.* FR corrects nothing until the issuer has answered.
- If the mistake is not proven, the money is the owner's from the day of the credit, and the legal block reaches it as if there had been no doubt.
- As long as FR may not correct, the difference is its own exposure under ACC-28, with a monthly look.

**What every block says.** The deposit, the kind, the issuer or the doubted booking, the amount, the three times of point 5, who entered it, who confirmed it, the person in charge and the next day on which somebody looks at it.

## Payments during a block

1. *The owner knows.* FR tells the owner on the same day the amount, the time and the kind of block, by the normal link. If the law forbids to name the reason, FR says only which amount cannot be used. If it forbids even that, the statement shows the booked balance, and a refusal says that too little usable money is there. In every other case the statement shows the booked balance, the blocked and the free money.
2. *The owner counts.* From the notice on, the blocked money is no cover under LIQ-01. The owner sends no instruction that FR would refuse, and asks the source for what is missing under LIQ-03. It does so only if the block does not reach new money. If it does, or if the owner does not know, it asks for none and takes no new order that needs this deposit. The customer gets ROUTE_UNAVAILABLE. While FR checks a letter, the owner takes no new order either.
3. *The owner is not told.* It may see only that FR refuses an instruction for too little usable money although its own count shows enough. From the first such refusal on it does the same as in point 2 for an owner who does not know. It asks FR on the same day for the amount that it can use and opens a case. It sends again only when FR has named an amount. If FR may name none, the management of the owner looks at it on every business day. FR says that it cannot answer and does not invent a reason. A second instruction is not sent to test it.
4. *Instructions that are already on the way.* FR books those for which the free money is enough, in the order in which it received them. It refuses the others under COR-02. The payer's bank then ends the hold of its customer once. The notice under LIQ-07 says that the bank could not use enough money at FR, and that neither the customer nor the payee did anything wrong. It does not name the creditor or the decision.
   *Orders that a customer has given and that were not sent.* Such an order waits at the bank of the payer. This is no lost route under CFG-04. The payer hears on the same day that it waits, by when it can still leave and how to withdraw it. If it has not left at its **Time limit**, UNF-02 ends it and lifts the hold once. If the deposit is frozen, the order is refused at once and its hold is lifted once, as far as nothing else restricts the money. The payer hears that there is no route and that they did nothing wrong.
5. *Money that arrives.* A payment for a customer of the owner is booked as always, unless the deposit is frozen or a freeze is being checked. **Restricted amount** in [[Account-Lifecycle]] says how much of it an attachment can reach.
   - If the attached amount is already covered, the new money is free at once.
   - If a part is still missing, the new money up to that part counts as blocked. The texts that were read point the other way, to later money that stays free. FR keeps this part apart all the same until it has an answer. That is a cautious local choice, and its risk is that the owner's money is held without a ground. By the end of the next business day two people from compliance ask the bailiff whether the attachment covers it. If there is no answer, the days of **How the fallback ends** in [[Account-Lifecycle]] apply.
   - The owner credits its customer in either case and on the normal day. The block concerns the money of the bank. What the bank owes its customer does not get smaller.
6. *A frozen deposit.* From the freeze on FR books nothing for or against it. It refuses at once each instruction that is not booked, in both directions, so that no payer's money lands behind the freeze. This differs from the frozen account of a customer, which is credited, because here the payee is a customer of another bank. BE, MA and FR take no new order that needs this deposit. What was booked before stays booked, and the owner credits its customer if its own country allows it.
7. *Returns.* A return needs free money like a payment. If the block prevents it, or if the deposit that should get it is frozen, the money stays in suspense at the bank that owes it, with payer, payee and original.
   - The periods of [[Unfinished-Payments]] run on. A day that is missed because of the block is recorded so. It is no refusal and no income.
   - The item has an owner at that bank, who looks at it once a month and asks FR whether the return can go. If the deposit is frozen, the question whether the return is allowed goes to the authority of FR.
   - The bank tells its own customer on the day on which this is known, and at each change, that the money is there, that it cannot be sent now and that the customer did nothing wrong. It names a reason only if FR has given one that may be told. It also tells the other bank, which tells its customer in the same way.
   - The payer does not wait for the creditor of another bank. UNF-09 in [[Morocco-Lab-Choices]] says when the payer's bank offers the amount from its own money. An attachment does not stop that offer, and a freeze that needs a permission does.
   - The return leaves on the first day on which it can. A refund that a bank owes its own customer never waits for a block.

## How a block ends

1. *A legal block* ends only with the proof that **Proof of an ending** in [[Account-Lifecycle]] asks for. The end of the 15 working days after an attachment narrows the block to the attached amount and needs only its date. A national freeze in France runs for a set time and can be renewed. It ends by its date only with the finding of **A name leaves the list** in [[Freeze-Lists]] that it was not renewed. Time alone ends no other legal block. A doubt about the document ends none either. FR keeps the block and asks the issuer on the same day.
2. *An attachment that meets a freeze.* An attachment that arrives after a freeze has no effect on the money without the permission of the authority, also if it is only protective. FR records it, declares the freeze to the bailiff and pays nothing. If the freeze comes second, the attachment stays recorded, but the freeze also counts against a creditor with an earlier right. FR pays the creditor only with the permission of the authority.
3. *Paying a creditor.* FR pays a creditor only when **Paying the creditor** in [[Account-Lifecycle]] allows it. FR debits the deposit once and credits simulated funding in the step that sends the money, and the block falls by the same amount in the same step. This differs from OWN-03, which waits for the receipt, as in COE-05, because the deposit must not be paid twice. If the money comes back, FR reverses both lines and the block covers it again. The owner debits simulated funding and credits its account at FR when it has the proof. The debt that was paid is outside the lab. No customer's account is touched.
4. *A block for a wrong credit* ends with the decision, and at the latest at the end of the second common day. If nobody has decided by then, it ends by itself. The booking stays, FR alerts its last decision maker, and the difference is an exposure of FR. Only a legal block on the same money keeps it, as said above.
5. *Somebody looks.* Two people at FR look at every legal block on every fifth business day. They ask the issuer or the creditor whether it still stands and record the answer. After 20 business days the managements of FR and of the owner look at it once a month. If the owner may not know of the block, only FR does.
6. *After the end* the money is free in the same step. FR tells the owner at once. FR does not take up instructions that it refused. The owner works out its cover anew, and orders that still wait there leave as **What leaves first** in [[Settlement-Money]] says.
7. *At each cut* both banks compare the booked balance and the list of blocks (OWN-04). A block that only one side knows is a difference with an owner. If the law forbids FR to tell, FR lists it for its own auditor only.
8. *A restart from an older copy.* FR enters the blocks again from the decisions and its records outside the bank before it books any debit on the deposit.

All days and hours that name no law are proposals, such as 17:00 and 12:00, the two common days, the fifth day and the 20 days.

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each, numbers 158 and 159. They concern a reservation on request, and what FR may do when it finds a wrong credit.

## What stays open

- **Whether such a deposit can be attached like any other account.** No text that was read exempts the ordinary account of a commercial bank at another bank. The exemptions that were read protect central banks and accounts in payment systems, and FR is no such system. In one case creditors attached claims of a foreign bank at a French bank, and two French courts upheld it. Whether one of those claims was an account like this one is not said. Counsel must confirm it. If the account may not be attached, FR would have blocked payments without need.
- **A correction after an attachment or a freeze.** French law lists the operations that may still lower the balance after an attachment. The correction of a mistake by the bank is not on the list, and no ruling was found. The draft therefore never corrects at the creditor's cost alone.
- **A payment that was sent and not booked when an attachment arrives.** The draft refuses it if the free money is not enough. One French ruling on a customer's account points the same way (S338). A creditor or a payer could argue otherwise.
- **Instructions that wait during the check.** No text that was read says how long a bank may take to check an attachment. The French time limits for carrying out a payment do not count here, because one of the two banks is always outside the European area, and for a payment between BE and MA neither is in France. FR moves no money meanwhile and answers the bailiff in time. The cost is that a few payments arrive later.
- **What the owner may learn.** Which decisions FR must keep secret from the owner follows from each law and was not looked at one by one. For a European order the law lets FR tell the owner.
- **A bank that belongs to a state.** French law asks for the permission of a judge before the property of a foreign state is attached. BE and MA are private banks in the lab.
- **MA's money in euros.** Whether a Moroccan bank has to report a block abroad to its authorities was not found.
