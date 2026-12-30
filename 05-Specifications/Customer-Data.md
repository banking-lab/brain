# Customer data

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

A bank checks a person before an account opens. This note says when it looks again at the data of a private person who already has a payment account at BE, FR or MA. It covers an expired document, a new name, a new address, a move to another country, the tax residence and a question that gets no answer. Sources and limits are in [[Customer-Data-Evidence]]. Public cases are in [[Customer-Data-Cases]].

**Which rule comes first.** A doubt about who a person is follows **Doubt about the holder** in [[Account-Opening]]. How a new address or telephone number is made safe is in LGN-07 of [[Lost-Logins]]. Companies follow BUS-09 in [[Business-Account-Opening]], and the data of a trade TRD-10 in [[Sole-Trader-Accounts]]. A person who trades is also a private person, so this note covers their name, document, address and tax residence. Nothing here lifts a freeze, an attachment or another block.

**Words.** A *look* is one complete check of the data in **What a look covers**. The *statement on tax residence* is the signed paper in which a person says in which countries they are resident for tax. An account is *yearly* if **When the bank looks** gives it a look every year.

**Counting.** Business days count as in [[Account-Opening]] and [[Counting-Periods]]. The days in **Tax residence** are calendar days, because the French rule counts so.

| Rule | Condition | Decision |
|---|---|---|
| DAT-01 | A private person holds an account | Look again at the times in **When the bank looks**. |
| DAT-02 | A look begins | Ask and record as **What a look covers** says. The account works as before. |
| DAT-03 | The document on record has expired | Follow **An expired document**. The date alone never blocks the account. |
| DAT-04 | The bank learns that a holder has a new name | Follow **A new name**. |
| DAT-05 | The bank learns that a holder has moved | Follow **A new address or country**. |
| DAT-06 | A private person asks for an account, or a fact makes the statement on tax residence doubtful | Follow **Tax residence**. |
| DAT-07 | The person does not answer a question of DAT-02 to DAT-05 | Follow **No answer**. Silence alone never blocks the account. |

## When the bank looks

The laws ask for current data and set no period today. The values are proposals. For BE and FR they are the longest periods that Regulation (EU) 2024/1624 allows from 10 July 2027 (S523 Art 26).

1. *Every five years.* The period starts with the opening and then with the end of each look. The bank begins six months before it ends.
2. *Every year.* This holds for a person with a prominent public office and for their relatives and associates, for an account at MA that was opened at a distance until the visit to the branch, for a private account used for a trade on which a question stayed open, for a look that ended without an answer, and if compliance has recorded a higher risk. The bank begins three months before the year ends. A trade alone does not make an account yearly.
3. *At once.* The bank looks at the facts concerned when it learns of a new name, address, country, nationality or public office, when a document expires, when a message comes back, or when an alert shows that the data no longer fit. If the change touches the risk, compliance decides whether the whole look is due.
4. *With a tax question.* If the bank has to ask about the tax residence under DAT-06 at BE or FR, it takes the fact into account for the other data in the same calendar year (S520 Art 35, S335 R. 561‑12).

A look that nobody began in time opens a case for the bank. It changes nothing for the customer.

## What a look covers

1. *Facts.* Name, birth data, address, contact data, document, purpose of the account, public office and tax residence. MA adds occupation, origin of the money and residence for exchange control.
2. *How the bank asks.* It shows the person what it has and asks whether this is still right. It asks for a paper only if a fact has changed, if the record has a gap or if this note says so. The message comes by a way that the bank already knew. It has no link and never asks for a code or a password.
3. *Who answers.* Each holder for their own data, also on a joint account. The answer comes through a login with strong authentication or at a branch. An agent can answer for a holder only if the power names it. The data of an agent and of a representative are looked at in the same way.
4. *Public office.* If the person has since got such an office, or is close to somebody who has one, the people whom **Prominent public office** in [[Account-Opening]] names decide within ten business days whether the relationship goes on (S520 Art 35, S335 R. 561‑20‑2). For MA this is a reading, because its text speaks of the start. The account works meanwhile. If they decide against it, ACC-19 applies with full notice. For a basic account at BE, whose list of grounds does not name this, REVIEW decides.
5. *End.* The look ends when every fact is confirmed or corrected, or by a decision under DAT-07. The record keeps each fact with its source and its day. An answer is also a sign of use under DRM-01. The bank's own question is not.

## An expired document

1. *All banks.* The account works as before. An order at a branch still needs what [[Branch-Orders]] says.
2. *BE and MA.* The bank asks for a new document in the month after the last day. At MA the documents that a bank holds must be current (S258 circular 5/W/2017 Art 17), and an expired one is never accepted. At BE no text names this case, so asking is a local choice. Without an answer DAT-07 applies.
3. *FR.* The supervisor does not ask for a new copy only because the document from the opening has expired (S623 paragraph 119). The bank asks once and says that the answer is voluntary. It sends no reminder, and DAT-07 does not apply. If another fact makes the bank doubt the identity, that fact decides.
4. *What counts.* A valid official document with a photograph. If the person has asked for a new one, FR also accepts the proof of that request together with the old document if the photograph is like the person (S623 paragraph 36). BE does the same as a local choice. MA waits for the document.
5. *An agent.* An expired document of an agent follows the same points. It alone is no reason to end the power under **End by the bank** in [[Account-Mandates]].

## A new name

1. *Start.* The old name stays on the account until the new one is proved. The account works. The bank asks for the proof within five business days after it learns of the change. A name that sounds different in a payment message is no new name.
2. *Safe way.* If new contact data come with the new name, LGN-07 comes first. A stranger could use both together.
3. *Proof.* BE and FR check the identity anew, as at the opening (S520 Art 35, S335 R. 561‑11). FR does so also for a changed first name, a changed sex or a name used in daily life (S623 paragraph 118). A valid document in the new name is enough. While the new document is not there, BE and FR accept a valid document in the old name with an official paper that shows the change. MA needs a valid document, and a paper on the change if that document still has the old name. For BE and MA this list is a local choice.
4. *Before the change.* The new name is compared with the freeze lists on the day on which the bank learns it. An alert follows [[Stopped-Payments]].
5. *After the proof.* In one recorded step the new name takes the place of the old one on the account, in statements and in the answer to the check of a payee's name. The number, the balance, the limits, the powers and open orders do not change. A payment that names the old name and the right number is credited. The old name stays in the record with its dates and is shown to nobody who does not need it. FR reports the changed record as it does for a changed holder under MND-08. For BE no such duty was found.
6. *No proof.* DAT-07 applies. If the person shows that they have asked for the paper, the bank waits as long as the office needs, checks once a month and stops waiting after six months.

## A new address or country

1. *Inside the country.* LGN-07 makes the change safe. BE and FR ask for no paper if nothing speaks against the address. MA must establish the exact address and asks for a paper.
2. *A move abroad does not end an account.* A telephone number or a login from abroad is no move. If the bank only suspects one, it asks.
3. *Basic account at BE or FR.* The right follows the table **Who has a right to an account** in [[Account-Opening]]. A move from BE to FR or back changes nothing at BE, and little at FR. If the person really has lost the right, the bank first offers to go on with the same account and number as an ordinary account. Only if they refuse can the ground *No longer resident* in [[Ending-Accounts]] be used.
4. *Tax.* A new country makes the statement on tax residence doubtful. DAT-06 applies.
5. *MA, the holder leaves.* For exchange control a person is resident where the tax law says so (S066 chapter I). A payment between a resident and a person who is not resident is then an exchange operation, and MAD-11 asks for its basis before it runs. An account in dirhams for a foreigner who is not resident needs the consent of the Office des Changes (S066 chapter I). The text does not list this for a Moroccan who lives abroad. REVIEW decides by the end of the fifth business day after the move is known what the account may still do, and names the article or the consent. If the holder tells the bank before the move, REVIEW decides before that day. Until the decision money from inside MA still arrives, a sent payment goes on and no new order is accepted. A payment from abroad follows [[Moroccan-Exchange-Controls]]. That orders stop is a cautious local choice. Money from a resident of MA to this holder raises the same question. It is credited meanwhile, and the decision says whether it may be used in the country and abroad.
6. *MA, the holder comes to live there.* REVIEW records the new status in the same way. Nothing stops meanwhile that was allowed before.
7. *Help with a move.* What BE and FR owe a consumer who opens an account in the other country is not covered here, see [[Product-Coverage]].

## Tax residence

At all three banks the law asks for this fact, so it belongs to the first version. The lab uses invented tax numbers and sends nothing to an authority.

1. *At the opening.* The person signs a statement with name, address, date of birth, every country in which they are resident for tax, and the tax number there or the reason why there is none. The bank compares it with what it knows. If the two do not fit, it asks for an explanation. It gives no advice on where the person is resident.
2. *Without a statement.* No account opens. At FR the law forbids it even if the person has a right to an account or the Banque de France has named the bank (S335 L. 564‑1). At BE and MA the law orders the statement at the opening and does not name the result of its absence (S624, S626 Art 214), so this is a reading. BE does not find this ground in the list of reasons to refuse a basic account, so REVIEW decides there before the time limit. It does the same if Bank Al-Maghrib has named MA. The bank refuses under point 2 of **Opening or refusing** in [[Account-Opening]].
3. *When it becomes doubtful.* A new address in another country, a statement of the person or another fact shows that the old one may be wrong. The bank asks for a new one, or for an explanation with a paper that supports the old one. It sends this question within 30 days after it learned of the fact.
4. *Time to answer.* 60 days from the day on which the question was received. If the answer is missing or incomplete, a second question goes out within the next 30 days. The person has 30 days from its receipt. For FR this is the law (S401, S622). BE and MA use the same times as a local choice, because the texts read set none.
5. *Meanwhile.* The account works. From the change on the record names the old and the new country together, until a valid statement or explanation arrives. French guidance says so (S622 paragraph 96). At BE and MA it is a local choice.
6. *After the last day.* The record says that no statement came. At FR the bank must tell the tax authority by 31 March of the next year. The lab only marks the account as one to report. No block and no closing follow from this alone. A later statement is accepted at any time.
7. *Not delivered.* The person's days have not begun. The bank tries another way under INF-09. If none works, REVIEW decides within ten business days what the record says. FR counts from the receipt, and the text does not name this case.
8. *Limits.* The yearly report on balances and income, and the American rules on accounts of its citizens, are outside the simulation. If the holder dies, open questions end.

## No answer

1. *First question.* The person has ten business days after it was delivered. If they show that a paper will come later, two operators can give ten more once.
2. *Reminders.* Once a month, at most three times. The last one says plainly what can follow. Somebody who cannot come or cannot read gets the help in **A person who cannot come** of [[Branch-Orders]], and the time waits as it says there.
3. *Decision.* If the month after the last reminder ends without an answer, compliance decides within ten business days and records why. Use the first line that fits.
   - A fact that the law requires is known to be wrong or missing, and it leaves open who the person is. **Doubt about the holder** begins with its first step.
   - Purpose, origin of the money, public office or, at MA, the address can no longer be established, and the risk cannot be controlled without it. The law then asks the bank to end the relationship (S520 Art 35, S335 L. 561‑8, S253 Art 5). ACC-19 applies. At BE the bank uses other limits instead if a rule of the supervisor allows them. For a basic account the grounds in [[Ending-Accounts]] apply, and REVIEW decides if none fits.
   - In every other case the look ends without an answer. The account works and becomes yearly.
4. *Suspicion.* Silence alone is none. In the first two lines compliance also decides the same day whether to report one. MA reports at once if it ends the relationship for this reason (S258 circular 5/W/2017 Art 26).
5. *Not delivered.* INF-09 says how the bank tries again. The person's time does not run. If no way is left, compliance decides as in point 3 within ten business days after the last failure.
6. *One of several.* Silence of one joint holder changes nothing for the others in the third line of point 3. In the first two, point 5 of **Doubt about the holder** applies. Silence of an agent touches only the power of that agent.

## Choices for the owner

| Choice | Suggestion | Alternative |
|---|---|---|
| How often the bank looks at the data of a private person | Every five years, every year in the cases above | Every year for everybody. Many people then get questions without a reason |
| A person does not answer | The account works, unless compliance decides that a needed fact is missing | Block after the last reminder. People who overlook a letter then cannot pay |
| FR asks for a new document after the old one has expired | Once, and the answer is voluntary | Not at all. More customers then come to a branch with an expired document |
| MA, orders of a person who has moved abroad | Wait for the decision, at most five business days | Go on inside the country until the decision. A payment without a legal basis can then run |

## When to look again

Regulation (EU) 2024/1624 applies to BE and FR from 10 July 2027. Its Article 26 sets five years and one year as limits, without an exception for silence. A look that ends without an answer may then not count as an update. Look again too if Morocco publishes the rules that S626 Article 214 announces, if the first exchange of its account data gets a date, or if the lab opens accounts for children.
