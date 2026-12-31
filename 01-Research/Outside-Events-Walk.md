# What others start or change

Walk for [[Product-Coverage]] · 2026-12-30. A reader who had not written the rules followed step 1 of [[Product-Coverage-Review]] at commit `01509e1`. No legal source was opened and nothing was executed. This note is a list of leads. It approves nothing and proposes no rule.

**Starting facts.** BE, FR and MA are open on Monday 1 March 2027. Each has a private customer and a small company. A payment from BE to FR has not settled, and one from MA to BE waits at FR. A new version of the scheme rules is announced for November.

**Steps.** For each party the reader first made a list from general knowledge of banks, then opened the nearest rule for every event. The order was: customer, former customer, heir, agent, another bank, a payment service, FR as correspondent, the vendor and the identity provider, authorities and courts, the lawmaker and the scheme, a payee who is no customer, a victim, a finder, and last what the bank changes itself. The walk stopped at the first arrival of each event and its nearest rule. Two events at once, amounts and approved cases were not followed.

**Result.** Drafts cover most events that concern one payment or one customer. They are weakest where somebody outside changes the ground on which the bank works.

## Events with something missing

| Party | Event | Nearest rule | What is missing | Goes to |
|---|---|---|---|---|
| Scheme, lawmaker, service or FR | Announces a new version, hours, limits, terms or a law with a date | **Across releases** in [[Message-Contracts]], CLR-07, CFG-01, INF-02 | Nobody has to receive it, judge it and act before its day. KEY-07 in [[Bank-Keys]], which came to main after the walk, asks for a rehearsal and a new check of the link once a new message version is taken over | `outside-changes` |
| Vendor or a stranger | Reports a fault or a security hole in the running release | SYS-02, SYS-06 | Who receives it, how soon it is judged, how earlier bookings are checked | `fault-notice` |
| The bank | Finds one mistake that hit many customers | INF-10 | It covers wrong texts and not wrong bookings | `fault-notice` |
| Service or authority | Stops one bank for a time | CFG-02, SYS-02 | Who decides, how the last day of a return is met, how the stop ends. KEY-05 and KEY-06 in [[Bank-Keys]], which came to main after the walk, answer this for a stolen key only | `sudden-stop` |
| FR as correspondent | Ends the account of BE or MA | [[Moroccan-Exchange-Controls]] | Open payments, returns and the balance | `account-at-fr-ends` |
| Vendor | Ends the support of a release | **Vendor** in [[Bank-Installation]] | No last day for a release without support | `fault-notice` |
| Another bank | Asks for money back because of fraud | EXC-06, SUS-03 | Whether the request itself has to be judged as a sign of crime | `outside-requests`, now [[Outside-Requests]] |
| Victim or stranger | Says that a customer holds stolen money | CPL-01, SUS-03, SUS-05 | Who takes a tip that is no complaint, and what the writer is told | `outside-requests`, now [[Outside-Requests]] |
| Payee | Wants to give back money unasked | SCT-12, INF-05 | The payee can order a new payment, and the first payer is told of it as of any other. Nothing links it to the old payment or says how the payee learns the number to pay to | `outside-requests`, now [[Outside-Requests]] |
| Payee who is no customer | Asks where the money is | CPL-01, INF-09 | Who answers. The rules only say what may not be told | `outside-requests`, now [[Outside-Requests]] |
| Customer or former customer | Asks for an old statement or a confirmation of the balance | INF-01, INF-09, VEW-01 | No time for the answer and no form for a third party. [[Personal-Data]], which came to main after the walk, now gives a person their own statements | `outside-requests`, now [[Outside-Requests]] |
| Somebody else | Returns a statement that they have opened | INF-09 | It covers a letter that comes back and not one that was read | `data-leak` |
| Customer | Pledges or assigns the balance | [[Joint-Account-Claims]] | Only joint accounts name it | Named as excluded on the map |
| The bank | Withdraws a product, closes a branch or must lower a limit soon | INF-02, CFG-04 | What follows for customers without a login, and any way faster than two months | `product-end` |

Questions from an authority, a customer's own data and the keys of a bank had open drafts of their own on that day and were left out.

## Set aside as too remote

The reader also met a lawsuit against the bank, the end of the vendor, the theft of all records at the identity provider, the press, a merger of two banks, a change of currency and claims for interest between banks. No rule was looked for in detail. The reader judged that a teaching lab gains little from them.

A planned inspection by an authority was not walked. The Evals project named it. It goes to `bank-people` with the access for an auditor.

## Events that a draft covers

These were followed to their nearest rule and nothing was found missing. A point marked with a star was judged from the row of the rule and not from the whole section.

- *Customers.* A withdrawal of an order, money asked back, a denied payment\*, a lost login, a complaint, new terms refused, a new name or a move\*, a new director\*.
- *Former customers, heirs and agents.* Money that arrives later\*, a death reported rightly or wrongly, a share or a question of an heir\*, an agent who resigns, dies or acts after the end.
- *Other banks and services.* A payment, a return, an inquiry, an unreadable or repeated message, a product switched off, a missed window, a refusal, a late or conflicting result.
- *FR as correspondent.* No answer, a missing or different statement\*, a question about missing data.
- *Suppliers.* A new release, a visit to the live data, an identity provider that fails or is replaced.
- *Authorities and lawmakers.* An attachment, a freeze or an opposition apart from the known gaps G015 to G017, a freeze that was a mistake, an account given on their order\*, a file from the mediator, a holiday added late, a new Moroccan exchange rule while a payment waits.
- *Finders and people whose name was misused.* A found login or letter, a report by the person whose name was used.
- *The bank itself.* New terms, a closure for a time, the end of an account.

## Limits

The reader wrote down no copy of the first list, had been told the parties and knew many rules from earlier work. A rule in other words may have been missed. Most case notes were not opened.
