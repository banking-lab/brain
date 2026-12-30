# Questions from authorities

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says what a bank does when a court, a prosecutor, the tax office or another outside body asks for data about a customer and touches no money. Sources and limits are in [[Authority-Question-Evidence]]. Public cases are in [[Authority-Question-Cases]]. The lab uses invented people and authorities. It answers no real request.

**Words.** The *desk* is the group of people at a bank who handle these requests. A *basis* is the article of law that gives the right to ask. *Secret request* means one that **What the customer learns** marks as secret.

**Which rule comes first.** An attachment, a freeze or a block follows [[Account-Lifecycle]], a suspicion [[Stopped-Payments]], and a complaint that an outside body handles [[Customer-Complaints]]. This note adds only how the question in the same paper is answered. Reports that a bank sends without being asked, such as those to account registers, are not covered here.

| Rule | Condition | Proposed decision |
|---|---|---|
| AUQ-01 | Somebody outside the bank asks for data about a customer | Give nothing at the place of receipt. Pass it to the desk on the same day and follow **Receipt**. |
| AUQ-02 | The desk has a request | Check the origin, the basis and the author as **Who may ask** says. If one is missing, give nothing and say what is missing. |
| AUQ-03 | A request passes AUQ-02 in full or in part | Give what it validly asks for and nothing else. Follow **What is given**. |
| AUQ-04 | A request arrived | Answer in the time that **By when** gives, also if there is nothing to give. |
| AUQ-05 | A request is open or was answered | Keep it from everybody who does not need it. Follow **What the customer learns**. |
| AUQ-06 | The request comes from another country | Follow **From another country**. |
| AUQ-07 | One paper asks for data and also orders something about money, or asks for later payments | Follow **Data and an order together**. |
| AUQ-08 | An answer was wrong, incomplete or went to somebody without a right | Follow **A wrong answer**. |

## Receipt

1. *One desk.* Every bank has one desk with a public address and a telephone that is answered at any hour. A branch, an operator or the software never answers. If an officer comes in person, the staff call the desk, which checks the officer's card.
2. *Record.* The desk records the time of receipt at the bank, the way, the sender, the basis, the person, the data, the period of the data and the last day. The time runs from the receipt at the bank and not from the time at which the desk sees it.
3. *Two people.* One prepares the answer. A second checks origin, basis, person and data before it goes out. Neither may be the subject of the request or close to that person.
4. *No effect on money.* A request proves no wrongdoing. It causes no hold, refusal, question to the customer or closing. The desk tells compliance, which alone decides under SUS-03 whether the facts give a suspicion.
5. *Nothing is deleted.* From the receipt until the answer is confirmed the data asked for is not deleted, also if its time to be kept ends meanwhile.

## Who may ask

The check has three parts. All must be passed.

- *Origin.* The desk calls back or writes back through an address or number that the authority publishes itself, never one from the request. It does this for every sender, unless the paper came through a channel that both had confirmed before.
- *Basis.* The request names the article. A general reference to “the law” is not enough. The desk reads the article in the edition of that day.
- *Author.* The article allows this body and this grade to ask, and the request is in the form that it wants.

| Who asks | BE | FR | MA |
|---|---|---|---|
| Criminal inquiry | The prosecutor in a written decision with reasons, for an offence of the level that Article 46quater names. An examining judge can take the same step. The police alone cannot | An officer alone in an inquiry into an offence just committed. In a preliminary inquiry the officer names the prosecutor's authorisation. Under an examining judge the judge or an officer whom the judge commissioned | The judicial authority in criminal proceedings. For crime money, terrorism and the offences of Article 574-2, the prosecutor or the judge under Article 595-1. For a letter of the police alone no article was found |
| Financial intelligence unit | The unit, without a reason | The unit, without a reason | The unit, without a reason |
| Tax office, to assess tax | Only after an authorisation by an official of the rank that Article 322 names. The usual ground is a sign of fraud, and the taxpayer was normally asked first. For a routine control the law forbids it | An official with this right, also without asking the customer first. The customer cannot oppose it | An official of at least the grade in Article 214, in writing and by registered letter or by hand |
| Tax office, to collect | REVIEW | The same official's right | The collecting accountant under Articles 128 to 130 of the law on collection, or from 1 January 2027 an official under Article 214 |
| Customs | REVIEW | An official of at least the grade *contrôleur*, or a lower one with a written order | REVIEW |
| Social security | REVIEW | The bodies in Article L. 114-19 | REVIEW |
| Civil court | The judge, who first invites the bank to hand in the paper or to object | The judge, at the request of a party | REVIEW. Article 181 lifts secrecy only for criminal proceedings |
| Bailiff with a title, no attachment | Not at the bank | Only whether accounts exist and where | REVIEW |
| The bank's supervisor | REVIEW | Yes | Yes |
| A lawyer, a creditor, a relative, an employer, another bank | No | No | No |

*REVIEW* means that no text was read that settles it. The desk gives nothing, asks the sender for the basis at once, and counsel reads it. The desk does not claim that no right exists. For a body that stands in no row the same holds.

The desk does not judge whether an inquiry is justified. It checks only whether this body may ask this bank for this data in this form. A person who wants data about their own account, an heir or an agent uses the rules for that role and not this note.

## What is given

1. *What was asked.* The answer covers the person, the data and the period in the request. If it also asks for “anything else useful”, that part names nothing. The desk gives the clear part in time and asks for a precise question on the rest.
2. *What the article allows.* For a French bailiff that is whether accounts exist, joint ones included, and where they are held. No balance and no payment is given. Under a general authorisation of a French prosecutor it is the accounts of a suspect and their balance.
3. *The right person.* Two details must match, such as full name and date of birth, or an account number. If several customers fit or one detail differs, the desk says that the details do not identify one customer and asks for another one. It names nobody.
4. *Other people.* A joint account of the person belongs to the answer. The other holder's own accounts and data do not. The names of payers and payees are given only if payments were asked for.
5. *Only what exists.* The bank gives what it holds. It does not ask the customer, search elsewhere, or write an opinion about the person.
6. *Nobody by name.* A question about unknown people, such as all who paid into one country, is allowed at FR for the tax office and customs. It must state the relation, one of the criteria in the article and a period of at most 18 months, or 24 for customs. At BE and MA it goes to REVIEW.
7. *A report stays out.* The file never contains a report of a suspicion, a request of the unit or a trace of either. If something was left out for this reason, compliance knows it and the authority is not told. If a prosecutor or an examining judge asks for the report itself, compliance and counsel decide. At MA the report is never in a file for them.
8. *No such customer, or data gone.* The desk says so, with the details that it searched and the day. If data was deleted when its time ended, it names the day from which data exists. It does not mention an earlier relation unless former customers were asked for.
9. *The way.* The answer goes encrypted to the address that was checked, and the key by a second way. It holds a list of its files. The authority confirms the receipt, and the record keeps the list and what was refused, with the reason.
10. *Cost.* The customer pays nothing for it.

## By when

| Case | Time |
|---|---|
| BE, prosecutor or examining judge | At once, or at the moment that the decision names |
| FR, criminal inquiry | As soon as possible. The day named in the request, otherwise five business days |
| MA, Article 595-1 | At most 30 days from receipt |
| Unit at BE, FR or MA | The time that the unit sets |
| Tax office at BE | The time that it sets. It can extend it for a good reason |
| Tax office at MA | At most 30 days from receipt under Article 214, 15 days under Article 130. The article named in the request decides. If it names both, the shorter time |
| Social security at FR | 30 days from receipt |
| Civil court | The day that the judge sets |
| No time in the request and none in the law | Ten business days |

- *Counting.* [[Counting-Periods]] applies. Days are calendar days unless the text says otherwise, and the day of receipt does not count. If the last day is closed, the bank answers on the last business day before it.
- *The checks take no extra time.* They start on the day of receipt. A callback that nobody answers is repeated on the next business day. It never replaces the check.
- *Too short.* Before the time ends the desk gives what is ready, says what is missing and asks for more time. Without an answer to that the first time stands, and the last decision maker of the bank is told.
- *A refusal is an answer.* It is due in the same time. It says which of the three parts is missing or which data the article does not cover. It names no customer and does not say whether the person is one.

Five and ten business days are proposed values.

## What the customer learns

| Request | Secret? | Why |
|---|---|---|
| Criminal inquiry | Yes, at every bank | Law at BE. Law at MA for terrorist financing. At FR and for other offences at MA a local choice |
| Unit | Yes, at every bank | Law at BE and FR. At MA a local choice, because the ban read there concerns the report |
| Tax office, customs, social security | The bank does not speak of it first | Local choice. At BE the tax office itself tells the customer, usually on the same day. At FR a social security body names its source before it collects |
| Civil court and bailiff | The bank does not speak of it first | Local choice. A party learns it in the proceedings |

1. *Never first.* The bank sends no message about a request. That holds after the answer too.
2. *One text for all.* If a customer asks whether an authority asked, the bank always gives the same text, whether or not there is a request: “The law can oblige us to give data to authorities. We do not say in a single case whether we were asked.” It never says that there was none. The same text stands in every copy of a person's data and in the information at the opening.
3. *The customer already knows.* If the customer shows a paper of the tax office, customs, a social security body, a civil court or a bailiff about this request, the bank checks it as in **Who may ask** and can then confirm that request only. It never does so for a criminal inquiry or the unit.
4. *Others.* A joint holder, an agent, an heir or a company gets the same text.
5. *No trace.* The view of the account, a statement, support staff and ordinary logs show nothing of a request. Only the desk, compliance and the auditor see it. OPS-05 applies to the record.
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

1. *The order first.* If the paper also blocks, attaches or freezes money, that part is recorded under ACC-08 before the question is answered. AUQ-02 is checked at once for both. If only the origin is still unchecked, the money is held while the desk calls back.
2. *BE, a block with a question.* A prosecutor can forbid the bank to pay out until at most five working days after the bank has sent the data. A slow answer therefore keeps the money longer. The desk records the time of its answer, and counts as **How a stop ends** in [[Stopped-Payments]] does for BE. When the block ends, other restrictions stay. The end does not prove that the money is clean.
3. *BE, later payments.* A prosecutor can ask to be told of new payments for up to two months, and can renew this. The bank reports each at the time named. It stops by itself after the last day unless a renewal has arrived. No payment is delayed for it.
4. *Later payments at FR or MA.* REVIEW, except for a request of the French unit that names its article.
5. *An attachment that follows* a question is a new case. The answer to the question is not used to guess what will come, and the customer gets no warning.

## A wrong answer

1. *To the right authority, but wrong or incomplete.* The desk corrects it in writing on the day on which it finds the mistake. It names the wrong file and asks for its deletion.
2. *About the wrong person, or to somebody without a right.* The desk asks for the return at once and tells the person who is responsible for data protection. At BE and FR the bank decides within 72 hours whether the data authority must be told. At MA no such duty was read, and the same is done inside the bank as a local choice.
3. *Telling the person whose data left.* If the request is not secret and the law or the risk asks for it, the bank tells them. If it is secret, counsel decides first. The bank records who decided and why.
4. *A late answer* is still sent. A penalty for it is a cost of the bank and never of the customer.
5. *A check of the cause* follows under OPS-04. The first answer stays in the record.

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each, numbers 88 and 89. They concern the one text for every customer and the time when nobody names one.

## What stays open

- **Every box with REVIEW.** The search did not cover Belgian social security, customs and tax collection, Moroccan customs, social security and civil procedure, or a direct request between BE and FR.
- **Secrecy at FR in a criminal inquiry.** Article 11 of the code of criminal procedure binds everybody who takes part in the inquiry. Whether a bank that only answers takes part was not settled by a text read. The rule keeps it secret in any case.
- **Bank secrecy before a French civil judge.** The judge can order a paper from a third person unless there is a legitimate obstacle. The article on bank secrecy names only criminal proceedings. The bank puts the question to the judge before the day set, and the judge decides.
- **A Moroccan collector.** Article 130 gives 15 days and a daily penalty, but its heavier sanction is subject to the laws on secrecy. That the bank must answer in full is a reading.
- **Treaties.** No treaty between Morocco and Belgium or France was read.
- **How long data is kept.** The task `personal-data` in the [work queue](../09-Research-Governance/Work-Queue.json) covers it.
