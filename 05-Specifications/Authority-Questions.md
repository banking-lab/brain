# Questions from authorities

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says what a bank does when a court, a prosecutor, the tax office or another outside body asks for data about a customer and touches no money. Sources and limits are in [[Authority-Question-Evidence]]. Public cases are in [[Authority-Question-Cases]]. The lab uses invented people and authorities. It answers no real request.

**Words.** The *desk* is the group of people at a bank who handle these requests. A *basis* is the article of law that gives the right to ask. *Secret request* means one that **What the customer learns** marks as secret.

**Which rule comes first.** An attachment, a freeze or a block follows [[Account-Lifecycle]], a suspicion [[Stopped-Payments]], and a complaint that an outside body handles [[Customer-Complaints]]. This note adds only how the question in the same paper is answered. Messages between banks about a payment, such as a recall, a question on money sent to a wrong account or on a listed name, follow [[Wrong-Account-Payments]], [[Payment-Exceptions]] and [[Stopped-Payments]] and not this note. A tip, a payee without an account and an auditor of a company follow [[Outside-Requests]]. Reports that a bank sends without being asked, such as those to account registers, are not covered here.

| Rule | Condition | Proposed decision |
|---|---|---|
| AUQ-01 | Somebody outside the bank asks for data about a customer, and no rule on messages between banks applies | Give nothing at the place of receipt. Pass it to the desk on the same day and follow **Receipt**. |
| AUQ-02 | The desk has a request | Check the origin, the basis and the author as **Who may ask** says. If one is missing, give nothing and say what is missing. |
| AUQ-03 | A request passes AUQ-02 in full or in part | Give what it validly asks for and nothing else. Follow **What is given**. |
| AUQ-04 | A request arrived | Answer in the time that **By when** gives, also if there is nothing to give. |
| AUQ-05 | A request is open or was answered | Keep it from everybody who does not need it. Follow **What the customer learns**. |
| AUQ-06 | The request comes from another country | Follow **From another country**. |
| AUQ-07 | One paper asks for data and also orders something about money, or asks for later payments | Follow **Data and an order together**. |
| AUQ-08 | An answer was wrong, incomplete or went to somebody without a right | Follow **A wrong answer**. |

## Receipt

1. *One desk.* Every bank has one desk with a public address and a telephone that is answered at any hour. A branch, an operator or the software never answers. If an officer comes in person, the staff call the desk, which checks the officer's card and order at once and comes or stays on the line. It also calls the officer's service on its published number before anything is shown. Only a search order that the officer carries out by force does not wait for that. Nobody obstructs the officer, hides or deletes anything. What the article allows is shown or copied there, and the desk lists it as in **The way**. With a search order of a judge or a valid seizure of papers the officer takes what the order names, and counsel is called. If somebody takes more, the desk says so, records it and does not resist.
2. *Record.* The desk records the time of receipt at the bank, the way, the sender, the basis, the person, the data, the period of the data and the last day. The time runs from the receipt at the bank and not from the time at which the desk sees it.
3. *Two people.* One prepares the answer. A second checks origin, basis, person and data before it goes out. Neither may be the subject of the request or close to that person, as **Conflicts and own accounts** in [[Bank-People]] says it.
4. *No effect on money.* A request proves no wrongdoing. It causes no hold, refusal, question to the customer or closing. The desk tells compliance, which alone decides under SUS-03 whether the facts give a suspicion.
5. *Nothing is deleted.* From the receipt until the answer is confirmed the data asked for is not deleted, also if its time to be kept ends meanwhile. For a report of a wrong at MA **How long it stays** in [[Reporting-A-Wrong]] names an exception. Data kept only for this reason appears in no view, no copy for the customer and no answer on deletion. That answer names the ordinary time and never says that the data has been deleted. If that time has already ended, the words are those of the row *Former customer* in [[Personal-Data]], which counsel confirms. They are the same whether or not there is a request. This is a local choice with a legal risk, because the law asks for a reason if a wish is refused. Another authority with a valid request gets the data too. The desk does not say why it still exists, and compliance decides what to say if the authority asks.

## Who may ask

The check has three parts. All must be passed.

- *Origin.* The desk calls back or writes back through an address or number that the authority publishes itself, never one from the request. It does this for every sender, unless the paper came through a channel that both had confirmed before.
- *Basis.* The request names the article. A general reference to “the law” is not enough. The desk reads the article in the edition of that day.
- *Author.* The article allows this body and this grade to ask, and the request is in the form that it wants.

| Who asks | BE | FR | MA |
|---|---|---|---|
| Criminal inquiry | The prosecutor in a written decision with reasons, for an offence of the level that Article 46quater names. An examining judge can take the same step. The police alone cannot | The prosecutor, always. An officer alone in an inquiry into an offence just committed. In a preliminary inquiry an officer or agent who names the prosecutor's authorisation. Under an examining judge the judge or an officer whom the judge commissioned. In an inquiry into an offence just committed an agent acts under the control of an officer. An assistant always does. If the paper does not show it, the desk asks in the callback | The judicial authority in criminal proceedings. For crime money, terrorism and the offences of Article 574-2, the prosecutor or the judge under Article 595-1. For a letter of the police alone no article was found |
| Financial intelligence unit | The unit. The desk asks for no reason | The unit. The desk asks for no reason | The unit. The desk asks for no reason |
| Tax office, to assess tax | Only after an authorisation by an official of the rank that Article 322 names. The usual ground is a sign of fraud, and the taxpayer was normally asked first. Or on the order of the official whom the minister appointed, if an inquiry showed concrete signs of a fraud mechanism (Article 318). For a routine control the law forbids it | An official with this right, also without asking the customer first. The customer cannot oppose it | An official of at least the grade in Article 214, in writing and by registered letter or by hand |
| Tax office, to collect | REVIEW | The same official's right | The collecting accountant under Articles 128 to 130 of the law on collection, or from 1 January 2027 an official under Article 214 |
| Customs | REVIEW | An official of at least the grade *contrôleur*, or a lower one with a written order. For unknown people see **What is given**, point 6 | REVIEW |
| Social security | REVIEW | The bodies in Article L. 114-19 | REVIEW |
| Civil court | The judge, who first invites the bank to hand in the paper or to object | The judge, at the request of a party | REVIEW. Article 181 lifts secrecy only for criminal proceedings |
| Bailiff with a title, no attachment | REVIEW | Only whether accounts exist and where | REVIEW |
| The bank's supervisor. For a visit see STF-08 in [[Bank-People]] | Yes | Yes | Yes |
| A lawyer, a creditor, a relative, an employer, and another bank outside the messages named above | No | No | No |

*REVIEW* means that no text was read that settles it. The desk gives nothing, asks the sender for the basis at once, and counsel reads it. The desk does not claim that no right exists. For a body that stands in no row the same holds.

The desk does not judge whether an inquiry is justified. It checks only whether this body may ask this bank for this data in this form. A person who wants data about their own account, an heir or an agent uses the rules for that role and not this note.

## What is given

1. *What was asked.* The answer covers the person, the data and the period in the request. If it also asks for “anything else useful”, that part names nothing. The desk gives the clear part in time and asks for a precise question on the rest.
2. *What the article allows.* For a French bailiff that is whether accounts exist, joint ones included, and where they are held. No balance and no payment is given. A French prosecutor can also authorise officers in general, for listed offences and at most six months, which can be renewed. At a bank that covers a suspect's accounts with their balance, and the suspect's civil status, identity papers and residence permits. The desk asks for the date and the offence. Other data needs an authorisation for the case.
3. *The right person.* Two details must match, such as full name and date of birth, or an account number. If several customers fit or one detail differs, the desk says that the details do not identify one customer and asks for another one. It names nobody.
4. *Other people.* A joint account of the person belongs to the answer. The other holder's own accounts and data do not. The names of payers and payees are given only if payments were asked for.
5. *Only what exists.* The bank gives what it holds. It does not ask the customer, search elsewhere, or write an opinion about the person.
6. *Nobody by name.* A question about unknown people, such as all who paid into one country, is allowed at FR for the tax office, customs and social security. It must state the relation of the bank to these people, at least one of the criteria in the article and a period of at most 18 months, or 24 for customs. For the tax office an official of at least the grade *inspecteur divisionnaire* decides. For customs at least a *contrôleur* asks and shows a written order of at least an *inspecteur*. For social security only the inspectors in point 2 of Article L. 114-19 ask, and a sworn inspector decides. The grade need not stand in the tax request, so the desk asks for it in the callback. In a criminal inquiry at FR the question is allowed if it is tied to the inquiry, such as all who paid into one named account. The tax office cannot ask this to collect. A question of the unit or the supervisor follows its own article. Any other question about unknown people at BE and MA goes to REVIEW.
7. *A report stays out.* This point does not apply to the unit or to the authority that supervises the bank for crime money. They get what their article allows, and compliance answers them. For everybody else, the file never contains a report of a suspicion, a request of the unit or a trace of either. If something was left out for this reason, compliance knows it and the authority is not told. The desk therefore never confirms that a file holds everything that the bank has. If a prosecutor or an examining judge asks for the report itself or whether there is one, compliance and counsel decide. At MA the report is never in a file for them. If anybody else, a customer included, asks whether the bank reported a suspicion, the answer is always the same, whether or not there is a report: “The law does not let us say whether such a report exists.”
8. *No such customer, or data gone.* The desk says so, with the details that it searched and the day. If data was deleted when its time ended, it names the day from which data exists. The answer speaks of the period asked for. If the person was a customer in that period, the desk gives the data that exists, also if the account has closed since. If only the present is asked for, it says that there is no account today and mentions no earlier one.
9. *The way.* The answer goes encrypted to the address that was checked, and the key by a second way. It holds a list of its files. The authority confirms the receipt, and the record keeps the list and what was refused, with the reason.
10. *Cost.* The customer pays nothing for it.

## By when

| Case | Time |
|---|---|
| BE, prosecutor or examining judge | At once, or at the moment that the decision names |
| FR, criminal inquiry | As soon as possible. The day named in the request, otherwise five business days |
| MA, Article 595-1 | At most 30 days from receipt |
| Unit at BE, FR or MA, and the supervisor at MA | The time that it sets |
| Tax office at BE | The time that it sets. It can extend it for a good reason |
| Tax office at MA | At most 30 days from receipt under Article 214, 15 days under Article 130. The article named in the request decides. If it names both, the shorter time |
| Social security at FR | 30 days from receipt |
| Civil court | The day that the judge sets |
| Every other request that names a time while the law names none, such as French tax or customs | The time in the request |
| No time in the request and none in the law | Ten business days |

- *Counting.* [[Counting-Periods]] applies. Days are calendar days unless the text says otherwise, and the day of receipt does not count. If the last day is closed, the bank answers on the last business day before it.
- *The checks take no extra time.* They start on the day of receipt. A callback that nobody answers is repeated on the next business day. If the request asks for an answer at once or orders something about money, the desk repeats it at any hour, tries every other number and address that the authority publishes, and tells the last decision maker on the same day. An unanswered call never replaces the check.
- *Too short.* Before the time ends the desk gives what is ready, says what is missing and asks for more time. Without an answer to that the first time stands, and the last decision maker of the bank is told.
- *A refusal is an answer.* It is due in the same time. It says which of the three parts is missing or which data the article does not cover. It names no customer and does not say whether the person is one.

Five and ten business days are proposed values.

## What the customer learns

| Request | Secret? | Why |
|---|---|---|
| Criminal inquiry | Yes, at every bank | Law at BE. Law at MA for terrorist financing. At FR and for other offences at MA a local choice |
| Unit | Yes, at every bank | Law at BE and FR. At MA a local choice, because the ban read there concerns the report and what follows from it |
| Tax office, customs, social security | The bank does not speak of it first | Local choice. At BE the tax office itself tells the customer, usually on the same day. At FR a social security body names its source before it collects |
| Civil court and bailiff | The bank does not speak of it first | Local choice. A party learns it in the proceedings |

1. *Never first.* The bank sends no message about a request. That holds after the answer too.
2. *One text for all.* If a customer asks whether an authority asked, the bank always gives the same text, whether or not there is a request: “The law can oblige us to give data to authorities. We do not say in a single case whether we were asked.” It never says that there was none. The same text stands in every copy of a person's data and in the information at the opening.
3. *The customer already knows.* If the customer shows a paper of the tax office, customs, a social security body, a civil court or a bailiff about this request, the bank checks it as in **Who may ask** and can then confirm that request only. It never does so for a criminal inquiry or the unit.
4. *Others.* A joint holder, an agent, an heir or a company gets the same text.
5. *No trace.* The view of the account, a statement, support staff and ordinary logs show nothing of a request. Only the desk, compliance, the internal auditor during a check, an inspector of the supervisor and those whom this note calls in, such as counsel, see it. OPS-05 applies to the record. A request, its dates and its later reports are a secret item in every list and at every handover, as point 6 of **Handover** in [[Operating-Day]] says. The common list shows only that an item of compliance exists, its next date and who can be reached. Only the desk and compliance hand it over to each other.
6. *Complaint.* A customer who complains gets an answer in the times of [[Customer-Complaints]], with the same text.

## From another country

1. *Who is foreign.* BE, FR and MA each answer only the authorities of their own country under **Who may ask**. An order of another country is genuine there and still gives no right here.
2. *From MA or another state outside the Union to BE or FR.* The bank gives nothing directly. It names its own ministry of justice, or the tax office for a tax matter, as the way. A treaty that lets this body ask a bank directly changes this only after counsel has read it.
3. *From BE or FR to MA.* The same. The article on secrecy at MA mentions foreign tax authorities, but it only lifts secrecy. The Moroccan tax office can ask the bank for them.
4. *Between BE and FR.* No text on a direct request from one to the other was read. It goes to REVIEW, and the bank names its own authority as the way.
5. *A request that comes through the own authority* is a request of that authority. For it the times and the table above apply.
6. *A request for another bank.* No bank answers for another or passes the request on, because that would show the inquiry to a stranger. It tells the sender that it cannot answer for another bank.
7. *Secrecy.* What a foreign request asks is kept secret as if it came from the own country.

## Data and an order together

1. *The order first.* If the paper also blocks, attaches or freezes money, that part is recorded under ACC-08 before the question is answered. AUQ-02 is checked at once for both. If only the origin is still unchecked, the money is held while the desk calls back. If the basis or the author fails, the money is not free by itself. The order counts as a restriction of unknown kind under ACC-08, and REVIEW decides on the same day. Until then the customer gets only the words of SUS-09. This holds only for a paper that comes, or seems to come, from a court, a prosecutor, a bailiff or another authority. A demand of a private person or a lawyer holds nothing. If the authority says that the paper is not its own, there was never a restriction. The desk records the denial, ends the hold at once and opens an incident.
2. *BE, a block with a question.* A prosecutor can forbid the bank to pay out until at most five working days after the bank has sent the data. A slow answer therefore keeps the money longer. The five days start when the whole answer has gone out. A part or a later correction does not start them again or earlier. The article does not speak of parts, so this is a reading. If a part or a correction leaves a doubt, the desk asks the prosecutor for the end in writing. It records the time of its answer, and counts as **How a stop ends** in [[Stopped-Payments]] does for BE. After the last day a qualified reviewer records that no new decision came, as **Proof of an ending** in [[Account-Lifecycle]] asks. The money is then free, but other restrictions stay. The end does not prove that the money is clean.
3. *BE, later payments.* A prosecutor can ask to be told of new payments for up to two months, and can renew this. The bank reports each at the time named. It stops by itself after the last day unless a renewal has arrived. No payment is delayed for it.
4. *Later payments at FR or MA.* REVIEW. The French unit can name people and payments to be watched with more care, for at most six months at a time. That is no order to report each payment.
5. *An attachment that follows* a question is a new case. The answer to the question is not used to guess what will come, and the customer gets no warning.

## A wrong answer

1. *To the right authority, but wrong or incomplete.* The desk corrects it in writing on the day on which it finds the mistake. It names the wrong file and asks for its deletion.
2. *About the wrong person, or to somebody without a right.* The desk asks for the return at once and tells the lead of [[Data-Leaks]]. That note says how great the danger is and when each bank tells its data authority. The desk also tells the authority whose question a stranger has seen, on the same day.
3. *Telling the person whose data left.* If the request is not secret, **Telling the person** in [[Data-Leaks]] decides. If it is secret, **If the data are secret** there applies, and counsel decides first. The bank records who decided and why.
4. *A late answer* is still sent. A penalty for it is a cost of the bank and never of the customer.
5. *A check of the cause* follows under OPS-04. The first answer stays in the record.

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each, numbers 88 and 89. They concern the one text for every customer and the time when nobody names one.

## What stays open

- **Every box with REVIEW.** The search did not cover Belgian social security, customs, tax collection and bailiffs without an attachment, Moroccan customs, social security and civil procedure, or a direct request between BE and FR.
- **Secrecy at FR in a criminal inquiry.** Article 11 of the code of criminal procedure binds everybody who takes part in the inquiry. Whether a bank that only answers takes part was not settled by a text read. The rule keeps it secret in any case.
- **Bank secrecy before a French civil judge.** The judge can order a paper from a third person unless there is a legitimate obstacle. The article on bank secrecy names only criminal proceedings. The bank puts the question to the judge before the day set, and the judge decides.
- **A Moroccan collector.** Article 130 gives 15 days and a daily penalty, but its heavier sanction is subject to the laws on secrecy. That the bank must answer in full is a reading.
- **Treaties.** No treaty between Morocco and Belgium or France was read.
- **How long data is kept.** **How long data stay** in [[Personal-Data]] says it.
