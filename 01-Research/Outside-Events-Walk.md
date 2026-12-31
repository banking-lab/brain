# What others start or change

Walk for [[Product-Coverage]] · 2026-12-30. A reader who had not written the rules read the rules at commit `01509e1`. The instruction went further than step 1 of [[Product-Coverage-Review]] at that commit, which for events from outside asked only for what comes without notice. It also named announced changes and the parties under **Steps**. Its exact words were not kept, so nobody can repeat the walk word for word. No legal source was opened and nothing was executed. This note is a list of leads. It approves nothing and proposes no rule.

**Starting facts.** BE, FR and MA are open on Monday 1 March 2027. Each has a private customer and a small company. A payment from BE to FR has not settled, and one from MA to BE waits at FR. A new version of the scheme rules is announced for November.

**Steps.** For each party the reader first made a list from general knowledge of banks, then opened the nearest rule for every event. The order was: customer, former customer, heir, agent, another bank, a payment service, FR as correspondent, the vendor and the identity provider, authorities and courts, the lawmaker and the scheme, a payee who is no customer, a victim, a finder, and last what the bank changes itself. The walk stopped at the first arrival of each event and its nearest rule. Two events at once, amounts and approved cases were not followed.

**Result.** Drafts cover most events that concern one payment or one customer. They are weakest where somebody outside changes the ground on which the bank works.

## Events with something missing

| Party | Event | Nearest rule | What is missing | Goes to |
|---|---|---|---|---|
| Scheme, lawmaker, service or FR | Announces a new version, hours, limits, terms or a law with a date | **Across releases** in [[Message-Contracts]], CLR-07, CFG-01, INF-02 | Nobody has to receive it, judge it and act before its day. KEY-07 in [[Bank-Keys]], which came to main after the walk, asks for a rehearsal and a new check of the link once a new message version is taken over | `outside-changes`, drafted in [[Outside-Changes]] |
| Vendor or a stranger | Reports a fault or a security hole in the running release | SYS-02, SYS-06 | Who receives it, how soon it is judged, how earlier bookings are checked | `fault-notice`, drafted in [[System-Faults]] |
| The bank | Finds one mistake that hit many customers | INF-10 | It covers wrong texts and not wrong bookings | `fault-notice`, drafted in [[System-Faults]] |
| Service or authority | Stops one bank for a time | CFG-02, SYS-02 | Who decides, how the last day of a return is met, how the stop ends. KEY-05 and KEY-06 in [[Bank-Keys]], which came to main after the walk, answer this for a stolen key only | `sudden-stop` and `bank-stopped-for-a-time`, now [[Failed-Banks]] and [[Stopped-For-A-Time]] |
| FR as correspondent | Ends the account of BE or MA | [[Moroccan-Exchange-Controls]] | Open payments, returns and the balance | `account-at-fr-ends`, drafted in [[Account-At-FR-Ends]] |
| Vendor | Ends the support of a release | **Vendor** in [[Bank-Installation]] | No last day for a release without support | `fault-notice`, drafted in [[System-Faults]] |
| Another bank | Asks for money back because of fraud | EXC-06, SUS-03 | Whether the request itself has to be judged as a sign of crime | `outside-requests`, now [[Outside-Requests]] |
| Victim or stranger | Says that a customer holds stolen money | CPL-01, SUS-03, SUS-05 | Who takes a tip that is no complaint, and what the writer is told | `outside-requests`, now [[Outside-Requests]] |
| Payee | Wants to give back money unasked | SCT-12, INF-05 | The payee can order a new payment, and the first payer is told of it as of any other. Nothing links it to the old payment or says how the payee learns the number to pay to | `outside-requests`, now [[Outside-Requests]] |
| Payee who is no customer | Asks where the money is | CPL-01, INF-09 | Who answers. The rules only say what may not be told | `outside-requests`, now [[Outside-Requests]] |
| Customer or former customer | Asks for an old statement or a confirmation of the balance | INF-01, INF-09, VEW-01 | No time for the answer and no form for a third party. [[Personal-Data]], which came to main after the walk, now gives a person their own statements | `outside-requests`, now [[Outside-Requests]] |
| Somebody else | Returns a statement that they have opened | INF-09 | It covers a letter that comes back and not one that was read | `data-leak`, drafted in [[Data-Leaks]] |
| Customer | Pledges or assigns the balance | [[Joint-Account-Claims]] | Only joint accounts name it | Named as excluded on the map |
| The bank | Withdraws a product, closes a branch or must lower a limit soon | INF-02, CFG-04 | What follows for customers without a login, and any way faster than two months | `product-end` |

Questions from an authority, a customer's own data and the keys of a bank had open drafts of their own on that day and were left out.

## Set aside as too remote

The reader also met a lawsuit against the bank, the end of the vendor, the theft of all records at the identity provider, the press, a merger of two banks, a change of currency and claims for interest between banks. No rule was looked for in detail. The reader judged that a teaching lab gains little from them.

A planned inspection by an authority was not walked. The Evals project named it. It goes to `bank-people` with the access for an auditor.

## Events that a draft covers

The walk followed these to their nearest rule and wrote down no ID. The rules in the table were looked up later on the same day by the same reader, at commit `434cd45`. They show the nearest rule then and do not prove which one the walk had found. Rules of AUQ, CHG, DLK, FIX, KEY and PDA came after the walk. Except for PDA-08 they are named only as additions. For a star the walk had read only the row of the rule. The reader has now read the whole sections. *Row only* means that on the second look only the row of the rule was read. Whether its section covers the event was not checked again, so these lines are leads.

| Party | Event | Nearest rule | Found on the second look |
|---|---|---|---|
| Customer | Withdraws an order | SCT-01, SCT-02, UNF-07 | Row only |
| Customer | Asks for money back | SCT-15, SCT-16, EXC-04 to EXC-06, WAP-04, WAP-06 | Row only |
| Customer | Denies a payment\* | EXC-09, with EXC-07, EXC-10 and EXC-11 | Nothing beyond the points that the note names |
| Customer | Reports a lost login | LGN-01, LGN-03, LGN-06 | Row only |
| Customer | Complains | CPL-01, CPL-02, CPL-06 | Row only |
| Customer | Refuses new terms | INF-02, ACC-19, END-02 | Nothing |
| Customer | Has a new name or moves\* | DAT-04, DAT-05, DAT-07, LGN-07 | Both rules speak of a holder. Nothing says what follows when an agent or a director has a new name. Goes to `partly-named-journeys` |
| Customer | Has a new director\* | MND-05, MND-07, MND-08 | Nothing for the change itself |
| Former customer | Gets money later\* | ACC-26, FHM-01 to FHM-04, SCT-06, ACC-07, UNF-05 | Nothing |
| Heir | A death is reported, rightly or wrongly | ACC-15 to ACC-17, ACC-20 | Row only |
| Heir | Asks for a share or for information\* | ACC-18 for the money. PDA-08 for the question | PDA-08 came after the walk. At its commit the question had no rule, so the walk was wrong to call it covered |
| Agent | Resigns, dies or acts after the end | MND-03, MND-04, CFG-06 | Row only |
| Another bank or a service | Sends a payment, a return or an inquiry | SCT-05, SCT-06, SCT-12, SCT-17, SCT-19, INS-12, COR-03, COR-06, EXC-01, MSG-05 | Row only |
| Another bank or a service | Sends an unreadable or repeated message | MSG-09, COR-04 | Row only |
| Another bank or a service | Switches a product off, misses a window or refuses | CFG-02, CFG-04, CLR-05, CLR-07, SCT-04, SCT-07, INS-06, REC-04 | Row only |
| Another bank or a service | Sends a late or conflicting result | INS-08, INS-11, SCT-18, UNF-06, REC-07 | Row only |
| FR as correspondent | Gives no answer | REC-03, UNF-03, COR-05 | Row only |
| FR as correspondent | Sends no statement or a different one\* | DAY-02, DAY-06, OWN-04, BKS-02 | For a difference nothing said that the bank asks FR. DAY-06 says it now |
| FR as correspondent | Asks for missing data | MAD-06, MAD-14 | Nothing |
| Supplier | Brings a new release, visits the live data, or an identity provider fails | SYS-04, SYS-06, SYS-07, SYS-10 | Row only |
| Authority | Attaches, freezes or opposes, or a freeze was a mistake | ACC-08, ACC-09, ACC-25, ACC-27, SUS-01, SUS-10, SUS-11 | Row only. The gaps G015 to G017 are known |
| Authority | Orders an account\* | OPN-07, BUS-07, TRD-04 | Nothing |
| Mediator | Sends a file | CPL-07, END-05 | Row only |
| Lawmaker | Adds a holiday late, or changes an exchange rule at MA while a payment waits | DAY-05, PER-02, MAD-07, CFG-04. Later also CHG-04 | Nothing |
| Finder | Brings a login or a letter | LGN-01, FLG-04, INF-09. Later also DLK-01 | Nothing for a login. Row only for a letter |
| Person whose name was used | Reports it | OPN-11, FLG-07 | Row only |
| The bank | Changes terms, closes for a time or ends an account | INF-02, SYS-02, SYS-03, END-01, END-02, END-04, ACC-13, ACC-19 | Row only |

## Limits

The instruction and the first list were not kept. The reader had been told the parties and knew many rules from earlier work. A rule in other words may have been missed. Most case notes were not opened.
