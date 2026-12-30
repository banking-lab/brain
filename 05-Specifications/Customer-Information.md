# Customer information

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says what a bank tells its customer about a payment and an account: in the contract, before an order, after it, on a refusal and in regular statements. Sources and limits are in [[Customer-Information-Evidence]]. Public cases are in [[Customer-Information-Cases]]. What an account shows between two statements is in [[Account-View]]. Opening an account, yearly tax documents and advertising are outside this note.

**Which rule comes first.** These rules decide what a message contains and how it reaches the customer. They never decide what happens to the money. ENT-07 and VOP-01 to VOP-04 keep the name check and its warning. INS-17, INS-18 and INS-19 keep the time and meaning of the result of an instant payment. SUS-08 and SUS-09 keep back a reason that must stay secret, and nothing here overrides them. EXC-07 to EXC-12 decide about a payment that was not ordered. Periods are counted as in [[Counting-Periods]] unless a rule here says otherwise. That note also says what the contract of the Moroccan bank states on months and years.

**Provided and made available.** The bank *provides* information if it sends it or actively says where it is. It only *makes it available* if the customer has to look for it.

At BE and FR the law lets a customer who is no consumer agree to less for most of this information, but not for the notice of a refusal. The lab gives every customer the same information, as a local choice. For MA each point without a Moroccan source in the evidence note is a local choice too.

## Rules

| Rule | Condition | Decision |
|---|---|---|
| INF-01 | An account can make or receive payments | The contract names every item of **What the contract says**. The customer can ask for it at any time and gets it free of charge on a durable medium. |
| INF-02 | The bank wants to change the contract, a price or anything in **What the contract says** | Provide the change at least two months before it applies. Follow **Changes**. |
| INF-03 | A payer fills in an order and has not yet authorised it | Show every item of **Before an order** without being asked. The law at BE and FR asks for the time and the charges only if the payer wants them. |
| INF-04 | An order is received or ends, or a payment of the customer is debited, changes its state, comes back or is refunded | Tell the payer at each step of **After an order**. |
| INF-05 | A payment from somebody else is credited to a customer | Tell the payee without undue delay what **To the payee** lists. |
| INF-06 | The bank refuses an order | Follow **Refusal**. |
| INF-07 | A calendar month ends | Provide a statement under **Statement**. |
| INF-08 | A calendar year ends | Provide the overview under **Yearly charges**. |
| INF-09 | The bank provides any information under these rules | Follow **How it reaches the customer**. |
| INF-10 | Required information was not given, came late or was wrong | Follow **Missing or wrong information**. |

## What the contract says

1. The bank, its address, how to reach it, its supervisor, and the public register with the bank's number there.
2. Which services the account has, and which details an order needs. For a transfer the account number decides where the money goes.
3. How the customer agrees to an order, and until when it can be withdrawn.
4. When an order counts as received, the daily cut-off and the maximum time of each service. For an international payment the time is an agreed one, because the EU maximum does not apply.
5. Every charge, and the rate or the way in which the rate is set.
6. Spending limits, and how to change them.
7. How to keep the login safe, how to report its loss, how the bank warns about a fraud, and when the bank may block the login.
8. By when a payment that is wrong or was not ordered must be reported, and who bears which loss.
9. Which information comes when, in which form and language, and to which address. What equipment and software the customer needs, and the right to get the contract terms at any time.
10. How long the contract runs, how it is changed and ended, which law applies, and where a complaint can go.

The law also lists rights for cards with two brands and refunds of direct debits. The lab has neither.

## Changes

- The notice names the old and the new text, the day it starts, and the right to reject it. A customer who rejects it may end the contract free of charge until that day.
- Silence counts as consent only if the contract says so and the notice repeats it. For a consumer REVIEW first checks whether using silence for this change is fair.
- A better interest or exchange rate can apply at once. So can a change that only follows an agreed reference rate, if the contract allows this. The customer is told of a new interest rate as soon as possible.
- An order keeps the terms under which the payer authorised it.
- A change that the customer rejected does not apply to this customer, and neither does one that met silence without such a clause. The old terms go on until the contract ends. If the bank wants to end it for that reason, ACC-31 applies with reason 5 of END-02, and for a basic account only with a ground of END-03. On a joint account a change applies only if every holder agreed, or stayed silent where silence counts. The rejection of one holder keeps the old terms for the whole account, and the bank tells the others. These are local choices.
- Without a valid notice the old terms go on too. A day that is too early does not move by itself. The bank sends a new notice.

At MA the law asks for the notice before the change applies. The two months are a local choice there.

If the change takes a product away or lowers a limit of the bank, [[Withdrawn-Products]] adds how it is carried out. The closing of a branch is no change under this part, and PRD-08 there decides.

## Before an order

| Item | Content |
|---|---|
| Parties | The account that pays, the name the payer entered, the account number of the payee and the result of the name check. Where a service has no name check, the sentence that the bank does not compare the name with the number, as WAP-07 asks at MA |
| Amount | Amount and currency. Charges, also when they are zero |
| Conversion between EUR and MAD | Both amounts, the rate and the time at which the quote ends, under FX-01. The rate comes from MA in both directions |
| Time | Same bank: at once. Ordinary: when the order counts as received and the last day on which the payee's bank gets the money. Instant: ten seconds after receipt for the result. International: the day on which the agreed time in UNF-01 ends, and that crediting the payee can take longer |
| Withdrawal | Until when the order can still be withdrawn. For an ordinary order after the cut-off or on a closed day the law does not settle this. SCT-02 says what the bank does with such a request, and SCT-22 in [[Transfer-Recovery]] keeps the open question. The display then says until when the payer can ask for it, which is the moment at which the order counts as received, and that the bank sends nothing until it has decided on a request that came before |

MSG-02 asks for a quote on every international order. If a bank at BE or FR sends euros to MA, it shows the quote that MA gave, says that MA converts the euros and adds no rate of its own. Without a valid quote there is no order. The payer is told that MA credits the payee only when its own checks allow it, so the amount in dirhams is what MA owes at that rate and no promise of a day.

A changed item starts a new display and needs a new consent. The record keeps what was shown and when.

## After an order

| Step | The payer learns | When |
|---|---|---|
| Received | Reference, payee as entered, account number, amount, charges, time of receipt. If the order waits, from when it counts as received | At once. A local choice for an account with a contract, because the law asks for it only for a single payment without one |
| Debited | The same reference and payee, the amount in the currency of the account, charges, rate and amount after conversion, value date | Without undue delay. The lab shows it in the same step as the booking and sends the notice at once |
| Result of an instant payment | Success, refusal or not yet confirmed, under INS-17, INS-18 and INS-19 | At once, free of charge |
| Ordinary or international payment, settled or booked for the payee's bank | That the payee's bank has the money, and when. Never that the payee was credited, unless that is proven | [[Account-View]] shows it as soon as it is proven. A separate notice only if an earlier one said that the result is open, or if [[Unfinished-Payments]] asks for one |
| Order ends before sending without a refusal, for example because it was withdrawn or denied | That it will not be sent, and what happened to the hold | At once |
| Cancelled at the service after sending, at the request of the bank, also after the payer denied the payment | That the payment did not take place, or for a second sending that only the second one did not, and what happened to the hold or the debit | On the same business day as the bank learns it |
| Refused by another bank or by the service after sending, not instant | That the payment did not arrive, the reason under **Reasons from another bank**, and what happened to the hold or the debit | On the same business day as the bank learns it |
| Money comes back and is credited to the payer | Reference of the original, amount, value date and the reason. If it is less than the payment, how much is missing | On the same business day as the credit |
| Money comes back and is not credited | Reference of the original, that it came back, and that it covers an amount that the customer already has back or is still being checked | On the business day on which the bank learns it |
| Refund or correction by the bank, also under WAP-02, WAP-05 and EXC-12, and a debit to which a payee agreed under those rules | Reference of the original, amount, value date and why. Each notice goes only to the customer whose account it is | On the same business day as the credit or the debit |
| Held, or without a result, longer than announced | Whether the order was sent, that its result is still open, and what the rule for that case allows the bank to say | Once, on the business day on which the announced time ends, as soon as no result can come in time any more. For an ordinary payment this is when the question at 16:30 under SCT-21 has brought no result. If the result comes before that moment, no such notice is sent |

If the money is credited to a restricted account and cannot be used, the notice says so in the way that **To the payee** describes. If a return is credited only in part, one notice names both parts. If a hold stays for a reason that must stay secret, SUS-09 gives the text.

- **Who was paid.** The reference alone is not enough. The notice names the payee in a way that the payer recognises. It shows the name that the payer entered and the account number, and says if the name check found a difference. That this is enough to identify the payee of a transfer is a reading of the lab. A name that the name check returned is shown as VOP-01 to VOP-04 allow, never more than that.
- **Honest words.** A notice says what the record proves. “Sent” does not mean “arrived”. “Arrived at the payee's bank” needs the settlement or the confirmation that the rule of the service requires. Without a result the notice says that it is not yet known.
- **Reasons from another bank.** Give the reason in plain words, unless it would reveal a death, a loss of control, a restriction or a suspicion. Then say only that the payee's bank could not credit the payment. The same holds for the result of an instant payment. If the payment failed because this bank had too little money at the service or at FR, LIQ-07 in [[Settlement-Money]] gives the words.
- **One event, one notice.** The step that decides the event also records the duty to send the notice. After a crash the bank sends the missing one. If it may have been sent already, it is sent again with the same number, marked as a repeat.

## To the payee

Reference, the payer's name as received, the text sent along, the amount credited, charges, value date, and at a conversion the rate and the amount before it.

If the money is credited but cannot be used, the notice says so and gives the reason only as far as the rule that restricts it allows. Money that stands in suspense is not credited, so this rule sends no notice. The rule that keeps it there decides whom to ask or tell. For an international payment at MA that is step 4 of **Money that cannot be credited** in [[Unfinished-Payments]].

## Refusal

This part covers a refusal by the payer's own bank, before it sends the order.

1. *Content.* The order, that it was refused, the reason in plain words and, if a mistake caused it, how to correct it. The notice says that no money left the account and that a hold, if there was one, has ended. If SUS-09 gives the text, only that text is used.
2. *Reason.* It is true and specific, for example that the available money is not enough, that the account number is not valid or that the daily limit is reached. A code alone is not enough. If the reason must stay secret, SUS-09 gives the text.
3. *Time.* At once after the decision. The latest moment is the end of the execution time: the time of the result for an instant order, the end of D+1 for an ordinary one, the end of the business day of receipt for a payment inside one bank, and the agreed time for an international one. This also holds for an order that ends because the account closes.
4. *Effect.* A refused order counts as never received, so no execution time runs for it. A corrected order is a new order with a new consent.
5. *Charge.* None. The law at BE and FR would allow a reasonable one if the contract says so.

## Statement

- *Period.* Every calendar month, for every account, also without an entry. The law gives the payer a right to this at BE and FR and asks for one at least every three months at MA. The bank provides it by the fifth business day of the next month, a proposed value.
- *Head.* The words “account statement”, the bank with its address and branch, the holder or holders with name and address, account number, currency, first and last day.
- *Money.* The booked balance at the start, every entry, and the booked balance at the end. Start plus entries equals end. If the account is not explained yet after a restore, *After a restore* in [[Operating-Day]] comes first.
- *Each entry.* What it is, reference, the other party, amount, credit or debit, date of execution, value date, each charge or tax, and at a conversion the rate and both amounts.
- *Beside the balance.* Money that is held, contested, restricted or in quarantine at the end is listed separately, with its amount and the reason that may be told. It changes neither an entry nor the booked balance.
- *Corrections.* An entry on a statement is never changed or removed. A correction is a new entry that names the old one.
- *Checking.* The statement asks the customer to check it and to report an error at once. At BE and FR it names the 13 months after the debit, or at BE also after a credit, as the latest time for a payment that was not ordered or went wrong. At MA it names the period of the contract. The model contract has at most 30 days after receipt. A later report is still taken in and decided under EXC-11. The statement says so too, because a customer could otherwise believe that it is too late. Question 6 in [[Owner-Choices]] can change this.
- *At MA also.* The address of the head office, the bank identity details of the account, and for each entry the name from the central bank's list of common operations. The law also asks for the rate, amount and method of interest and commissions. The lab has none.
- *Paper.* A customer who asks gets one copy on paper each month, free of charge. The law requires this at FR. It is a local choice at BE and MA.
- *End.* An account that closes gets a last statement up to the closing day, before the customer loses the login.

## Yearly charges

| Bank | Who gets it | By when | Content |
|---|---|---|---|
| BE | Consumers | The last day of February | Title “relevé de frais” with the common symbol, the standard names of services and the link to the official website that compares charges. For each service the unit price, how often it was used and the total. Interest rates and totals. Total of all charges. Free on paper if the consumer asks |
| FR | Natural persons and associations | 31 January | For each kind of service the number and the subtotal. Total of all charges and interest on a debit balance |
| MA | Every customer | Two months after the end of the period | Six groups: account and subscriptions, means of payment, credit, securities, savings and investments, incidents. For each the number and the total |

The lab charges nothing, so every amount is zero. It still provides the overview, with the services that were used. That is a local choice, as is sending it to all other customers at BE and FR in the same form. An account that closed during the year gets one for its part of the year.

## How it reaches the customer

1. *Durable medium.* The customer can keep the text and reproduce it unchanged. The bank cannot alter it afterwards. A mailbox in online banking meets this if it stays open to the customer for an adequate time. Five years is a proposed value. If the login ends earlier, the bank first offers a copy.
2. *Active notice.* If the text lies in the mailbox, the bank also sends an e-mail or a letter to the address that the contract names and that the customer uses with others too. It says that something new is there and shows no account data. A message in the mailbox itself is no such notice. A customer can choose to be told of an ordinary debit or credit only by the statement. For everything else the notice is always sent, also for the result of an instant payment, a late order, a refund and the correction of a wrong notice.
3. *Who.* Every current holder of a joint account. An agent or director sees what the mandate covers. After a loss of authority CFG-06 decides, and after a death or a loss of control the rules of [[Account-Holder-Events]] and [[Joint-Account-Events]]. As a local choice, after a closure the former holders or their verified representative get the notices on what is still open, by letter or e-mail to the last known address. The notice says what is due to them and how to say where it should be paid. Nobody else gets anything under this note. A person who only paid or received money learns nothing about the account of the other beyond **Reasons from another bank**. The one exception is what WAP-03 and **What the payer learns** in [[Wrong-Account-Payments]] give a payer for a claim in court. What everybody can ask about own data is in [[Personal-Data]].
4. *Language.* Plain words. At BE the language of the region where the service is offered, at FR French, unless another was agreed. At MA the language of the contract.
5. *Cost.* Free. The bank may charge only for more, more often or by another way than these rules, if the customer asked for it and the price was agreed.
6. *Not delivered.* If the e-mail or the letter comes back, the bank uses another agreed channel on the next business day and asks the holder for a new address. The text stays in the mailbox. What was not delivered is not recorded as provided. If no other channel exists, the bank keeps the text, marks the address as not valid and searches once for a new one. It hands over the text and asks for an address at the next contact. No period of the customer runs meanwhile. For a letter that ends the account *Delivery* in [[Ending-Accounts]] applies.
7. *Day of delivery.* A receipt or the customer's own statement can prove the day. If neither exists, a letter counts as delivered on the fifth business day after the posting, and a text in the mailbox on the day of the active notice. The bank must prove that posting or notice. If the customer credibly says that the text came later, that day counts. If the customer credibly says that it never came, the bank gives it again and the period starts then. REVIEW decides a doubt. A rule of law on the delivery comes first, and so do point 8 and *Delivery* in [[Ending-Accounts]]. The assumed day starts a period and never replaces the proof that the bank owes for information that a law requires. The five days are a proposed value.
8. *Login blocked.* **The block** in [[Lost-Logins]] says how a text reaches a person who cannot open the mailbox. Before the first activation of a login FLG-05 in [[First-Logins]] applies.
9. *A person who cannot read the text.* The person chooses another form, such as large print, Braille, sound or a call in which the bank reads the text out. The bank asks for this at the opening and as soon as it learns of the need, and keeps a record of each text that was read out. The bank still sends the text on a durable medium. It counts as delivered only when the person has had both. Until then no period of the person runs, except one that a law or a scheme sets. An EU directive asks that a person with a disability can perceive the information about how a service for consumers works (S585). The laws of BE and FR that carry it out were not read, and the directive names no single letters. This whole point is therefore a local choice at all three banks.

## Missing or wrong information

1. *Proof.* The bank must prove what it gave, when and by which channel. Without that proof the information counts as not given. This is the law at BE and FR and a local choice at MA.
2. *Repair.* The bank provides it as soon as it notices the gap, with the present date and a word that it is late. It never dates it back.
3. *Late report at BE and FR.* If the information after a debit was neither provided nor made available, the period of 13 months does not end the right to report this payment. EXC-07, WAP-02 or WAP-05 then applies as if the report were in time. The law asks the bank to provide this information. Making it available is enough only if the contract provides for that at regular times. If the bank only made it available without such a term, no text read settles whether the period runs. If the bank gives the information late, no law read says whether a new period starts. In both cases a report after 13 months is not rejected for its date without a decision by REVIEW.
4. *The payment itself.* Missing information alone does not undo a payment and gives no refund. A name check or its warning that was missing or wrong before the order is different, and WAP-02 decides. A customer who asks for compensation makes a complaint, and REVIEW decides.
5. *Charges and changes.* A charge that the customer did not know before the order is not debited, or is given back. The law at BE and FR says this for charges on the use of a payment instrument. The rest is a local choice. A change without a valid notice does not bind the customer.
6. *Wrong notice.* The books and the proven messages decide, not the notice. The bank corrects it at once with a new notice that names the wrong one. If the customer relied on it and lost money, REVIEW decides.
7. *Compensation.* This is the rule that lets the bank pay under points 4 and 6. REVIEW finds out whether the bank is liable under the law or the contract, and what harm the missing or wrong text or check caused. If it is liable, it owes the full harm that the law or the contract makes it repair. That includes lost gain and, where the law covers it, harm that is not financial, less what the customer already got back for it. The law sets this measure, see [[Customer-Information-Evidence]]. Two operators record the amount and its proof. The last decision maker of **When the rules leave a doubt** in [[Account-Lifecycle]] approves the amount and its booking as a loss of the bank. The bank credits it once and changes no earlier entry. A restricted or closed account follows ACC-26. If the bank is not liable, it pays nothing. The approval and the postings are a local choice. The decision of the bank never ends the customer's right to complain or to go to court.
8. *Same mistake for others.* Open an incident and look for every customer who got the same wrong or missing text. If a text reached somebody else, [[Data-Leaks]] applies too.

## Values and choices for the owner

| Value or choice | Proposal |
|---|---|
| Statement every month at MA as well | Yes. The law asks for three months |
| Statement at the latest | Fifth business day of the next month |
| Text stays available | Five years |
| Free paper copy of the monthly statement at BE and MA | Yes |
| Yearly overview with zero charges, to every customer | Yes |
