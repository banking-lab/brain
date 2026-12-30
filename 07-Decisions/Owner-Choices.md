# Choices for the owner

Prepared 30 December 2026. Apart from **Already answered**, nothing here is decided. Nothing is approved. This note collects what the drafts leave to the project owner, so that nobody has to look through more than ten notes. The note that owns a rule also owns the full text of its choice. A decision belongs in [[Decision-Log]].

## How to use this list

- **Answer by number or letter.** “Suggestions 1 to 9 accepted, 7 different” is enough. “Yes” alone is unclear, because some suggestions are No.
- **When.** No question here blocks the drafting. Each should be answered before the owner approves the rules that it belongs to, because that approval also accepts the suggestions and values in their text. The questions about what exists in the lab should come first, because other rules follow from them.
- **What an answer does.** It approves no rule and closes no open gap. Most of these drafts also wait for open gaps, see [[Definition-Of-Ready]].

## Already answered

[[Decision-Log]] holds the answers of 30 December 2026.

| Letter | Question | Answer | Where |
|---|---|---|---|
| A | What happens to held money if nobody decides in time? | Decide in stages and keep it held | [[Held-Money-Options]] |
| B | When does the payer get the held money back if an international payment has no result? | After four business days. That only days count on which all three banks are open is a proposal of the draft | [[Unfinished-Payments]] |
| C | May businesses hold accounts? | Yes. Rules for an ordinary company and for a sole trader are drafted and not approved | [[Business-Account-Opening]], [[Sole-Trader-Accounts]], [[Account-Mandates]] |

Question A has three smaller parts that are still open:

- A1. Does the bank pay a refund on its legal day from its own money, also if the held money is not decided? Suggested yes.
- A2. Which person at the bank is the last decision maker? Many rules use this role. No suggestion.
- A3. May a Belgian bank compute protected income itself if no bailiff has to? Suggested yes, by a qualified reviewer.

## What exists in the lab

| No. | Question | Suggestion | If the answer is different | Where |
|---|---|---|---|---|
| 1 | May children hold accounts? | None yet. A request for a child is out of scope until this is answered | After a yes, rules on parents and consent must be written | [[Account-Opening]] |
| 2 | Do overdrafts, direct debits, cards, cash and the deposit guarantee stay outside? | None yet. The drafts leave them out | Each of them needs new rules | [Handoff](../START.md) |
| 3 | Do payments with a separate cover payment and instant payments with one bank outside the SEPA area come in a second phase? | None yet | They are added or dropped | [[Payment-Mesh]] |
| 113 | May a customer look at the account through the app of another provider? | Not in the first version. The law at BE and FR gives this right for an online account, so the lab then says openly that it leaves it out | Rules are needed for the consent, the access and its end. MA has to be researched | [[Product-Coverage]] |
| 59 | Can a payer keep a list of payees, or copy an earlier payment? | Neither in the first version. The payer enters name and number again | Yes. The list or the copy only fills in the data, and the bank shows the payee before the payer agrees. The check of the name and the authorization stay due for each payment | [[First-Payment]] |
| 61 | Which ways to use a bank come first: the screens for customers, the screens for employees, the command line, the packages for developers or the interface for software agents? | None yet | The order of the milestones changes | [[Product-Coverage]] |
| 62 | Must banks that run different releases of the software be able to pay each other, and how far may the releases be apart? | Yes, as long as they still speak a message version that all of them have agreed. How far apart is not proposed | If all banks must run the same release, one bank's upgrade needs the others | [[Bank-Installation]] and [[Product-Coverage]] |
| 76 | Can a bank in the lab define a product of its own? | No. Each bank switches the products given to it on or off and sets their limits. These are local, ordinary euro, instant euro and international payments, at MA only local and international ones | Yes. Rules for the definition, the approval, the contract and the end of a product must be written first | [[Product-Coverage]] |
| 77 | Does a bank in the lab report statistics, tax data and incidents of the whole bank to authorities? | Not in the first version. Reports about one customer or one payment stay, such as a suspicion. [[Customer-Complaints]] already leaves the reports of the complaints unit outside | Yes. The duties of each country must be researched, and the reports go to a simulated authority | [[Product-Coverage]] |
| 78 | Does a bank have operators on duty at night and on closed days? | No. Machines go on. For each kind of alert at least two people can be reached one after the other, and compliance can also decide on that day. Other cases wait for the next business day, so a customer can wait longer | Yes, in shifts. More people are needed, and cases are looked at sooner | [[Operating-Day]] |

## People and money

| No. | Question | Suggestion | If the answer is different | Where |
|---|---|---|---|---|
| 5 | May a company accept an order that one of its directors denies, if that director cannot bind it alone? | Yes, before the refund and unless the bank found a stranger behind it. An order that is not sent yet ends all the same, and the company gives a new one | The bank refunds first and claims the money back | [[Payment-Exceptions]] |
| 7 | A payment between two customers of the same bank was made by the bank's own mistake, such as a second execution. Does the bank ask the payee before it takes the money back? For a denied payment the owner has chosen yes | Yes, in the same way | The bank takes it back where its terms allow that and bears fewer losses. A French ruling allows it only with the payee's agreement or such a term | [[Payment-Exceptions]] |
| 8 | A payment succeeds after the payer got the money back. Does the bank ask the payer before a debit? | Yes. Silence counts as no, and the bank then claims the money or bears the loss | It debits without asking if the contract allows it | [[Unfinished-Payments]] |
| 9 | If the payer agrees to that debit, may the Moroccan bank make it in dirhams? | Not until it is settled who bears a difference in the exchange rate, which is open question G004 | It debits the dirhams of the original order at most and bears the difference in the rate | [[Unfinished-Payments]] |
| 10 | An agent orders after the mandate ended, and the bank did not know. Does the customer get the money back? | Yes, once the end is proved | The bank relies on the law that protects those who did not know, and the customer bears the loss | [[Account-Mandates]] |
| 11 | Can a payer at BE or FR withdraw an international order that the bank has received and not sent? | No, as for ordinary transfers | Yes until the sending. A mistake noticed at once then costs nothing | [[Unfinished-Payments]] |
| 12 | The check of the payee's name failed or cannot be proved. Who bears a doubt about whether that caused the wrong payment? | The payer's bank, also if nobody knows at which bank the technical fault was | REVIEW decides each case, or the payer must show the cause. Customers then get their money back less often. No draft holds this alternative. If the check itself cannot be proved, it goes against the bank's duty to show that it did the check | [[Wrong-Account-Payments]] |
| 13 | A freeze hit the wrong person. May a bank at BE or FR end it alone? | Yes, if only the bank made the match and checked documents exclude it. No text read says that a bank may do this. If the bank errs, it pays a person on the list | It always asks the authority, as at MA. An innocent person then waits longer | [[Stopped-Payments]] |
| 14 | A person's possible match with a freeze list is not settled. Does a bank open an account? | No, not before it is settled | It opens one for a natural person and treats the money as frozen, as European guidance recommends | [[Stopped-Payments]], [[Account-Opening]] |
| 15 | An incoming instant payment looks suspicious. Is it rejected or accepted and blocked? | Rejected | It is credited and blocked until the check ends. Guidance allows both ways and a French report calls a short block legitimate, but no text of law with a clear basis for it was found | [[Stopped-Payments]] |
| 16 | The bank has reported a suspicion about an outgoing payment that is not instant, and the authority says nothing. Is it sent? | No at BE and MA, unless the refusal itself could warn the customer. Yes at FR. An instruction of the authority comes first. The refusal at BE carries a legal risk | Refusing everywhere adds a legal risk at FR. Sending everywhere avoids the risk of a refusal at BE, but suspicious money leaves the bank. No Moroccan text on this was read | [[Stopped-Payments]] |
| 17 | Does credited money under a suspicion become free one working day after the report, if the authority does not stop it? | Yes | After three working days without an answer, as a new EU rule will allow from July 2027 | [[Stopped-Payments]] |
| 18 | May a bank refuse an ordinary account for business reasons? | No. Everybody who passes the checks gets one | Each bank lists its reasons | [[Account-Opening]] |
| 19 | May a Belgian bank refuse a basic account because the person has another account or savings? | No | Yes, with evidence for each refusal | [[Account-Opening]] |
| 20 | May a bank end an ordinary account without one of the six listed reasons? | No | Yes with notice, as the law allows | [[Ending-Accounts]] |
| 21 | May a Belgian bank end a basic account that nobody used for 24 months? | No | Yes, with two months of notice | [[Dormant-Accounts]], [[Ending-Accounts]] |
| 22 | May money that a bank still owes after a closing go to a public fund? | Yes, after five years at BE and ten at FR and MA, with a decision each time | It stays at the bank without an end | [[Former-Holder-Money]] |
| 23 | Does a bank ever refuse to pay a former holder because the claim is too old? | No | Yes, once counsel has confirmed the time limits | [[Former-Holder-Money]] |
| 24 | Who can collect money that is left from a joint account? | All former holders together. At MA one of them may get an equal part, with exceptions in the note. If one stays silent for years, the money can go to the fund | One of them gets the whole, if each could order alone before | [[Former-Holder-Money]] |
| 41 | One heir of a dead joint holder is frozen. How much of the joint account is frozen? | The whole balance, until the authority or a qualified reviewer names the part that is free | Only the part that the dead holder may have had. The part is not known, so the bank can pay out frozen money | [[Joint-Account-Events]] |
| 45 | A payer who is on no list orders a payment to a person on a freeze list. Is the payer's money free again after the refusal? | Yes, once two people have checked by the next business day that the payer does not act for the listed person and is not owned or controlled by that person | It stays held until the authority has answered. The payer then waits without a known end | [[Stopped-Payments]] |
| 52 | May the lab use one careful result while the law is open on an attachment or a freeze that comes after a payment was sent? | Yes. The bank carries the amount as its own exposure, and nothing is debited or released without a decision, apart from the exceptions in ACC-10. The customer cannot use the held money or some later credits in that time, although the law may later say that they were free. The bank may lose the amount, or pay a payer back who is also free of the debt. A yes does not settle the law. The gap stays open until a source or a lawyer answers it | Use only ACC-25 to ACC-28 in the first version, so that a person decides each such case | [[Account-Lifecycle]], [[Account-Change-Basics]] |
| 25 | Does a notice that ends a mandate count at once and in any form? | Yes | Only in writing or after one to three days. The former agent can then still pay | [[Account-Mandates]] |
| 26 | Can one joint holder end the mandate of an agent of all? | Yes, in every country | At MA all must sign, and the agent stays until then | [[Account-Mandates]] |
| 27 | Can a holder be added to or taken off an open account? | No, a new account is opened | Yes if all agree. Many rules then need a date for each holder | [[Account-Mandates]] |

## Service

| No. | Question | Suggestion | If the answer is different | Where |
|---|---|---|---|---|
| 28 | Does the bank warn the holder of an unused account when the amount is below the limit of the law? | Yes, with one letter | No letter. The holder loses the money without a warning | [[Dormant-Accounts]] |
| 29 | Does the bank take all steps to find a former holder also for a very small amount? | Yes | One message only, because letters can cost more than the money | [[Former-Holder-Money]] |
| 30 | Does a login without an order keep an account in use? | Yes | No. More people lose access although they were in contact | [[Dormant-Accounts]] |
| 31 | The bank ends an account and a complaint about it is open. Does the account still end on the day in the letter? | Yes | It waits for the first answer. A holder keeps the account longer, and so does one who misuses it | [[Ending-Accounts]] |
| 32 | Is the holder of a basic account asked before the bank ends it? | Yes, with ten business days to answer. Not after illegal use or if the reason must stay secret | The bank ends it without asking, and a mistake is found later | [[Ending-Accounts]] |
| 33 | A holder at BE or FR ends the account. Must the holder wait? | Only while a payment is open, at most one month at BE and 30 days at FR | It ends at once, and open payments are owed after the end | [[Ending-Accounts]] |
| 34 | May a Moroccan bank limit an account that was opened on instruction to cash? | No | Yes. Such customers cannot send transfers | [[Account-Opening]] |
| 35 | Do the short periods for complaints about payments also hold for every other complaint at BE and FR? | Yes, 15 and at most 35 business days | Longer periods. A consumer at BE must still get an answer as soon as possible | [[Customer-Complaints]] |
| 36 | Does every customer get a statement each month, a free paper copy at BE and MA and a yearly overview? | Yes | Only what the law of the country asks. At MA that is a statement every three months | [[Customer-Information]] |
| 37 | How does a person agree to an order at a branch? | By a signature on paper or on a screen | A code sent to a telephone, which a person who lost it cannot use | [[Branch-Orders]] |
| 38 | Is an order accepted with an expired document? | Only with a second valid document or, at BE and FR, with a check by a second employee | It is refused until there is a valid one | [[Branch-Orders]] |
| 39 | Can a branch take a form and enter it later? | No | Yes. The order then counts from the entry | [[Branch-Orders]] |
| 40 | Are orders by post or telephone offered? | No | Yes, with a call back | [[Branch-Orders]] |
| 44 | How does somebody order at a branch who cannot sign or cannot read? | At BE and FR in spoken words or by a mark, with two employees. At MA through a notary or an agent with a power from a notary | Only through an agent everywhere. A person who lost the use of the hands then depends on somebody else | [[Branch-Orders]] |
| 51 | Do employees visit a customer who has no login and cannot come to a branch? | Yes, two of them. A notary can record everything, but at BE and FR no order | Only a notary or an agent helps. Somebody who trusts nobody then cannot use the money | [[Branch-Orders]] |
| 60 | One holder of a joint account dies or loses control. Does the other one still see the account online? | Yes at BE and FR, also while nobody may order. At MA a verified death closes the account, so the view ends with a last statement | No. The bank answers questions one by one, and the living holder learns of a debit later | [[Account-View]] |
| 42 | The last day for an answer of a customer is a Saturday, a Sunday or a holiday. May the customer still answer on the next business day? | Yes, at all three banks. The law says so at BE, and at MA for legal holidays. At FR it is a reading of a rule on court periods | At MA only after a legal holiday, and at FR only if a court asks for it. A customer whose bank is closed then has less time | [[Counting-Periods]] |
| 43 | A customer in the experiment holds part of the money as tokens and dies, is frozen or closes the account. Do the rules for ordinary money also reach the tokens? | Yes. They are locked together with the ordinary money and turned back before anything is paid out. Only one adult with an account alone can hold them. This rests on the reading that a token is still a deposit | All tokens are turned back at every such event. That is simpler, but a freeze may forbid it | [[Tokenised-Deposits]] |
| 46 | May a bank refuse a company for its own commercial reasons? | No. Every company that passes the checks gets an account | Yes, with a list of grounds. Refused companies then depend on the body that names a bank | [[Business-Account-Opening]] |
| 47 | Does BE ask the directors of a company whether they were convicted of fraud and similar offences? The law orders a refusal then | No. It uses only an official document that it has. The risk is an account against the law | Yes, with a statement or an extract. The bank then handles sensitive data, and whether it may is open | [[Business-Account-Opening]] |
| 48 | How does a bank at FR and MA count an owner who holds a company through another one? | In two ways, by multiplying and by following control. Whoever passes 25% in one of them counts | Only by multiplying. Somebody who controls the chain can then be missed. At BE the law asks for both | [[Business-Account-Opening]] |
| 49 | May BE end the account that the chamber asked it to open because it was not used for twelve months, or because the company has another one? | No | Yes, with two months' notice, as the law allows | [[Business-Account-Opening]] |
| 50 | What happens to the unused money of a Belgian company? The law on the public fund does not reach it | The bank keeps owing it and writes once a year | The bank ends the account with notice and keeps the money as owed | [[Business-Account-Opening]] |
| 56 | May a person who trades in their own name use a private account for the trade? | Yes. The bank asks about the trade and offers a business account | No. The bank asks the person to move the trade and otherwise ends the private account. A basic account cannot be ended for this | [[Sole-Trader-Accounts]] |
| 57 | Can a private account be turned into a business account? | No. The person opens a second one | Yes, with a new title. At FR older private money then lies on an account for the trade | [[Sole-Trader-Accounts]] |
| 58 | May the bank take what a sole trader owes it from their other account? | Never | At BE and MA with a clear clause and a notice. At FR the law keeps the two parts of the property apart | [[Sole-Trader-Accounts]] |
| 63 | How often does a bank look again at the data of a private person? | Every five years, and every year for a higher risk. The laws set no period today | Every year for everybody. Many people then get questions without a reason | [[Customer-Data]] |
| 64 | A private person does not answer a question about their data. Does the account go on? | Yes, unless compliance decides that a fact is missing without which the law forbids to go on | No, it is blocked after the last reminder. Somebody who overlooked a letter then cannot pay | [[Customer-Data]] |
| 65 | Does FR ask for a new identity document when the old one has expired, although nothing requires it? | Once, and the answer is voluntary | No. More people then come to a branch with an expired document | [[Customer-Data]] |
| 66 | A holder at MA has moved abroad. Do payments with people in Morocco wait until the bank knows which basis they have? | Yes, in both directions. The bank looks for the basis within five business days. If it finds none, only payments with a basis of their own run | No, they go on until that decision. A payment without a legal basis can then run | [[Customer-Data]] |
| 67 | How long does a bank keep the papers of a person whom it refused as a customer? | Five years at every bank. The laws read set no such period today, and an EU rule sets five from July 2027 | One year. The bank then has less to show if the person complains late | [[Personal-Data]] |
| 68 | Does MA give its customers what only the law at BE and FR gives: who looked at the file, and a file that a program can read? | Yes, the same at all banks | No. The software then needs two kinds of answers | [[Personal-Data]] |
| 69 | May a bank send advertising to its customers? | Only to those who agreed to it apart from the contract | Yes, until somebody says no. Some ways, such as an e-mail at MA, still need consent | [[Personal-Data]] |
| 100 | Does MA tell the CNDP and the customer of a leak as BE and FR must? | Yes, in the same cases and times. The law that was read does not ask for it, and a practice guide recommends it | Only inside the bank. A customer then learns of a danger later or never | [[Data-Leaks]] |
| 101 | Does a bank tell a customer also if the danger of a leak is small? | Only if the customer asks. The law asks for a message at a high danger, and many small messages hide the important one | Yes, always. Every customer knows of each mistake, and the bank writes more often | [[Data-Leaks]] |
| 102 | What does a bank do if it does not know after 24 hours whether data have left? | It acts as if they had, if one recorded fact speaks for it | It goes on checking for up to three days. The notice is then more often right and comes later | [[Data-Leaks]] |
| 114 | May a tip of a stranger alone stop money? | No. Compliance reads it within two hours, and the rules on alerts and suspicions decide | It holds the money until compliance has read it. More stolen money is caught, and anybody can lock an account with a lie | [[Outside-Requests]] |
| 115 | Does a payee who sends money back see the account number of the payer? | Yes, in the form that makes the payment | No. The payee waits for a request of the payer's bank | [[Outside-Requests]] |
| 116 | May payments go on if no official source of a freeze list can be reached for a day? | Yes, with the last version. Those to or from another country go on after a person has looked in another place for a new measure | They stop. No new name is missed, and many customers wait | [[Freeze-Lists]] |
| 117 | Does MA also compare names with the lists of the European Union? | No. No Moroccan text read makes them law, and BE and FR compare their side | Yes. A match is found before money leaves MA, and people are stopped whom no Moroccan law freezes | [[Freeze-Lists]] |

## Running the software

| No. | Question | Suggestion | If the answer is different | Where |
|---|---|---|---|---|
| 70 | May one person set up an empty bank alone? | Yes, until it opens. Other people then confirm every step | Two people from the first step. Nobody can test an installation alone | [[Bank-Installation]] |
| 71 | May two people named in advance step in if administrators are missing? | Yes, with an alert. They get no right to money or cases | No. If fewer than two administrators are left, nobody can change the bank any more | [[Bank-Installation]] |
| 72 | May an employee of the vendor see live data of a bank? | Only one case, for a limited time, after the bank allows it | Never. The bank then has to solve every case itself | [[Bank-Installation]] |
| 73 | May a bank need a service of the vendor to run, such as a licence check? | No | Yes. One fault at the vendor can then stop all three banks | [[Bank-Installation]] |
| 74 | Where does the first money in the lab come from? | One declared amount for each account at its start, with an equal entry called simulated funding | From sources such as cash or salaries, which need their own rules | [[Bank-Installation]] |
| 75 | Can a bank leave the lab, or end one service or its account at FR, with its money, customers and records handled by rules? A draft rule for MA would still need one case, because it ends the relationship with FR if FR cannot comply with the rules on payment data. | Not in the first version | Yes. Rules for its open payments, debts and evidence must be written first | [[Bank-Installation]], [[Moroccan-Exchange-Controls]] |
| 82 | After a restore a bank cannot explain what happened on some accounts. How long do they stay closed for debits? | Until it is explained. The last decision maker looks at each at a fixed interval. The customer may be without the money for a long time | The bank opens them after a fixed time and bears the loss if money leaves twice | [[Bank-Installation]] |
| 83 | Somebody steals the key of one bank or of a payment service and sends a false payment or result that a bank acts on. Who bears the loss? | The bank or service whose key was stolen, until its report arrives. After that the one that still accepts the key | Another split, agreed between the banks. Until it is decided the amount stays an open case | [[Bank-Keys]] |
| 84 | May the bank start a login by a registered letter and a confirmed telephone number? | Yes, only for a person who can use neither the branch, a visit nor an electronic identity. Whether the law at BE and FR accepts it is open | No. Such a person has no login and orders through an agent | [[First-Logins]] |
| 85 | Must a login that was activated at a distance wait before its first payment? | No, until the new EU rule of four hours applies | Yes, four hours already now. A thief has less time, and a new customer waits | [[First-Logins]] |
| 86 | May a customer of MA who opened at a distance look at the account online before the visit? | No. A login could be a means of payment that the model agreement excludes | Yes, to look only. Counsel should confirm it first | [[First-Logins]] |
| 87 | Does the bank give a small device to a person without a smartphone? | Yes, free of charge | No. The person orders at the branch only | [[First-Logins]] |
| 88 | Does a customer who asks learn that an authority asked for their data? | No. Everybody gets the same text that names no single case, unless the customer shows the paper of a tax office, a customs office, a social security body, a civil court or a bailiff | Yes, where no law keeps it secret. Customers of BE and FR then learn more, and silence shows a criminal inquiry | [[Authority-Questions]] |
| 89 | How long may a bank take if neither the request nor the law names a time? | Ten business days, and five for a criminal inquiry at FR | Another number. The law at FR asks for an answer as soon as possible in a criminal inquiry | [[Authority-Questions]] |

## Values

No law that was read sets these values, except where the row says so. Some follow a guideline or copy a similar rule. The table names the main ones. The notes hold the rest and say which ones are proposals. They can wait until the rules are up for approval.

| Subject | Proposed values |
|---|---|
| Held money | Saturday as no working day in the French 15 working days. Next working day and five working days for the first decision, three and ten for the last decision maker, and a review every ten. A one-off sum at FR two months or ten working days, see [[Account-Lifecycle]] |
| Open losses | Facts in five business days, decision in ten more, a question to another bank closed after 15, monthly review, management after a year, see [[Payment-Exceptions]] |
| International payments | Cut-off at 16:00, return in three business days, decision at MA on day 3 and at the latest on day 10, last decision maker after 15, 14 days for the payer to answer. The question repeated every five days follows a guideline. See [[Unfinished-Payments]] |
| Wrong account or amount | Refund by the next business day, escalation of an international payment after 15, information in five, see [[Wrong-Account-Payments]] |
| Stopped payments | 1,000 ms for the check of an instant order, end of the business day inside one bank, one, five and ten business days for a freeze on the wrong person, Saturday as no working day at FR and MA, see [[Stopped-Payments]] |
| Logins | One hour of block after five wrong attempts, two business days for the check of a block, seven days for changed contact data. The five attempts are the most that the law allows at BE and FR. See [[Lost-Logins]] |
| Mandates | Next business day to record a power, business day 5 for the last of several signatures, reminder 30 days before the last day, 30 days before the bank ends a power, 30 days without effect for a repeated notice, see [[Account-Mandates]] |
| Opening | Ten business days to decide at MA and for an ordinary account at BE. For a basic account at BE that is law. Six months for an unfinished request, twice ten business days to prove an identity, see [[Account-Opening]] |
| Companies | Six business days to decide at FR and ten at MA, an extract less than three months old, one look at the registers a year, ten business days for new papers, one business day to report a difference, warning on day 8 at BE, see [[Business-Account-Opening]] |
| Sole traders | The same times to decide, the same age of an extract and the same yearly look as for companies. Three monthly questions before the bank stops asking, one year for “EI” to leave the title after the trade ended, five business days for REVIEW when the whole business passes to somebody else, see [[Sole-Trader-Accounts]] |
| Customer data | A look begins six months before the five years or the one year end. Ten business days for an answer, three monthly reminders, ten business days for the decision after them, six months for a paper that an office still has to make. Two business days to check a fact that comes late. Twelve months after the end of a public office. At MA five business days for the basis after a move, and a new look every three months without one. The French 30, 60, 30 and 30 days for the tax residence also at BE and MA, see [[Customer-Data]] |
| Personal data | Two business days for the receipt of a request, ten business days to erase at BE and FR, five to tell the receivers of a correction, 90 days in which nothing is erased after an answer, one month to erase after a period and 90 days until an old backup is overwritten. 18 months for the record of looks, six months for calls that belong to nothing, see [[Personal-Data]] |
| Data leaks | 24 hours to find out whether there was a leak and 24 for the danger. The message within 12 hours or by the end of the next day. One business day before the stranger is asked again, two for an answer to a person, ten before the bank asks the police or an authority again. 24 hours for a firm that works for the bank, 20 hours to classify an incident, ten business days for the cause and five years for the record. MA follows the new directive of its supervisor before 5 May 2028 and acts as if it were on the secret list of vital bodies, see [[Data-Leaks]] |
| Requests from outsiders | Two hours until compliance has read a tip, five business days for an old statement or a confirmation on paper, 90 days for the check of a paper, business day 10 for an answer to an auditor, business day 5 for own data in somebody else's payment, one year for a tip that led to no check and five years for a confirmation, see [[Outside-Requests]] |
| Freeze lists | A look every 15 minutes, one hour to enter names from the text, 500 entries or one customer in a hundred as a strange file, 85 percent as the degree of likeness, 24 hours without a source before a decision, see [[Freeze-Lists]] |
| Ending | Ten business days for a confirmation or an answer, ten more than the notice needs for the delivery, and two months after a second message on new terms, see [[Ending-Accounts]] |
| Unused accounts | One month between closing and transfer at MA, one month each for the letter and the money at BE, see [[Dormant-Accounts]] |
| Questions from authorities | Ten business days without a time in the request or the law, and five in a French criminal inquiry, see [[Authority-Questions]] |
| Money after a closing | One month between the steps of the search, twelve months until an old instruction is asked again, three months after the notice at BE, six months if only one former holder answers, one business day to pay, see [[Former-Holder-Money]] |
| Information and branch | Statement by the fifth business day, five business days until a letter counts as delivered, texts kept for five years, order sent one minute after the signature, see [[Customer-Information]] and [[Branch-Orders]] |
| Keys | Twelve months for a key, seven days in which the old and the new one both count, alerts 30 and seven days before the end, 30 minutes to call back after a report and ten minutes for the answer to a link check, see [[Bank-Keys]] |
| Counting | “Days” alone are calendar days, and months end on the same number also at MA, where the contract must say so. After a death the heirs get the full period again, see [[Counting-Periods]] |

## Not in this list

- Choices that the owner has already made, see [[Decision-Log]]. Numbers 4 and 6 were answered on 30 December 2026 and are not used again.
- Approvals. None is waiting, see [[Decision-Log]].
- The settings of a run in [[Operational-Evidence]]. They are chosen when a run is planned.
- Legal questions. They stay with the researcher or with counsel, see [[Knowledge-Gaps]].
- Local choices that the text marks as cautious and that no note offers as a question. A reader who wants another result can ask for it at any time.
