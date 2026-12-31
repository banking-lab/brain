# Business account opening

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

The owner decided on 30 December 2026 that businesses may hold accounts, see [[Decision-Log]]. This note says how an ordinary company opens a payment account at BE, FR or MA, how the bank finds out who owns it and who may sign for it, and what happens when the company changes, ends or stops using the account. Nothing here is approved. Sources and limits are in [[Business-Account-Evidence]]. Public cases are in [[Business-Account-Cases]].

**Which companies.** At BE a company with limited liability (SRL) or a public company (SA). At FR a SARL, a SAS or an SA. At MA a SARL or an SA. The company is entered in the company register of its bank's country, has its seat there and wants one account in EUR, or in MAD at MA. A sole trader follows [[Sole-Trader-Accounts]] and an ordinary association [[Association-Accounts]]. A foundation, a trust, a listed company, a company with a foreign seat, a company in a Moroccan offshore zone and a company whose own business falls under the law against money laundering are not covered. A request from one of them is recorded, and a test that depends on it is inconclusive.

**Which rule comes first.** For such a company this note takes the place of OPN-01 to OPN-07 and OPN-10 in [[Account-Opening]]. OPN-08, OPN-09 and OPN-12 apply with the changes in BUS-08, and OPN-11 with those in BUS-09. Every other rule treats the company as the one holder of its account. Its directors are no joint holders. How a director's power is recorded, changed and ended stays in **Directors** of [[Account-Mandates]]. An insolvency follows [[Account-Holder-Events]].

**Words.** An *owner* is a natural person who in the end owns or controls the company. The laws say beneficial owner. A *representative* is a person who may bind the company by law, by its statutes or by an appointment. A *signer* is anybody who shall give orders on the account. The *signing rule* says who signs for the company, alone or together. The *owner register* is the register of beneficial owners of the bank's country. The *chamber* is the Belgian body that names a bank for a business that others refused. Days are counted as in [[Counting-Periods]] unless a table here says otherwise.

| Rule | Condition | Proposed decision |
|---|---|---|
| BUS-01 | Somebody asks for an account for a company | Follow **The request**. Record one request, give a dated receipt and list what is missing. No account, number or balance exists yet. |
| BUS-02 | A request is open | Check the company, its representatives and its signers with the table **Checks before opening**. No account opens before this is complete, except without a signer as point 2 of that part allows. |
| BUS-03 | The bank must know who owns the company | Follow **Finding the owners**. |
| BUS-04 | What the bank found about the owners differs from the owner register, or the register has no entry | Follow **A difference with the register**. Reporting a difference is no report of a suspicion, and neither takes the place of the other. |
| BUS-05 | All needed facts are known, the bank records that a needed fact cannot be obtained or is clearly false, or a time limit for a decision in BUS-06 ends | Decide with the list **Opening or refusing a company**. The first point that applies decides. |
| BUS-06 | A request is waiting, or the bank refuses | Follow **Time limits for a company** and **What a refusal tells a company**. Time alone never opens an account. |
| BUS-07 | The chamber, the Banque de France or Bank Al-Maghrib names the bank | The bank may no longer refuse for its own commercial reasons. It must still check the company. Follow **A named bank and a company**. |
| BUS-08 | BUS-05 allows the account and the company has accepted the written agreement through those who may bind it | In one recorded step repeat the search for a freeze for the company, its owners, representatives and signers, then open the account as OPN-08 says. Follow **Opening the company's account**. If any part fails, nothing opens. |
| BUS-09 | The account is open and the company, its owners or its data change, or the bank doubts one of them | Follow **Later changes**. |
| BUS-10 | A company is dissolved, is struck off or no longer exists | Follow **The company ends**. |
| BUS-11 | BE wants to end an account that the chamber told it to open | It needs a ground in **Ending a Belgian basic service for a company**. FR uses the French column in [[Ending-Accounts]]. |
| BUS-12 | Nobody uses the company's account | Follow **An unused company account**. |

## The request

1. *Who asks.* The representatives who together may bind the company, or an agent whom they named for this in writing. At MA the model agreement asks the legal representative to open the account, so an agent is not enough there. One representative who can only sign with another may hand in papers. The request counts as received when all needed signatures are there.
2. *What it names.* The company, its register number, the purpose of the account, the expected kinds of payment, the owners, the representatives, every signer and the signing rule.
3. *Asked twice.* A second request while one is open leads to one decision and at most one account. Each request keeps its own date and its own time limit.
4. *A company that is still being founded.* It is not a person in law before it is entered in the register at FR and MA, or before its documents are filed at BE. The bank opens no ordinary account for it and none in the name of a founder. At MA this is a local choice, because the circular lists papers for a company that is still being founded. It says so in writing and names the step that is missing. The account on which founders pay in the capital is another product and is not part of this lab. A company at BE that is founded but still waits for its number may ask, because the law on the basic service names it too. The account opens only when the number is there.
5. *Lapse.* A request that waits without a running limit lapses after six months, as in [[Account-Opening]]. The company is told. At MA compliance first decides whether the missing data must be reported.

## Checks before opening

| What | BE | FR | MA |
|---|---|---|---|
| The company | Name, seat, list of directors and the rules on who can bind it (S520 Art 26) | Name, legal form, register number, seat and, if different, the place from which it is managed (S335 R. 561‑5) | Name, legal form, activity, address of the seat, tax number, register number and court, common business number, directors and signers (S258 circular 5/W/2017 Art 15) |
| Its proof | A recent extract of the company register and the statutes. The law asks for evidence that suits the risk (S520 Art 27) | An official extract less than three months old that shows name, form, seat, partners as far as the register names them and representatives, or a copy certified by the registry, if a representative attends in person (S335 R. 561‑5‑1). Otherwise at least two of the measures of R. 561‑5‑2 | The statutes, the legal publication or a register extract less than three months old, the accounts of the past year and the decisions that appointed the directors. A company without a full year has no such accounts and says so. A document that is not in Arabic, French or English needs a sworn translation |
| The representatives and signers | Identity and power verified before the person first uses the power (S520 Art 22, 30 and 31) | Identity and power verified (S335 R. 561‑5‑4) | The same data as for a private customer, and the paper that gives the power (Art 14 and 15) |
| Purpose | Before opening (S520 Art 34) | Before opening (S335 L. 561‑5‑1) | Before opening, with the financial position, the origin of the money, the reason for a new account and other accounts at the bank (Art 23) |
| Tax residence | A signed statement of the company and, if it is passive, one about each owner. TAX-01 to TAX-04 in [[Business-Tax-Residence]] | The same | The same |
| Talk | Not asked for by the texts read | Not asked for by the texts read | An interview with those who apply and any agent before the opening. The report is signed by the customer and the bank (Art 13) |

1. *Same proof everywhere.* As a local choice each bank asks for an extract that is less than three months old on the day of the decision.
2. *A signer who is not checked yet.* The account can open without this person at BE and FR if the others can meet the signing rule. The person gets no login and no power until MND-01 or MND-05 is complete. At MA everyone named to run the account belongs in the file before the opening. If one is missing, the company takes that name out of the request or waits.
3. *The signing rule.* Record what the law and the published statutes say.
   - BE. Directors can be bound to sign together. Such a clause counts for the bank once it is published. A limit on amounts or a division of tasks does not, also if it is published (S542).
   - FR. Each manager of a SARL can bind it alone. The president binds a SAS and the managing director an SA. Limits in the statutes do not count for others (S377, L. 223‑18, L. 225‑56 and L. 227‑6). The bank still checks that the person has the power under the statutes, because the Court of Cassation asks this (S545).
   - MA. Each manager of a SARL can bind it alone (S544). For an SA the appointing decision shows who can.
   - A company can ask the bank for a stricter rule, for example two signatures. This is an agreement with the bank and holds for its orders.
4. *Prominent public office.* The bank asks this for each owner, representative and signer. The approval and the origin of money are needed as **Prominent public office** in [[Account-Opening]] says.
5. *Facts for payments abroad.* MA also records whether the company is resident for exchange control and under a special regime. [[Moroccan-Exchange-Controls]] relies on it. If this is missing, the account can open, but MAD-16 sends a payment from or to abroad to REVIEW.
6. *Someone who comes for another.* A signer who really acts for a hidden person, or a company whose address and activity nobody can explain, is not checked. A new company, a low turnover or the lack of a website is no reason by itself. At MA the bank pays particular attention to the new account of a newly founded company (S258 circular Art 35).

## Finding the owners

| Bank | Who counts by a share | If nobody counts by a share |
|---|---|---|
| BE | More than 25% of the votes or shares, directly or through others. The law calls this a sign of ownership (S520 Art 4, 27°) | Whoever controls the company by other means. Then the senior manager |
| FR | More than 25% of the capital or votes, directly or through others (S335 R. 561‑1) | Whoever controls it by other means. Then the legal representative |
| MA | 25% or more of the capital or votes, directly or through others. The decree on the register says so (S593). The circular of 2017 says more than 25%, and S251 changes this to 25% or more. That change is not confirmed as in force, see [[Business-Account-Evidence]] | Whoever controls it by other means. Then the main director |

1. *Draw the chain.* The company names every holder up to natural persons and brings a paper for each step.
2. *Test each person in two ways.* First multiply the shares along each chain and add up the results. Then follow control. Whoever controls a company in the chain, for example with more than half of its votes, counts with the whole share that this company holds. A person who reaches the line of that bank in one of the two ways is an owner. At BE the law itself counts a share of more than 25% that is held by a company which a person controls (S520 Art 4, 27°). French law names indirect shares and no method. A Moroccan directive multiplies and also counts a chain of majorities. Using both ways at FR and MA is a cautious local choice.
3. *Other control.* Ask about agreements between holders, the right to appoint most directors, different votes per share and people who act together.
4. *The last step.* The bank may record a director in place of an owner only if it has recorded every step above, nothing in the chain is unexplained and there is no suspicion. BE and FR state the last condition. MA does not, and the lab uses it there too. An owner who cannot be found because papers are missing is not such a case. The company is then not checked.
5. *Verify.* Record the name and, as far as the law asks, the date and place of birth of each owner. Verify identity by means that suit the risk. The owner register alone is never enough. The director who stands in for an owner is verified in the same way.
6. *Unknown and refused.* If the company refuses to name an owner, or two papers contradict each other and nobody explains it, point 2 of the list below applies.

## A difference with the register

| Bank | Proof from the register | Who is told of a difference |
|---|---|---|
| BE | The bank collects a proof of registration or an extract when the relationship starts (S520 Art 29). Without one the account does not open. A new company has one month to register its owners (S592), but the ten days of BUS-06 do not wait for that. See point 3 | The Treasury, electronically (S520 Art 74/1) |
| FR | The bank collects the information of the register (S335 R. 561‑7) | The registrar of the commercial court. A missing entry is a difference too (S335 L. 561‑47‑1) |
| MA | The bank may look into the register for a fee (S593). S251 would name the register as one of the means to verify the owners (Art 15). That it looks for every company is a local choice | Nobody. No duty was found. The bank asks the company and records the answer |

1. *When.* Compare at the opening, at each change of an owner and at the yearly look in **Later changes**. Report by the end of the next business day after the bank has established the difference. The laws name no period, so this is a local choice.
2. *What is a difference.* Another person, another kind of ownership or a clearly other share. A spelling mistake is corrected with the company. At MA an older paper can leave out a holder of exactly 25%, because the circular of 2017 says more than 25%. The bank asks for this holder. The older paper is no false statement.
3. *At BE a missing entry.* The law does not say whether it is a difference. During the month after the founding the bank reports nothing. Later it reports it, as a cautious reading. If a young company has no entry by business day 8 after its request, the bank tells it on that day that the request would be refused on day 10. It offers to take the request back and hand it in again with the entry, so that no refusal is counted against it. Day 8 is a proposed value. Whoever does not take it back gets the refusal, which names the entry.
4. *Opening.* A difference alone does not stop the opening if the bank has verified the real owners by other means. If it still does not know who is right, the company is not checked.
5. *What the company hears.* The bank asks it to explain the facts and to correct the register. It does not say that it reported or will report. At BE the law keeps the reporter secret. At FR and MA the same silence is a local choice.
6. *If no account opens.* A difference that the bank has already established is reported at BE and FR also when the request is refused or taken back. A missing entry of a Belgian company in its first month is then not reported, and the bank does not look again. That the bank does not look again is a local choice. The duty to report covers only what it found.
7. *Struck off at FR.* The registrar can strike off a company that does not react within three months. **The company ends** says what follows.

## Opening or refusing a company

1. **Freeze.** The company is under an asset freeze that binds this bank, or a listed person owns 50% or more of it, controls it or is one of its owners under BUS-03. Money for a company of the first two kinds is in principle treated as money for the listed person at BE and FR (S349, paragraphs 62 to 70). The guidelines for banks there add a company whose beneficial owner is listed (S584). MA uses the same test as a local choice. SUS-12 in [[Stopped-Payments]] looks at a payer in the same way. Refuse. If the company brings facts against this presumption, REVIEW decides before the time limit. Shares of several listed persons are added up. A listed person who has less than all this does not make this point apply. That person can never be a signer, and compliance decides under point 4. A listed person who counts as owner only because they lead the company, since no other owner was found, makes this point apply too. For an open account this means a freeze. The bank asks the authority on the same day whether the freeze covers the money of the company, and nothing is released before the answer. No source read speaks about this case, so it is a cautious local choice. A possible match that is not settled is treated as in **Opening or refusing** of [[Account-Opening]].
2. **Not checked.** BUS-02 or BUS-03 is not complete at the time limit, or a needed fact cannot be obtained or is clearly false. Refuse and name what is missing. At BE and FR compliance decides on the same day whether to report a suspicion. MA reports at once if identification data are incomplete or clearly false.
3. **Grounds that Belgian law orders.** The law orders BE to refuse if a director or a person who really manages the company was convicted of fraud, breach of trust, fraudulent bankruptcy or forgery, or if the company gave wrong information to the bank's questions about money laundering (S590 VII.59/6 §1). The text sets no age for the conviction. It also does not say that the bank must know of it. That the duty binds only a bank that knows is a reading with a legal risk, because the bank does not ask. The conviction must be proved by a judgment or an official extract, and a name in the press is not enough. A slip that the company corrects at once and that changed nothing is not wrong information. That is a reading. FR and MA have no such list. There a conviction is only a fact for point 4.
4. **Risk that cannot be controlled.** Two authorised operators record why this company's own facts create a risk of money laundering or terrorist financing that closer monitoring or fewer services cannot control. Refuse. A sector, a country, a young company or a foreign owner is never enough alone.
5. **Another account.** BE may refuse a company that has another account in Belgium or another member state, or that ended its own accounts to get the basic service. The suggestion is not to use either. Another account never counts if its bank has announced its end or if the company proves that it does not give the services that its business needs.
6. **Commercial refusal.** The suggestion is to use none.
7. **Open.**

## Time limits for a company

| Bank | Starts | Decide by |
|---|---|---|
| BE | The request is received. Missing papers do not delay the start, because the law ties it to the request | Business day 10. The law asks for reasons by then if the company wants them (S590 VII.59/4 §3) |
| BE, no answer | The request is handed in | The end of business day 15. By law silence then counts as a refusal. On the next business day the bank sends the refusal in writing with the reason, and a case opens. A later decision to open stays possible. It does not take away the refusal that the company can already show to the chamber. That is a reading |
| FR | The last document needed arrives, or the bank records that a needed fact was refused or cannot be obtained, whichever comes first | Business day 6. This is a local choice. The law sets this limit only for people who act for private purposes (S335 L. 312‑1 II) |
| FR, no answer to a company that has the right | The request is handed over at the counter or its receipt is confirmed | Calendar day 15. By law silence then counts as a refusal. The certificate goes out on the next open business day. The request stays open (S335 R. 312‑6‑1) |
| MA | The same as at FR | Business day 10. No legal limit was found |

If the period at BE ends while the company is not checked, point 2 applies. The bank keeps the papers, and a new request needs only what is missing. If only one paper is on its way, the bank says so before day 10, and the company can take the request back and hand it in again. Then no refusal is counted.

## What a refusal tells a company

The bank writes on the business day of the decision, free of charge, to the representatives who asked.

| Bank | Content |
|---|---|
| BE | The specific reason, also if the company did not ask for it. The complaint and appeal routes with the name, address, telephone number and e-mail of the body for complaints and of the supervising ministry. The form for the chamber. The conditions to use it, which are refusals by three banks, or by two if the company was also told that its accounts will end. A decree still says three in every case. The law is higher and later |
| FR, company without a deposit account in France | A certificate of refusal on paper, the reason, and that the Banque de France can name a bank. The company writes there itself. The law asks the bank to offer to forward the request only for natural persons |
| FR, company with such an account | The reason. No certificate for the Banque de France, because the right is missing. An account whose end the other bank has announced does not count |
| MA | The reason, where to complain and, for a company without a sight account, that a request by registered letter with proof of receipt opens the way to Bank Al-Maghrib |

**Secret reasons.** **Reasons that must stay secret** in [[Account-Opening]] applies. BE can leave out the reason if S520 Art 55 forbids to tell it (S590 VII.59/4 §3). FR and MA give a true but general text that compliance approved. A conviction or another personal fact about one person is not told to the others. The letter to the company then names the legal ground in a text that compliance approved, for example that a ground in VII.59/6 concerns a person who manages the company. The person concerned can get the details alone. Any other fact is named as far as the company needs it to correct it.

**A coming change at BE.** A bill that the Chamber voted on 17 December 2026 would ask BE for a standard document with every refusal, a notice to the chamber within five business days if a named bank refuses or ends the service, and a yes or no to the chamber's question whether the law on money laundering was the ground (S775). A company could then use only refusals of the last six months. On 31 December 2026 no publication was found, so it is not confirmed as law and this draft does not apply it. Compare again when it is published. [[Business-Account-Evidence]] has the details.

## A named bank and a company

- **BE.** The chamber names a bank after it has looked at the convictions of the last five years and the freeze lists. The bank offers the basic service within 45 calendar days after the chamber's decision was notified. If it needs longer to check identity, it tells the company and the chamber in writing before that day how much longer. This is once and at most 30 calendar days (S591 Art 2 §8). If identity or an owner cannot be verified by then, it opens nothing and tells both in writing. This rests on S520 Art 33 and S591 Art 2 §8, although the conclusion of S594 treats a failed identification only as a ground to end the service. A signer who fails gets no power, as in **Checks before opening**. If the company gave wrong information, the law lists no ground for a named bank to refuse but one to end the service (S590 VII.59/6 §2 and §3). REVIEW decides that case too before the last day. If the purpose cannot be established or point 4 applies, REVIEW decides before the last day. S520 forbids a relationship without a purpose, but the body for complaints found in one case that a named bank cannot refuse for this and can only end the service later (S594). Which text prevails is open, and until it is decided nothing opens. A decision of that body in the bank's own case binds it. If point 1 applies, nothing opens and REVIEW decides what the chamber is told. Every refusal of a named bank is in writing and free, with the reason and the complaint routes, as far as secrecy allows. If the last day is closed, the bank acts on the business day before. The law also allows a refusal because of a conviction, or because the company opened another account after it applied. The suggestion is to use neither.
- **BE, content.** An account in EUR without credit and without a negative balance. The yearly price may be at most €420. The lab charges nothing and offers no cash, for which S591 Articles 12 and 13 have their own conditions.
- **FR.** The Banque de France names a bank by the end of the next business day after it has all papers. The bank sends its list of documents by business day 3 and opens by business day 3 after the last one. The basic services are free (S335 L. 312‑1 III, D. 312‑8 and R. 312‑7). If the company cannot be verified, nothing opens and the bank tells the Banque de France why (L. 561‑8 and R. 312‑8‑1). If the company itself is frozen, the bank asks the minister first (L. 562‑14). Whether that text also covers a company that only belongs to a listed person is open, so REVIEW decides. An authorisation does not replace the checks. If only point 4 applies, or an approval is missing, REVIEW decides before the limit. The naming lapses if the company does not answer for six months.
- **MA.** The same steps as in **When another body names the bank** of [[Account-Opening]]. That a company can use this route is a reading of “every person” in the law (S258 law 103-12 Art 150). A trader must have an account (S250 Art 18), but this duty is the trader's and gives no right against a bank.

## Opening the company's account

1. The holder is the company, with its register number. The record keeps the signing rule, each signer with a power under [[Account-Mandates]], the owners and the way they were found, and the date of the next look.
2. The representatives who opened the account have a recorded power from this step. Every other signer follows MND-01.
3. The first state is that of [[Account-Opening]]. At MA an account that a representative opened at a distance takes only credits until a representative who may bind the company at that time has come to the branch, the report of the interview is signed and the papers of the company are complete. If no representative can come, point 3 of **Closing before the visit** in [[Account-Opening]] applies in the same way. The rule on a first credit from abroad speaks of a customer who lives abroad. It does not apply to a company with its seat in Morocco.
4. The agreement gives the company the same protection for payments as a private person. The laws of BE and FR allow less for a company. The lab does not use that, as [[Payment-Exception-Basics]] already says.
5. BE reports the account, its holder and every agent to the central contact point by business day 5. FR reports it to the national file of accounts within one month, with the legal representatives and the holders of a power (S524, S526). A late report opens a case and never blocks a payment.
6. If the account closes before the visit at MA, OPN-12 applies in the same way.

## Later changes

1. *What the company reports.* A new name, seat, legal form, activity, owner, representative or signer. A representative or a signing rule follows MND-05. What a change means for the tax residence follows TAX-05 and TAX-06 in [[Business-Tax-Residence]], with times of their own.
2. *What the bank does itself.* It looks into the company register and the owner register once a year, and at once when it learns of a change. The laws ask for current data and set no period for this lab's customers. One year is a proposed value.
3. *New owner or new data.* The bank asks for the papers. The company has ten business days after the question was delivered. Two operators can give ten more once. The account works meanwhile. A new owner is compared with the freeze lists on the day the bank learns the name. The register is compared again under BUS-04.
4. *Doubt.* If the facts show that the bank may not know who the company is, who owns it or who controls it, the steps in **Doubt about the holder** of [[Account-Opening]] apply. There “identity” then also means the owners and the control. For a basic service at BE its point 4 uses the table of BUS-11 in place of the list for private persons. That table has a ground for this case. A late paper about a known fact is no such doubt. If the period of point 3 ends and a fact about identity, owners or control is still not proved, it becomes one. For any other missing paper the bank asks again every month, and the account works.
5. *A listed person becomes an owner.* If point 1 of **Opening or refusing a company** then covers the company, the bank records a freeze of all accounts of the company under ACC-08, and REVIEW hears the company the same day. The hearing ends no freeze. Facts that speak against it go to the authority on the same day, and the money stays frozen until the authority or a court has answered. A wrong match of the owner's name follows SUS-11 in [[Stopped-Payments]]. A lower share goes to compliance.
6. *Another company.* A merger, a split or a move of the seat to another country is not covered. REVIEW decides who the holder is. The account takes no new order meanwhile, and money still arrives.
7. *An owner dies.* The company goes on, and whoever has a recorded power can still order. The bank asks who the heirs are, but the period of point 3 does not run while they are not yet proved. REVIEW looks at the case every month. The death alone is no doubt under point 4. An order of the company to the estate or to an heir is refused while the heirs are not proved, except for a wage or another debt that two operators see proved. An instant order is refused at once, and an ordinary one that is not decided before its last window is refused. No text read decides this, so it is a local choice that counsel checks.

## The company ends

| Event | Effect |
|---|---|
| Dissolved, and the liquidation goes on | The company still exists for its liquidation (S592 for BE, S377 L. 237‑2 for FR, S543 for an SA at MA). It stays the holder. The liquidator represents it. This is no event of ACC-15 if no insolvency was opened |
| Dissolved because of insolvency | [[Account-Holder-Events]] decides |
| Dissolved at FR while one other company holds all shares | No liquidation follows. All that the company has passes to that holder. The company ends only when the thirty days for creditors to object, which run from the publication of the dissolution, are over, or when an objection is settled (S378 Article 1844‑5). See point 6 |
| Dissolved and closed in one act at BE | No liquidator exists. The next row applies |
| Liquidation closed | The company no longer exists. See point 3 |
| Struck off the register without a closed liquidation | The company may still exist. See point 4 |

1. *Proof.* The decision and the register entry. The bank records the end of the directors' powers when it has the decision or the entry, whichever comes first, as point 3 of **Directors** says. The case of point 6 is an exception. There the power stays for the payments that it names, and only for them. At FR and MA the dissolution counts for others only from its entry. The bank that has the decision still stops, because it knows.
2. *During the liquidation.* The liquidator is recorded under MND-05 with the proof of the appointment. Until then the account takes no new order, money arrives and sent orders finish. An older order that is not sent goes on only if it pays somebody who is not a director, a shareholder or a person close to them. The others wait for the liquidator until their time limit and are then refused. A request of a director to close the account waits as well. As a local choice every agent's power also stops until the liquidator confirms it. This is an exception to point 5 of **Directors**, because the purpose of the company has changed.
3. *After the liquidation.* From the day on which the bank has the proof nobody can order. Orders already sent keep their result. An unsent order ends. If the company's money is frozen or under another legal restriction, **Closed under a restriction** in [[Account-Lifecycle]] comes first. The account closes, and the balance becomes a named obligation under ACC-26. REVIEW names who may receive it. At BE it belongs to those who held the shares when the liquidation closed, together (S592, Article 2:104). At FR a sum that was allotted to a creditor or a shareholder and could not be paid goes to the Caisse des dépôts one year after the liquidation closed (S377 R. 237‑18). The text gives this to sums of a distribution and does not name a balance that everybody forgot. REVIEW therefore first asks whether the balance is such a sum, before the longer way of FHM-05. At BE a sum that a court allotted when it closed a liquidation, and that could not be paid, goes to the Caisse des Dépôts et Consignations on the order of that court (S596). The code also lets a decree say what happens if no shareholder is known, and the decree read has rules only for a dissolution by a court. REVIEW checks this too before FHM-05. For MA the answer was not found. The bank never pays the last director or the liquidator only because they had the power before. [[Former-Holder-Money]] says what happens if nobody comes.
4. *Struck off only.* The bank asks the company on the same day to restore the entry, and allows ten business days after delivery. The account works meanwhile for what a recorded representative orders, unless a doubt under **Later changes** exists. If the entry is not restored, REVIEW decides by the end of the fifth business day after that. If the owners and the control are known, the account goes on, and REVIEW looks again every month until the entry is back or the end of the company is proved. If they are not, point 4 there applies. That the company goes on without its entry is a reading.
5. *A report without proof.* It changes nothing yet, with one exception. If a recorded director or agent reports the dissolution, point 3 of **Directors** in [[Account-Mandates]] stops the power of every director until the end of the next business day. The bank looks into the register on the same day and asks every representative.
6. *One company takes over all at FR.* The bank waits for no liquidator. From the proof of the dissolution nothing goes to the holder or to somebody close to it, money arrives and sent orders finish. An older order that is not sent needs the same decision of the two operators as a new one. A request of a director to close the account ends. The company still exists in this time and has to pay its debts, also to end an objection. So the last recorded representative can still ask for a payment that the company already owed or that a court ordered. Two operators see the invoice, the contract or the decision, and allow or refuse the payment by the end of the next business day. An instant order is refused at once. An ordinary one that is not decided before its last window is refused. Every other order is refused. REVIEW decides within five business days after the holder has proved that the thirty days ended without an objection or that the objection is settled. The account then closes, and the balance is owed to that holder, who is checked as BUS-02 says before it is paid. If no proof comes within three months, REVIEW asks the holder and the register again and then every month. The limits on orders and the periods are local choices.

## Ending a Belgian basic service for a company

| Ground (S590 VII.59/6 §2) | Notice | Suggestion |
|---|---|---|
| A director or real manager is convicted of fraud, breach of trust, fraudulent bankruptcy or forgery | None. The ending takes effect at once | Only for a conviction that the bank did not know when it opened, and not if that person has left the company |
| The company used the account for illegal ends | None | Use it. Two operators record the proof |
| Wrong information to get the service or to a question about money laundering | None | Use it only if right information would have changed the decision |
| The law on money laundering asks for it | None | Use it. This differs from a private person, whose list has no such ground |
| Another account that gives the same services was opened | At least two months | Do not use it |
| No payment for more than twelve months in a row | At least two months | Do not use it |

“At once” means when the letter reaches the company, after the time to answer that [[Ending-Accounts]] gives. The letter is in writing and free. It gives the specific reason, the complaint routes with the body for complaints and the supervising ministry, the last day and what happens to the balance. It also says that a company that was told of the end of its accounts can go to the chamber after two refusals. The law on companies asks for no copy to the body for complaints or to a debt mediator, so none is sent. The sentence on a basic account for private persons in **What the letter says** of [[Ending-Accounts]] is left out. The same holds when BE ends an ordinary account of a company. **Reasons that must stay secret** and the other parts of that note apply. An account that BE opened without the chamber is no basic service. It can end only for a reason in **The bank ends another account** there. What it says about the holder then means the company. What a director did counts only if the director acted for the company.

## An unused company account

| Bank | What applies |
|---|---|
| BE | The law on dormant accounts names only natural persons as holders (S527, Article 23, 10°). No company's money goes to the public fund under it. The bank keeps the money and the account. As a local choice it writes to the seat and to the representatives after twelve months without a sign, and then every year. If a letter comes back, it looks into the company register the same day |
| FR | [[Dormant-Accounts]] applies as for a living holder, because the law speaks of the holder and asks the bank to tell the fund the name and the legal form if the holder is a legal person (S335 L. 312‑19 and L. 312‑20). The account is dormant after twelve months, and the money goes to the fund after ten years. A sign comes from a representative or from somebody with a recorded power. The period after a death never applies. The transfer names the company, its legal form and its register number |
| MA | [[Dormant-Accounts]] applies in the same way, with the notice six months before the end of ten years (S258 law 103-12 Art 152) |

If the search shows that the company has ended, **The company ends** applies and not this part. Money that is then owed to nobody known follows [[Former-Holder-Money]]. At BE no company account ends only because it is not used. At FR and MA it ends after the ten years. At MA reason 6 in [[Ending-Accounts]] can also end one that never received money.

## Choices for the owner

| Choice | Suggestion | Alternative |
|---|---|---|
| Commercial refusal of a company | None. Every company that passes the checks gets an account | Let each bank list its grounds. Companies then depend on the chamber, the Banque de France or Bank Al-Maghrib |
| BE asks directors about convictions | Do not ask. Use only a conviction that an official document shows | Ask every director for a statement or an extract. The law orders a refusal without saying that the bank must know. By not asking, the bank risks opening against it. By asking, it handles sensitive data, and whether it may was not found |
| Two ways to count an owner's share | Use both and take the stricter result | Multiply only at FR and MA. Someone with control through a chain can then be missed. At BE the law asks for both |
| Time to decide on a company | BE 10, FR 6 and MA 10 business days | Another period. At BE not above 10 |
| Look at the registers | Once a year | Only when the bank learns of a change, or by risk |
| BE ends a basic service after twelve unused months, or because of another account | No | Yes, with two months' notice |
| Unused money of a company at BE | It stays at the bank, with one letter a year | End the account with notice and keep the money as owed |

Sole traders have their own rules in [[Sole-Trader-Accounts]], and ordinary associations in [[Association-Accounts]].

## When to look again

Regulation (EU) 2024/1624 applies to BE and FR from 10 July 2027 and has its own rules on owners. A Belgian bill on refused accounts would change the reasons and add a second look at each refusal (S595). Look again too if the body for complaints or a court decides whether a named bank must open without knowing the purpose.
