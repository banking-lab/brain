# Customer risk

Draft for owner review · 2026-12-31 · Apply the shared evidence and failure rules in [[Business-Specifications]].

The law asks a bank for two things that no other note covers. It judges how likely it is that a customer uses the account for crime money or terrorism. It also looks at the payments of a customer over time, because ten small payments can show what none of them shows alone. This note says how BE, FR and MA do both. Sources and limits are in [[Customer-Risk-Evidence]]. Public cases are in [[Customer-Risk-Cases]].

**Which rule comes first.** [[Payment-Checks]] decides about an ordinary payment between BE and FR, and [[Stopped-Payments]] about every other payment that is stopped or money that is held back. A name on a freeze list follows [[Freeze-Lists]] and the same two notes. This note raises an alert and sets a risk level. It ends no account and makes no money unavailable. In one case, point 4 of **Signs in several payments**, it hands an order to those two notes before the sending, and the order can then be late or refused. The first release does not use it. The risk of another bank as a customer is outside, and so is the risk that a customer does not pay a debt.

**Words**

- The *level* of a customer is **ordinary** or **higher**. It speaks only of crime money and terrorism, and says nothing about guilt. No third, lower level exists, because no bank here uses the lighter checks that the laws allow.
- A *mark* is the answer, ordinary or higher, for one of four sides of a customer.
- The *expected use* is what the bank knows about the money that should come and go.
- A *sign* is a pattern in **Signs in several payments**. It leads to an *alert*, which is a question and no finding. *Suspicion*, *unit* and *compliance* mean what [[Payment-Checks]] says.
- *Others* are all people and companies except the holder. A movement between two accounts of the same holder at the same bank, a return, a refund and a correction by the bank are not counted in any sign. Nor is the money that a payee gives back after a request of the payer's bank, at either end. The payment that brought it goes on counting. A credit that the bank made by mistake stops counting when the bank has recorded the mistake.

| Rule | Condition | Decision |
|---|---|---|
| RSK-01 | A bank wants to open, or something changes for the whole bank | Write or renew **The bank's own list** before the first customer or the new product. |
| RSK-02 | A person or a company asks for an account | Set the level before the account opens, as **The level at the start** says. |
| RSK-03 | An account opens, or a holder explains a change | Record **The expected use**. |
| RSK-04 | A customer has a level | It changes only what **What the level changes** lists. |
| RSK-05 | A new fact, a look at the data or a report touches the level | Follow **Changing the level**. |
| RSK-06 | An account has moved money, or an order was refused | Look at the payments together every day, as **Signs in several payments** says. |
| RSK-07 | A sign has raised an alert | Follow **From alert to result**. |
| RSK-08 | The daily look did not run, ran on incomplete data or gets new values | Follow **Watching the watch**. |
| RSK-09 | Somebody wants to see or use a level, a sign or an alert | Follow **Who may see it**. |

## The bank's own list

1. *What it holds.* The head of compliance writes down which risks the bank meets on four sides: its customers, its products, the ways in which customers reach it, and the countries of the money. For each side it names the facts of **Facts that count** that occur here.
2. *Who decides.* Management approves it in writing. BE and MA must do that. At FR it is a local choice.
3. *When.* Before the bank opens, every year, before a new product or a new way to reach the bank starts, and when a national report on these risks changes a fact. If the list is missing, the bank does not open and the new product does not start.
4. *Morocco.* MA sends the result of its yearly analysis to Bank Al-Maghrib. The lab only records it as due.
5. *What follows.* If a fact is added or removed, the bank sets the level of every customer whom it touches anew within 30 days. This holds also for customers who were there before. An overdue one is an alert to the head of compliance and changes nothing for the customer.

## The level at the start

1. *Facts.* The bank uses what it collects under [[Account-Opening]], [[Business-Account-Opening]], [[Sole-Trader-Accounts]] and [[Association-Accounts]]. It asks nothing more for the level alone, unless a mark is higher.
2. *Marks.* The software proposes a mark for each side from the recorded facts and shows which fact led to it. The sides are customer, product, way in, and country.
3. *Level.* One fact of the first table makes the level higher by itself. Otherwise the level is higher if at least two sides are marked higher. One side alone leaves it ordinary, unless a person in compliance records why this one fact weighs so much.
4. *A person decides.* If the software proposes ordinary and nobody has a doubt, the level counts with the opening. A proposal of higher goes to compliance, which confirms or changes it with a reason. A machine alone never decides on it.
5. *No answer yet.* The level never delays an opening. If compliance has not decided when the account opens, higher counts for now, and compliance decides by the end of the next business day. An approval that the law asks for still comes first, as point 8 says.
6. *Never a refusal.* The level is no ground to refuse, to end or to limit an account. Only point 3 of **Opening or refusing** in [[Account-Opening]] is, with its own record by two people.
7. *Several people.* Each holder has a level. A joint account is watched with the highest of them. For a company the owners and the people who run it count as facts of the company. An agent's own facts count for the account that they use.
8. *Approval for a listed country.* It is needed if a customer of BE or FR lives or is established in a country on their list, and at BE also if the expected use names money to or from such a country, because the Belgian law covers every relation that involves one. The people whom **Prominent public office** in [[Account-Opening]] names decide before the opening whether the relation begins. The laws ask for it (S520 Art 38, S335 R. 561‑20‑4). The bank first asks for the origin of the money and the wealth. The approval may be withheld only for the risk in point 3 of **Opening or refusing** there, with its record. If it is still missing at the time limit, point 2 there applies. If FR is named by the Banque de France, **When another body names the bank** there says what follows. If the fact comes later, for example with a move, point 4 of **What a look covers** in [[Customer-Data]] holds in the same way: a decision within ten business days after the answer, an account that works meanwhile, and what follows if they decide against it. For a company the same times count. MA needs no such approval. There the higher level and its care are enough.

### Facts that count

**Higher by itself**

| Fact | BE | FR | MA |
|---|---|---|---|
| Prominent public office, also of a close relative or associate, as long as [[Customer-Data]] counts it | Law | Law | Law. Also a company in which such a person has a share |
| The customer lives or is established in a country on the list of the European Commission of countries with a high risk | Law | Law, also for the countries that the FATF names as obstructing | - |
| The expected use names money to or from such a country | Law | Law for each such payment, local choice for the level | Law for each payment of a person who lives in a country of high risk, local choice for the level |
| Money or people linked to a country on the Belgian list of countries with little or no tax | Law | - | - |
| The customer comes from a country for which the FATF asks for more care | - | - | Law |
| A foreigner who does not live in Morocco | - | - | Law |
| A company in an offshore zone | - | - | Law |
| A body without profit | - | - | Law of 2017. The list of November 2026 no longer names it, see [[Association-Accounts]] |
| A trust or a similar structure. The lab has none | Local choice | Local choice | Law |
| The national report on these risks names this kind of customer | Local choice | Local choice | Law, if the list of November 2026 is in force |
| The bank has reported a suspicion about the customer | Local choice, until RSK-05 ends it | The same | The same |

**Counts together with others**

| Side | Facts |
|---|---|
| Customer | The money comes mainly from a trade in which much is paid in cash, from public contracts or from goods whose value is hard to judge. A company younger than one year or without an activity that the bank can see. Owners whose chain passes through more than one country without a reason that the bank understands. Answers that contradict each other. The address is that of another person or changes often |
| Product | Payments to or from another country are the main purpose of the account. An agent alone uses a private person's account. The account collects money from many people |
| Way in | The account was opened at a distance without a visit |
| Country | Owners or main partners of the customer live in a country of the first table, or the customer lives far from the bank with no reason that it understands |

**Never counts.** Nationality or place of birth alone, asylum, origin, religion, opinions, language, health, a disability, a helper, little money, debts, a complaint, a question about own data, a tip that nobody has confirmed, and what the bank earns or loses with the customer. The Moroccan facts *foreigner who does not live in Morocco* and *comes from a country* stand in the law of Morocco. Only MA uses them, and only for the level.

All three laws also ask for more care with each payment linked to such a country. The lab has no payment to one.

## The expected use

1. *What.* For each account: from whom money usually comes, such as an employer or buyers, about how much comes in and goes out in a month, the largest single amount that the holder foresees, the countries, and known single events such as the sale of a house. Rounded figures are enough.
2. *How.* The bank asks at the opening together with the purpose. For a company it starts from the expected kinds of payment that [[Business-Account-Opening]] already asks for and adds the amounts. A holder who cannot say gets the value of a comparable group that the bank has set, marked as such. This is no reason to refuse.
3. *Later.* The bank adds what it learns from the holder and from **From alert to result**. A steady new pattern that compliance has understood becomes expected. A pattern that nobody has explained never becomes expected by time alone.
4. *What it is not.* It is no limit. A payment outside it is allowed and is carried out like any other.

## What the level changes

| Subject | Ordinary | Higher |
|---|---|---|
| Look at the data of a private person, DAT-01 | Every five years | Every year |
| Amount *A* for the signs, private person | €10,000 or MAD 100,000 | €3,000 or MAD 30,000 |
| Amount *A* for a company, a trader or an association | A quarter of the expected month, but at least the amount for a private person | A tenth of the expected month, but at least the amount for a private person |
| Origin of the money and, where the law asks, of the wealth | Asked when a sign or an order gives a reason | Asked once when the level becomes higher, in neutral words. Not asked if the reason is a report to the unit, because the question could warn |
| Permission | None | For a public office **Prominent public office** in [[Account-Opening]], and for a listed country point 8 above. For others none |
| *In and out* before the sending | Only while the account is in its first 90 days | Always. The order can then be late, and an instant order refused |
| Order of the alerts | After the others | First |
| Report to management | Only numbers | Every month a list of these customers with the kind and amount of their payments |

1. *What it never changes.* Price, the right to an account and the products stay the same. Apart from *In and out* above, every payment is carried out as fast as for anybody. Each order is still judged by itself.
2. *Money still moves.* Neither a higher level nor an open alert makes money unavailable.
3. *After a report.* A report to the unit raises the level, and a private person becomes yearly. A first question that comes much earlier than usual could warn. Compliance therefore decides how this look is done. It uses what the bank already has, and asks nothing before the day on which the look would have been due without the report, unless it records why a question gives nothing away.
4. *No answer about the origin.* Silence follows DAT-07 for a private person and points 3 and 4 of **Later changes** in [[Business-Account-Opening]] for a company. The account works meanwhile.

## Changing the level

1. *What starts it.* A look under DAT-01, a new fact of the tables, a changed owner or purpose, the result of an alert, a report to the unit, the end of a public office, or a change of the bank's own list.
2. *Up.* If a fact of the first table is recorded, higher counts at once for now, and compliance confirms or takes it back by the end of the next business day. For other facts one person in compliance decides. A report to the unit makes the level higher on the same day.
3. *Down.* Two people in compliance decide and record why. They cannot lower it while a fact of the first table holds, while an alert is open or within twelve months after a report to the unit. After the twelve months they look at what is known now, because a report proves nothing against the customer.
4. *Never by time or by a machine.* No level falls because a period ends. The yearly look asks each time whether it still fits.
5. *From then on.* A change works for the next orders and the next daily look. It changes no payment that has been decided. If the level rises, the bank also looks back at the last 90 days with the values for higher.
6. *Record.* Old and new level, the facts, who decided, when and why. An undecided proposal that is overdue is an alert to the head of compliance.

## Signs in several payments

The bank looks once a day, after its books for the day are closed. It covers every account and all payments, whatever the level. *Days* here are calendar days that end with that day. *A* is the amount in **What the level changes**. BE and FR count in euros and MA in dirhams.

| Sign | When it shows |
|---|---|
| Split | In seven days at least four payments, each below *A*, go to or come from the same person and make *A* or more together. Payments to people whom this account paid for the first time in these seven days count as one person |
| In and out | At least half of *A* came in within two days from sources that the expected use does not name, and at least 80% of it went to others by the end of the second day after |
| More than expected | In 30 days the money that came in, or went out, is more than twice the expected month, and exceeds it by at least half of *A*. At the higher level one and a half times is enough |
| Sudden money | An account in its first 90 days, or one without a payment for twelve months, gets at least half of *A* within seven days from sources that the expected use does not name |
| Many strangers | In seven days at least ten others who never paid this account before pay it, and the expected use does not foresee that |
| Many to one | In seven days at least three customers of this bank pay the same account elsewhere or here for the first time, each at least a twentieth of the *A* for a private person at the ordinary level, and together at least that *A* |
| Smaller again | After a refusal because of a sign of crime money or a suspicion, or a question about the purpose, the payer orders smaller amounts to the same person within seven days |

1. *Attempts count.* The laws also speak of attempts. An order therefore counts in *Split* although it was withdrawn, or refused because of a sign of crime money, a suspicion, a question about its purpose or a lack of money. An order that was refused for any other reason does not count, for example because the way was closed, the number was wrong or a limit was reached. If the customer orders the same amount to the same person again after a withdrawal or for lack of money, only the last order counts. Every payment that was sent counts. *Smaller again* names its own refusals.
2. *Several accounts.* All accounts that a person holds alone at the bank are taken together. A joint account is looked at by itself and also shown with each holder.
3. *People see things too.* Staff who notice something odd that no sign covers send it to compliance the same day, and it counts as an alert. The same holds for a tip that **A tip** in [[Outside-Requests]] sends on.
4. *Before the sending.* An order raises the same question before it is sent if it would complete *In and out* on an account in its first 90 days or with the higher level. Then it shows a sign of crime money, and CHK-05 or SUS-04 decides about this one order. An ordinary order waits for that decision. An instant one is refused if it is not cleared within its short time, also if it is honest, and the customer can order again. All other signs are found after the day. Money can then already be gone.
5. *Explained once.* If compliance has cleared a pattern with a reason, the same pattern to the same person raises no new alert for as long as the reason fits, at most twelve months. A recorded request to give money back can explain why it came. A request because of fraud never does so by itself, because it can also show that the account passes on stolen money.
6. *Values are not public in a real bank.* They are open here because the lab is made up. The value that a sign compares with is recorded with each alert.

## From alert to result

1. *One case.* A new alert about a customer joins the case that is still open for this customer. The time of the new alert counts for the new payments. *Many to one* is one case that names each customer, and each of them is judged on their own facts.
2. *First look.* A person in compliance looks by the end of the next business day and decides on two things. Is there a suspicion on what is known now? If so, point 6 applies at once. If not, do the recorded facts explain the pattern? Then the case closes as a false alarm with a short reason. This is the time that CHK-12 sets for credited money that shows a sign, so a sign that rests on such money never gives more. If nobody has decided in time, an incident opens, and a second person decides on the following business day, also as CHK-12 says. No machine closes a case.
3. *Closer look.* If there is no suspicion yet and no explanation, the case stays open. The decision of point 2 stands for the money, and what is learned later can change it at any moment. Compliance gathers the payments, the expected use, the origin and destination of the money, the purpose and who benefits. It first uses what the bank has. It then asks the customer, who has ten business days. The words are those that the bank uses for any check, as **What people are told** in [[Stopped-Payments]] says.
4. *When not to ask.* If the question could warn the customer, compliance leaves it out and records why.
5. *What counts as an explanation.* A paper or a fact that fits the payments. The customer's word alone is not enough for an amount of *A* or more. A paper that shows only from which account money came does not show why it was paid.
6. *Result.* In writing, with the payments, the facts and the reason, at the latest 20 business days after the alert.
   - *Explained.* The case closes and the expected use is renewed if needed.
   - *Not explained.* Compliance decides whether it suspects, or has reasonable grounds to suspect, a crime. At FR a doubt that remains after this look is a suspicion. At BE and MA that is the starting point too, as a local choice.
   - *Suspicion.* SUS-03 applies at once, on the day on which it arises and without waiting for the 20 days. One report names all the payments together. For money still on the account, each credit that the report names counts as one in point 4 of **Money that arrives** in [[Stopped-Payments]], together at most what is left of them.
7. *Silence.* No answer is no suspicion by itself. After the ten days compliance decides on what it has. If a needed fact is missing too, DAT-07 applies beside this.
8. *The account works all the time.* Orders are judged one by one. An order that is sent before the result stays sent.
9. *Late.* A first look or a result that is overdue is an incident. The head of compliance and the last decision maker see the number and the age of open cases every day on which one is overdue. Lateness closes no case.
10. *Conflict.* A person who is close to the customer takes no part (STF-05 in [[Bank-People]]).

## Watching the watch

1. *Did it see everything?* After each daily look the bank compares the number and the sum of the payments it read with the books, and the number of accounts with the list of accounts. If they differ, or the look did not run, operations are alerted, and the look runs again before the next one. The days that it missed are looked at too. Payments go on meanwhile.
2. *Nothing found is no proof.* A day without a single alert at a bank that usually has some is itself checked.
3. *New values.* One person in compliance proposes and another approves. The new values are first tried with made-up payments that hold each sign and ones that hold none. SYS-02 then brings them in as a new version. The last 30 days are looked at again with them. An alert keeps the version that raised it.
4. *Sample.* Each month a person in compliance who did not set the values looks at 20 payments, chosen at random, that raised nothing. A missed pattern leads to a case and to a look at the values.
5. *Check from inside.* The internal auditor checks once a year whether levels, cases and samples were made as this note says (STF-06 in [[Bank-People]]).

## Who may see it

1. *Where it is kept.* Level, marks, signs, alerts and results are in the control file of [[Personal-Data]]. They stay as long as that note says.
2. *Who sees them.* Compliance, the internal auditor during a check and an inspector of the supervisor. The management list goes to management alone. An operator or a clerk sees only that a look at the data is due or that a question is open, as for any customer.
3. *The customer.* The bank does not say that a level is higher or that an alert exists, and nobody hints at it. Questions and letters use the same words for all. The answer to a request for own data ends with the sentences of **What the bank does not show** in [[Personal-Data]]. From 10 July 2027 an EU rule lets customers of BE and FR ask for an explanation of some decisions that rest on a machine, and dispute them. Whether that reaches a level that a person has set needs REVIEW before that day.
4. *No other use.* Not for prices, credit, advertising or a reference. No other bank and no other customer learns it. An authority gets it only through [[Authority-Questions]].

## Choices for the owner

| Choice | Suggestion | Alternative |
|---|---|---|
| Levels | Two, ordinary and higher | Three, with a lower one. It saves work for harmless accounts, but each bank must then prove why a customer is harmless, and MA may not use it with a suspicion |
| When several payments are looked at | After the day, and before the sending only for *In and out* on new accounts and at the higher level | Always after the day. No payment is then stopped for a pattern, and stolen money that passes through a new account is gone before anybody looks. EU guidelines ask a bank that can do so to check before a payment too, from 1 January 2028 |

The amounts, periods and shares are proposals. No law that was read sets them, apart from the yearly and five-year looks that an EU rule brings in July 2027.

## When to look again

The guidelines of the EU authority on watching customers apply from 1 January 2028, and those on facts of risk are a draft open for comments until 19 March 2027. Regulation (EU) 2024/1624 applies from 10 July 2027. Look again at each of these dates, when the Moroccan circular of November 2026 is confirmed as in force, and if the lab adds cash, cards or credit.
