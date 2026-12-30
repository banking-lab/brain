# Requests from outsiders

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says what a bank does when somebody who is not its customer writes about a customer or a payment, and when a customer needs a paper for somebody outside. It covers a tip about stolen money, a warning of another bank, a payee who asks where the money is, a payee who wants to give money back, an old statement, a confirmation of a balance and the question of an auditor. Sources and limits are in [[Outside-Request-Evidence]]. Public cases are in [[Outside-Request-Cases]]. All people, banks and auditors in the lab are invented.

**Words.** A *tip* is a message that an account holds stolen money, belongs to a deceiver or is about to be used by one. A *stranger* is anybody whom the bank does not recognise as a customer with a right to the answer. *Compliance* is the group that decides under [[Stopped-Payments]].

**Which rule comes first.** One message can hold several things. Each part follows its own rule from the same moment, and no part waits for another. A payment that a customer did not order follows EXC-07, a wrong account WAP-04, a dissatisfaction or a claim against this bank CPL-01, a lost login LGN-01, a question about own data PDA-02, and a body with a right of its own to ask [[Authority-Questions]]. This note covers what is left.

| Rule | Condition | Proposed decision |
|---|---|---|
| ASK-01 | Somebody gives a tip | Record it and answer with the fixed text. Compliance reads it within two hours after the receipt, at any hour of any day. Follow **A tip**. |
| ASK-02 | Another bank warns of fraud or asks for money back because of it | Make sure that it is that bank. Treat the request under its own rule and also as a tip. Follow **Another bank**. |
| ASK-03 | Somebody without a right to see an account asks where a payment is, or whether an order or a picture of one is genuine | Say nothing about any person, account or order. Follow **Where is my money**. |
| ASK-04 | A payee wants to give credited money back unasked, or says that somebody asks for it | Follow **Giving money back**. |
| ASK-05 | Somebody asks for a statement of an earlier time | Follow **Old statements**. |
| ASK-06 | A customer asks for a paper that shows a balance or a payment to somebody else | Give it to the customer. Follow **Confirmation**. |
| ASK-07 | An auditor asks about a company, or a company asks for an answer to its auditor | Follow **Auditor**. |
| ASK-08 | A paper under this note was wrong, forged or went to the wrong person | Follow **A wrong or forged paper**. |

## A tip

1. *Any way.* The bank takes a tip from anybody, by any channel, at any hour and also without a name. It records the time, the words, the account or payment, what the writer attached and how to reach the writer, if given. It asks for no proof as a condition. If a writer sends a login or a code of somebody else, nobody uses it. LGN-01 then applies to the login.
2. *The answer.* Everybody gets the same text at once: “Thank you. We have recorded your message. We never say what we do with such a message or whether somebody is our customer. If money has left your account, tell your own bank at once. You can also go to the police.” It is the same whether or not the account exists, and also for a second question. At BE nobody outside may learn even that a check is possible (S520 Art 55). At FR and MA the law covers a report, and the same silence about a check is a local choice (S335 L. 561‑18, S253 Art 29).
3. *The writer is a customer who paid.* The bank also deals with the writer's own payment under the rules named above. The fixed text covers only the other person.
4. *Compliance* reads the tip within two hours, a proposed value, because an instant order can empty an account within seconds. It decides whether the tip fits a payment or something that the bank already knows. If it does, the tip raises an alert on that payment. If the bank then knows, suspects or has reasonable grounds to suspect, SUS-03 applies. The decision and its reason are recorded, also if nothing follows. At FR it also decides whether the account goes into the national file of accounts that are likely to be fraudulent (S335 L. 521‑6‑1). A tip is no such sign by itself. That is a reading, because the article leaves the judgment to the bank. An entry forbids no payment and alone ends no contract. If another bank has entered an account of FR, FR assesses it without delay. FR corrects its own entry without delay when the reason has gone.
5. *A tip alone stops nothing.* It restricts no account, refuses no order and ends no contract. Only what [[Stopped-Payments]] allows for an alert or a suspicion can hold money. An angry writer or a wrong digit could otherwise lock out an innocent person. An order that is sent before compliance has read the tip stays sent.
6. *Several tips* about one account are read together. Their number alone proves nothing, because one person can write many. A writer whose earlier tips were empty is still read.
7. *The person in the tip.* The bank does not speak about the tip by itself. If compliance needs to ask something, the question follows **What people are told** in [[Stopped-Payments]]. A tip and its writer stand in the control file of [[Personal-Data]] from the receipt. Whoever asks for a copy gets the sentences of **What the bank does not show** there, as everybody does. That this covers a tip from which nothing followed is a local choice with a legal risk.
8. *The writer.* The bank never tells the person in the tip who wrote. An authority with a valid request can learn it. No law was read that protects an outsider who gives a tip, so the text promises no protection.

## Another bank

1. *Is it the bank?* A message through the payment service or over the agreed contact channel counts as coming from that bank. For any other call, letter or e-mail the bank calls back over the agreed channel. Until that has worked, the message is the tip of a stranger and gets the fixed text.
2. *Two tasks.* A request for money because of fraud follows EXC-06, SCT-15, SCT-16 or UNF-07, with its own last day. On the day of receipt it also goes to compliance under **A tip**, because another bank says that this money comes from a crime.
3. *Compliance first, then the payee.* The payee is asked on the day of receipt, but only after compliance has read the request. If compliance has a suspicion, or has not decided by the end of that day, step 3 of **Payee bank** in [[Payment-Exceptions]] applies: compliance looks again every business day and the period for the answer runs on. The question to the payee could otherwise warn a deceiver.
4. *What is answered.* The answer to a request is the message of its scheme. A mere warning gets “received” and nothing else. The bank tells the other bank no balance, no name beyond what the payment showed, except what WAP-03 asks for, and not whether money is stopped. The laws of BE and FR let banks tell each other of a report about the same customer and payment in narrow cases (S520 Art 56, S335 L. 561‑21). Only compliance uses that way, after counsel has confirmed it for the case. No such article was read for MA, so MA gives nothing.
5. *Several victims.* Each request is a case of its own. The bank asks the payee about each one and does not share out what is left between the victims. If nothing is stopped and the payee agrees to several, each full amount is debited in the order of the agreements as long as the money is enough. For the others step 4 of **Payee bank** in [[Payment-Exceptions]] applies. If money is stopped and the claims are higher than the money, a court or an authority decides who gets it.

## Where is my money

1. *The same answer for everybody.* “We never tell others whether somebody is our customer or whether an order exists. Please ask the person who pays you. That person can ask the own bank to look for the payment. Your own bank sees what has arrived for you.” The words and the time of the answer do not depend on what the bank finds.
2. *A picture of an order.* The bank does not say whether it is genuine. Its public page tells everybody: “A picture or a message about an order does not prove a payment. An order can still be refused, and some can be withdrawn. Look at your own account before you hand something over.” The payer can get a confirmation under ASK-06, which a stranger can check.
3. *Inside the bank.* If the person names day, amount, both names and the own account number, and all of them fit one payment that was debited, the words count as a report that the money is missing. The trace of the product then starts, as *What does not end* under **Words for a payment** in [[Account-View]] says. The bank tells the payer that a trace has started. The person who asked still gets only the text of point 1. If only the account number differs and everything else fits a payment that was debited, the bank may have found a wrong account. It asks its payer to check the number, and WAP-04 follows if the payer says that it is wrong. It names no other number to anybody. If anything else does not fit, nothing starts.
4. *Own data.* The person can ask for their own data under PDA-02. If day, amount and account number fit a payment that was sent, they get what **Other people** in [[Personal-Data]] gives. Every answer to somebody without an account ends with the same sentence, whether or not there is such an order: “We do not say here whether there was an order that was not carried out.” It leaves on the last business day of the ordinary time, so that the day tells nothing. That the bank holds back an unsent order is a local choice with a legal risk at every bank. Counsel looks at it once for all such answers and not in the single case.
5. *A dissatisfied person.* Whoever says that this bank made a mistake has complained. CPL-01 to CPL-08 apply. On the point where the money is, the answer gives the text of point 1 in place of a finding and names no other person's data. At BE and FR the payee's own bank owes the payee the information on a credit (S077 Article 58). For MA no such text was read.

## Giving money back

This part covers money that was credited to a customer and that nobody has asked back through a bank.

1. *Look first.* The bank checks whether a request, a return or a correction for the same payment is open or done. If the payee has already been asked, the agreement under that request is the way, and the bank offers no second one. If compliance has not yet allowed the question to the payee, the bank does not mention the request. The payee's own order is then judged as any other order.
2. *The offer.* The customer can choose “send back” at the payment. The form fills in the account from which the money came, the name, the original reference and at most the amount that was credited. The customer can lower the amount and cannot change the account in this form. It is a new payment with a new consent, a payee check and the ordinary rules of its product. For an international payment the amount is at most the one that was credited, in its currency. What a conversion loses is not replaced. For a payment from MA to another country MAD-11 needs an express basis for the way back. Without one the form is not offered, and the customer reads: “We cannot send this payment back from here. The payer can ask for it through the payer's own bank.” That request follows WAP-07 or UNF-06.
3. *The number of the payer.* The form shows it, because nobody can agree to a payment without seeing where it goes. This is a local choice with a legal risk, because the statement in this lab names only the payer. At BE and FR the law gives the payee a reference to identify the payer and the information sent with the payment (S077 Article 58). Whether that covers the account number is open. If the message held no number, the bank does not guess one. It tells the customer that the payer can ask the payer's own bank.
4. *The warning.* It stands above the form and on the public page, the same for everybody: “Deceivers send stolen money and ask you to pass it on. Never send it to another account than the one it came from, and never more than you got. If a stranger presses you, tell them to go to their own bank. Ask us first if you are unsure. You can wait until their bank asks through us.”
5. *Another account.* If the customer orders a payment to another account all the same, SUS-07 applies. At BE and FR the fear alone allows no refusal (SUS-06). The bank says that the first payer can still ask for the money, and that the customer may then have to pay twice.
6. *A customer who reports such a stranger* has given a tip about the money on the own account. The bank thanks, records it and gives the warning. It passes the tip to compliance and does not treat the customer as a suspect because of the report. Because the warning is public, it reveals no check.
7. *After it.* The banks treat it as a new payment without a link to an earlier case, as **Payee bank** in [[Payment-Exceptions]] says. The payee's bank keeps a private note beside the first credit. If a request for the first payment arrives later, the bank asks the payee as always and reminds them of the payment that they made. The payee can refuse. If the payee agrees by mistake, both amounts leave, so the question names both.
8. *A payer who was already refunded.* A new payment is credited to that payer as any other. The payer's bank does not take it. If it learns that the payer has the money twice, REVIEW decides whether the refund can be claimed back. No text read settles this.
9. *Without an order nothing leaves.* The bank sends no credited money back on its own because the payee does not want it. A payee who only refuses to keep it is offered this form.

## Old statements

| Who asks | What the bank gives |
|---|---|
| Holder | Every statement of the own accounts that is still kept |
| Holder of a joint account, also a former one | The same for the time in which the person was a holder, up to the last day as holder |
| Former customer | The same. The bank first makes sure who asks, as **Who is at the counter** in [[Branch-Orders]] says, or in a way for **A person who cannot come** |
| Company | Its directors of today can ask for every period. A former director or agent gets nothing |
| Agent | What the power names, while it lasts |
| Holder who lost control of the account | Nothing directly. The verified representative asks, see the next line |
| Representative, heir | What **Other people** in [[Personal-Data]] and [[Account-Holder-Events]] give |
| Anybody else | Nothing. The text of **Where is my money**, point 1 |

1. *How far back.* As long as **How long data stay** in [[Personal-Data]] keeps the payments. For an earlier time the bank says that its ordinary period has ended. It does not say that nothing exists.
2. *Unchanged.* The copy shows what the first statement showed, with its first date and the words “copy issued on” the day. A later correction does not change it. The bank names that correction beside the copy. For a person who was a holder for a part of a month only, the bank makes a statement of that part. If the first statement is lost, or for such a part, the bank makes one from the books and calls it “made again from the books”.
3. *Time.* At once in the mailbox. Otherwise within five business days, a proposed value.
4. *Cost.* Free. At BE and FR the law allows a reasonable price for what goes beyond the duties, if it was agreed (S077 Article 40). At MA the first statement is free by a directive, and nothing was read on a copy (S442). A free copy is a local choice, and the paper copy a month in [[Customer-Information]] does not count against it.
5. *Not certain.* If the account is not explained yet after a restore, *After a restore* in [[Operating-Day]] comes first. The bank says that the paper comes later and from when.
6. *Own data.* A person can also ask for a copy under PDA-03, and gets the quicker of the two.

## Confirmation

A confirmation is a paper that a customer can show to a landlord, an office or a seller.

1. *Who.* A person who could get a statement of that account and day under **Old statements**. The bank hands it to that person and to nobody else. A holder decides who sees it. An agent needs a power that names confirmations.
2. *A balance.* It names the bank, the holders, the account, the currency and one closed business day, and gives the booked balance at the end of that day. An entry that was booked later is not worked in. If one with an earlier value date came later, the paper says that the balance is the one known on the day of issue.
3. *The fixed sentence* stands on every confirmation: “This is the booked balance. It does not say how much could be used. Amounts can be held or restricted, and we do not say here whether that is so.” The holder hears about own restrictions only in the account and the statement. A paper that mentioned a stop only when there is one would betray it.
4. *A payment.* The paper names payer, payee, account number of the payee, amount, reference and day. It says “sent and settled” only if the settlement is proven, and otherwise “not settled yet” or that the order has ended. It never says that the payee has the money, unless the bank has that proof.
5. *What it is not.* No promise for the future, no opinion on the customer and no statement that there are no other accounts. For “all accounts” the bank lists the accounts of that holder at this bank and says that it covers this bank only.
6. *Is it genuine?* Each paper carries a long random number. Whoever holds the paper can enter that number, the day and the amount on the public page of the bank. The page says only “We issued a paper with these details” or “We cannot confirm these details”. It works for 90 days, a proposed value, and the customer can end it earlier. The customer hears this before the paper is made. Repeated wrong entries slow the page down and never lock the paper.
7. *Time and cost.* At once in the mailbox, otherwise within five business days, and free. Both are local choices.
8. *Refusal.* If the bank cannot give a true paper, it says so and when it can. An account after a restore follows point 5 of **Old statements**. REVIEW decides if the fixed sentence is not enough to keep a paper from misleading, for example after the holder has lost control of the account.

## Auditor

| | BE | FR | MA |
|---|---|---|---|
| Who asks the bank | The company. The auditor can require its board to ask (S716). An agreement between the auditors and the banks uses the same way (S718) | The auditor whom the law calls *commissaire aux comptes* can ask third parties directly (S377 L. 821‑61, S719) | The *commissaire aux comptes* of a public company can ask directly (S543 Article 167). For another kind of company only with the order of the company, as a cautious local choice, because that law was not read |
| Can the bank refer to its secrecy? | It answers on the order of its customer, so the question does not arise | Not towards this auditor within the mandate. The right covers information. Papers need a court | Not if the bank holds money of the company and the question has to do directly with the audit (S543 Article 168). Papers need the president of the court |
| Any other accountant or adviser | Only with an order of the company | The same | The same |

1. *The safe way at every bank* is an order of the company. It is given as the mandate asks and names the auditor, the day, the accounts and the address for the answer. If it exists, the bank answers without a further question.
2. *A direct question at FR and MA.* The bank checks that the auditor is on the public register of the profession and that the company has appointed this auditor. It asks the company to confirm both the appointment and the address for the answer. It tells the company that it will answer. If the company objects, counsel decides within the time, because the right does not depend on the company. That a bank is a third party that “carried out operations for the company” is a reading of this lab at both banks.
3. *No order and no such right.* This holds for every question at BE without an order, for any other accountant and for an auditor who fails point 2. The answer is the same for all and does not depend on whether the company is a customer: “We answer an auditor only if the company orders it or a law gives the auditor a direct right. We do not say here whether a company is our customer.”
4. *The way.* The answer goes straight to the auditor at the address in the public register. If the register was not checked or shows none, it goes to the address that the company confirmed over a channel known to the bank. It never goes to one that only the letter names. Only the Belgian register was seen to hold such addresses (S718). The company gets a copy. An auditor wants an answer that the company could not change.
5. *The content.* All accounts of the company at this bank, also those closed since the start of the financial year, each with number, currency and booked balance on the day, and who can sign for them as far as the bank has it. The lab has no loans, securities or guarantees. The answer says that this bank offers none. The fixed sentence of **Confirmation** stands on it. The Belgian agreement dropped the remark “blocked” because banks rarely gave it (S717).
6. *What it never holds.* A report, an alert, a question of an authority or a secret stop. If the auditor asks for a report, the answer is the text of AUQ-03, whether or not there is one: “The law does not let us say whether such a report exists.” On a stop the bank refers to the fixed sentence. A booked balance that is true but hides a large secret stop could mislead the auditor. Counsel decides this case by business day 8. If counsel has not decided, the last decision maker of [[Account-Lifecycle]] does so by day 10.
7. *Time and cost.* Every answer goes out on business day 10 after the order or the letter, never earlier, so that the day tells nothing. This is a proposed value. It is free as a local choice. The Belgian agreement lets a bank charge for it.

## A wrong or forged paper

1. *Wrong.* The bank issues a new paper that names the old one, tells the person or auditor who got the old one and ends its number on the page. If somebody relied on it and lost money, point 7 of **Missing or wrong information** in [[Customer-Information]] applies for a customer, and REVIEW decides for anybody else.
2. *To the wrong person.* DLK-01 applies.
3. *Forged.* A “no” of the public page starts nothing, because a wrong digit, an ended number and an old paper get the same answer. If the paper itself reaches the bank and it did not issue it, the sender gets the same words and the bank records a tip. If a real customer is named on it, the bank tells that customer, unless compliance forbids it because the customer may have made it.

## Evidence

The record of each case names the time and the way of the message, the parts into which it was divided and the rule of each, the text that went out, who read a tip and when, the decision with its reason, and each paper with its number and receiver. Support staff see that a tip was received and never what compliance decided. OPS-05 applies to the control file. A log holds no name, account number or amount.

## Values and choices for the owner

- *Values.* Two hours until compliance has read a tip. Five business days for an old statement or a confirmation on paper. 90 days for the check of a paper. Business day 10 for an answer to an auditor. One year for a tip from which nothing followed.
- *May a tip of a stranger alone stop money?* Suggested: no. Compliance reads it within two hours, and the rules on alerts and suspicions decide. The other answer catches more stolen money and lets anybody lock an account with a lie. Question 114 in [[Owner-Choices]].
- *Does a payee who sends money back see the account number of the payer?* Suggested: yes, in the form that makes the payment. The other answer makes the payee wait for a request of the payer's bank. Question 115 in [[Owner-Choices]].
