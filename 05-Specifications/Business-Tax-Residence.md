# Business tax residence

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

The laws of all three countries ask a bank to find out where a business that opens an account is resident for tax. For some businesses they also ask it about the people who own or control them. This note says what a company or an association states at BE, FR and MA, what the bank asks after a change, and what a sole trader adds. Nothing here is approved. Sources and limits are in [[Business-Tax-Evidence]]. Public cases are in [[Business-Tax-Cases]].

**Which businesses.** The companies of [[Business-Account-Opening]], the associations of [[Association-Accounts]] and the traders of [[Sole-Trader-Accounts]]. “Company” below also means such an association, unless a sentence says otherwise.

**Which rule comes first.** Who the owners are stays in BUS-03 and ASC-04. This note only asks where they are resident for tax. A doubt about who owns or controls the company follows **Later changes** in [[Business-Account-Opening]] with its own times. Private persons follow **Tax residence** in [[Customer-Data]]. Nothing here lifts a freeze, an attachment or another block.

**Words.** The *statement* is a signed paper about tax residence. An *owner* is a person whom the bank has recorded as owner under BUS-03 or ASC-04, also if this person counts only because they lead the company. A company is *active* or *passive* as **Active or passive** says. The days in this note are calendar days, as in [[Customer-Data]]. If the last day for an answer is a closed day, PER-02 in [[Counting-Periods]] gives until the end of the next business day. Business days are named.

| Rule | Condition | Proposed decision |
|---|---|---|
| TAX-01 | A company asks for an account | Ask for the statement in **What the company states**. No account opens without it. |
| TAX-02 | The bank must know whether the company is active or passive | Follow **Active or passive**. A missing answer means passive and is no reason to refuse. |
| TAX-03 | The company is passive, or the bank must treat it as passive | Get a statement about each owner. Follow **The owners of a passive company**. At the opening no account opens without them. |
| TAX-04 | The statement of TAX-01 or TAX-03 is missing, incomplete or not plausible when the request must be decided | Follow **No statement at the opening**. |
| TAX-05 | A fact makes a stated residence of the company or of an owner doubtful, or a new owner of a passive company appears | Follow **A residence becomes doubtful**. The account works meanwhile. |
| TAX-06 | A fact makes it doubtful that the company is active, or the ground that it named has run out | Follow **The company may no longer be active**. |
| TAX-07 | A sole trader asks for a business account, or has one | Follow **A sole trader**. There is one statement for the person and none for the trade. |

## What the company states

1. *Content.* Its name, the address from which it is in fact managed, every country in which it is resident for tax, the tax number in each of them or the reason why there is none, and whether it is active or passive with the ground. The bank hands over the grounds of the next part in plain words. It gives no advice on which one fits.
2. *Who signs.* The representatives who may bind the company, alone or together as the law and the statutes say, or a person whom they named for this in writing. A signer on the account who is neither cannot sign it.
3. *Is it plausible?* The bank compares it with the papers of the opening. If the two do not fit, it asks for an explanation or a new statement before it decides. A seat in one country and a management in another need an explanation. A branch, a customer or a supplier abroad alone does not.
4. *Resident nowhere.* A company can say that it is resident for tax in no country, for example because only its partners pay tax. This is a complete statement if it also gives the address of its main office. The bank then records the country of that office.
5. *Who is not asked.* A signer or a representative who is no owner states nothing about their own residence. The same holds for a board member at MA whom the bank identifies only by its local choice.
6. *An owner statement that nobody needs.* An active company may hand one in unasked. The bank does not use it to judge the tax residence and tells the company that it was not needed. If it shows another owner or contradicts the papers, BUS-03 or BUS-09 applies. No rule needs the paper for tax. So the owner can have it erased under PDA-06 in [[Personal-Data]], unless one of those two needs it.

## Active or passive

The laws split companies so that nobody can hide money of their own behind a company that does no business. An owner matters for tax only if the company is passive.

A company is active if one of these grounds fits (S625 Annex I section VIII D, S712).

| Ground | What must be true |
|---|---|
| Business | In the last year less than half of its income came from dividends, interest, rent, royalties or similar sources, and less than half of what it owns serves to earn such income. Rent that it earns with staff of its own in an active trade does not count as such income |
| Start | It has not begun to do business and has never done any. It invests in order to begin. This ground ends 24 months after its founding |
| Winding up | It sells what it has or reorganises in order to go on, and it was no financial institution in the past five years |
| Group | It almost only holds shares in subsidiaries that do ordinary business, or finances such companies of its own group. A fund that buys companies in order to invest does not fit |
| No profit | It serves only for example a charitable, cultural, sporting or educational aim, it is free of income tax, no member has a right to its income or property, by law or by its statutes nothing may go to private people except for its charitable work, as fair pay or as a fair price for what it buys, and at its end everything goes to a public body or another body without profit |
| Listed or public | Its shares or those of a company of its group are traded on an exchange, or it belongs wholly to a public body |

1. *Whoever fits no ground is passive.* This is no accusation. A company that only owns and lets one house is an example.
2. *An association.* It is not active just because it is an association. The ground “no profit” needs all five points. An association that pays income tax or whose members can get something back at the end may still fit the ground “business”.
3. *No full year yet.* If the company already does business, it uses the time since its founding. The texts read do not say this for a company that has only just begun. The bank accepts what the company expects if it fits the purpose of the account. This is a local choice. It asks again at the first yearly look under BUS-09.
4. *No answer.* If the company names no ground, the bank treats it as passive. It does this too if the company calls itself active and the ground does not fit what the bank knows. The bank may treat it as active only if papers in its hands or a public register clearly show a ground. It records which. French guidance says all this (S711). At BE and MA the texts read name no result, and the bank does the same as a local choice.

## The owners of a passive company

1. *Content.* For each owner the name, address, date and place of birth, every country in which this person is resident for tax, the tax number there or the reason why there is none, and why this person counts as an owner.
2. *Who can give it.* The company or the owner. If the company gives it, the owner need not sign. An owner who refuses to answer therefore stops nothing if the company knows the facts and states them. The bank compares them with what it knows about the owner.
3. *How many.* All of them. At BE every board member of an association is an owner. An association without profit that is active avoids this question.
4. *A group of persons.* At BE the people for whom an association works can count as owners as a group. A group has no residence. The bank records the group and asks about the named persons.
5. *An owner whom the bank already knows.* The owner may be a private customer of the same bank. The bank does not tell the company what it knows from that account. It may use the statement in that file only if the owner agrees. If that file contradicts the company, the bank asks the owner directly and tells the company only that a statement about an owner is not yet complete.
6. *Which banks.* BE and FR ask this only for a passive company. The Moroccan law says that a customer hands in statements about the owners “where applicable” and leaves the rest to a regulation that was not found (S626 Art 214 V). The suggestion is the same line as at BE and FR. The published form of a Moroccan bank draws it there too (S713). Question 103 in [[Owner-Choices]] asks.

## No statement at the opening

1. *Ordinary request.* The company is not checked under BUS-02, so point 2 of **Opening or refusing a company** applies at the time limit of BUS-06. Before that the bank says what is missing.
   - FR. The law forbids the relationship if the bank cannot identify the residences and, where there are any, the tax numbers of the company and of the owners of a passive one. This comes before the right to an account (S335 L. 564‑1).
   - BE and MA. The laws order the statement at the opening and do not name the result of its absence (S624 Annex III part IV, S626 Art 214 V). That nothing opens is a reading.
2. *What does not count as missing.* The answer on active or passive. A reason why there is no tax number, if it is plausible. A statement about an owner that the company gave and the owner did not sign.
3. *BE, days that run.* The ten business days run from the request, also without the statement. On business day 8 at the latest the bank says that the statement is missing and offers to take the request back and hand it in again, so that no refusal is counted.
4. *BE, late paper.* The directive speaks since 2026 of exceptional cases in which a bank cannot get the statement in time and then uses the steps for old accounts (S715 Annex I section VII Aa). A Belgian bill that is reported to be law since 2026 repeats it (S714 Art 43). Neither says which cases these are. The suggestion is not to open on this basis. Question 104 in [[Owner-Choices]] asks.
5. *A bank that was named.*
   - BE. The grounds on which a bank named by the chamber can refuse do not include a missing statement (S590 VII.59/6), while S624 orders it. REVIEW decides before the last day, and until then nothing opens.
   - FR. The bank puts the statement on its list of documents by business day 3. If it does not come, nothing opens, and the bank tells the Banque de France that the statement is missing.
   - MA. Nothing opens, and the bank says why to the company and to Bank Al-Maghrib.
6. *The letter.* It names the missing statement. It does not say more about one owner than the company itself told the bank. A missing statement alone is no missing identification data, so MA does not have to report at once for it. At all three banks compliance looks at a false statement.
7. *Changes before the opening.* The statements must fit the owners and the ground on the day of the opening. If an owner changes before, the bank asks for the new one first.

## A residence becomes doubtful

1. *Which facts.* The company moves its management to another country, an owner moves, the company or an owner says so, or another fact shows that the statement may be wrong. A new owner of a passive company is such a fact too, because the bank has no statement about this person. For an active company the residence of an owner is not asked.
2. *The question.* The bank sends it within 30 days after it learned of the fact. It asks for a new statement, or for an explanation with a paper that supports the old one. It goes to the company, also if it is about an owner. The French rule sends it there (S401 R. 102 AG‑1).
3. *Time to answer.* 60 days from the day on which the company received it. If the answer is missing or incomplete, a second question goes out within the next 30 days. The company then has 30 days from its receipt. For FR this is the law, for the company and for the owners of a passive one (S401). BE and MA use the same times as a local choice, because the texts read set none for this.
4. *Meanwhile.* The account works. From the change on the record names the old and the new country together, for the company or the owner concerned. For a new owner without a statement it names the country of the address on record. This is a local choice. French guidance counts the old and the new country together only if no plausible statement is there when the yearly report is due (S711 paragraph 220).
5. *After the last day.* The record says that no statement came and marks the account as one to report. At FR the bank must tell the tax authority before 31 March of the next year. The lab sends nothing. No block and no end of the account follow from this alone. A later statement is accepted at any time.
6. *Two clocks.* If the owners change, the bank asks in one letter who they are now and where they are resident. The ten business days of BUS-09 count for the first question and the times of this part for the second. A missing answer to the second never becomes a **Doubt about the holder**.
7. *An owner dies.* The bank asks nothing about the dead person any more. The question about the residence of the new owners begins when their names are proved, as point 7 of **Later changes** in [[Business-Account-Opening]] says for the owners themselves. The texts read do not mention this.
8. *A dispute.* While two boards or representatives dispute who may bind the company, a statement of one side alone does not replace the old one. The bank records the countries that either side names together with the old ones.
9. *Not delivered.* The days have not begun. The bank tries another way under INF-09, for example through every recorded representative. If none works, REVIEW decides within ten business days what the record says.

## The company may no longer be active

1. *Which facts.* The company sells its business and lives on rent or interest, an association loses its freedom from tax, or a winding up is taken back. The end of the 24 months of the ground “start” is such a fact by itself. So is the first yearly look for a company that stated what it expected.
2. *The question.* The bank asks within 30 days which ground fits now. In the same letter it asks for the statements about the owners, in case none does.
3. *The answer.* If a ground fits, nothing else changes and the owners need not be named, and the bank asks for no more. A statement about an owner that came anyway is treated as point 6 of **What the company states** says.
4. *No answer on the ground.* After 60 days the bank treats the company as passive from the day of the fact. French guidance says that a company counts as passive if no plausible statement comes, and that the procedure with a second question does not cover the ground (S711 paragraph 240). The 60 days and the effect from the day of the fact are local choices. A paper in the hands of the bank or a public register that clearly shows a ground is enough to leave it active.
5. *The owners then.* Their statements were asked in the same letter, so the times of **A residence becomes doubtful** run for them from its receipt. A company that answers neither question gets the second question about the owners only. The texts read do not say when these times begin. This is a local choice.
6. *Active later.* A passive company can prove a ground at any time. It is active from the day on which the bank has the proof, and open questions about its owners end.
7. *Limits.* The account works all the time. A company that became passive is a customer like before. Without a fact the bank does not ask every year whether the ground still fits.

## A sole trader

1. *One person.* A trader is a natural person, also at FR where the law divides what the trader owns. The person is resident for tax, not the trade. No ground, no owner and no second statement are needed.
2. *The person already has an account here.* The statement on record also counts for the business account, if nothing makes it doubtful. The bank compares it with the papers of the trade. That one statement is enough is a reading, because the texts read speak of new accounts of new customers and do not settle it.
3. *The statement is doubtful or a question is open.* The business account waits for the new statement, but not longer than the time limit of **Deciding on a trader** in [[Sole-Trader-Accounts]]. Then TRD-03 refuses only the business account. BE warns on business day 8 at the latest and offers to take the request back, as in **No statement at the opening**. For a bank that was named, point 5 of that part applies in the same way. The private account works on, and its question keeps its own days as DAT-06 says.
4. *New customer.* DAT-06 applies as to anybody. Without a statement neither account opens.
5. *A later change.* One fact leads to one question for all accounts of the person, with the times of DAT-06. A place of work in another country alone makes nothing doubtful.
6. *Exchange control at MA.* Whether the trade is resident for the exchange rules is a question of its own. **Proof of the trade** in [[Sole-Trader-Accounts]] asks it.

## Choices for the owner

[[Owner-Choices]] holds them with a suggestion each. Question 103 asks for whom MA wants statements about owners, and question 104 whether BE may open before the statement is there.

## When to look again

Look again when Morocco publishes the regulation that S626 announces, when French guidance takes over the changes of Directive (EU) 2023/2226, and when a Belgian text says what an exceptional case is. The yearly report on balances and income and the American rules on accounts of its citizens and companies stay outside.
