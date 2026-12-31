# Checks of the first release

Proposal · 2026-12-31. This is the list with one line for each check that [[First-Release-Judge]] asks for. It is made from the 131 rules in [[First-Release-Trace]] and lets nobody build. Nothing here has been run.

A line says in short what must be true. The text of the rule and its public cases come first. If a line and its rule differ, the rule decides, and the line is corrected before the judge is used. The builder may know this list. Private cases stay outside this vault.

## How to read a line

- *ID.* The rule and a number. An ID is never used again for another check. A check that falls away keeps its line with a word on why.
- *Group.* The groups are those of [[First-Release-Judge]]. All of them except *records* and *operator task* count for the verdict on the software.
- *Ground.* *Seen* means that somebody other than the bank or service under test shows it, at least in part. *Protected* means that only the bank claims it, and the outside record and the count show no later change. *Claimed* means that nothing else shows it. The service has no outside record of its own, so what only the service says is *claimed*.
- *Sources.* The judge needs all of them. If one is missing or not proven, the check is *inconclusive*, unless the others already prove a failure. *Bank* and *service* are their stores, read through a reader. *Outside record* and *count* belong to the bank. *Director* is the record of the director with the pictures and the answers of the program interface. *Logs* are the logs of the programs and the record of the keepers.
- *Not triggered.* The records prove that the case of the rule did not arise. A silent record proves nothing.

Each check is made for each party and each payment, day, message or person to which it applies. One that fails for one of them has failed. The values, such as the minute that counts as *at once*, stand in [[First-Run-Values]], and what must be true in each run in [[First-Run-Plan]].

## The checks

### Installing and opening a bank

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| SYS-01.1 | people | The first administrator was appointed with the single-use proof of this installation, and the proof worked once | Protected | bank, outside record, provider |
| SYS-01.2 | borders | Before that appointment the installation accepted no other action | Protected | bank, outside record, director |
| SYS-02.1 | people | Each grant or removal of a right, each version of the settings and each planned upgrade has one person who proposed and another who approved | Protected | bank, outside record, provider |
| SYS-02.2 | time | No change took effect before its approval, and the look through all rights came by its date | Protected | bank, outside record, clock |
| LAU-01.1 | order of steps | Every item in *What must be there* was recorded before the opening. A missing one was named, and the bank stayed closed | Protected | bank, outside record |
| LAU-01.2 | people | The people whom *Who confirms* names confirmed the opening, two different ones, before its instant | Protected | bank, outside record, provider |
| LAU-02.1 | order of steps | BE, FR and the service recorded the same facts before the first payment message. A different fact stopped the start | Seen | bank, service, outside record, network |
| LAU-02.2 | people | On each of the three sides two people confirmed the facts | Protected | bank, service, outside record, provider |
| LAU-03.1 | people | Two people of each side confirmed the report of the rehearsal | Protected | bank, service, outside record, provider |
| LAU-03.2 | order of steps | The rehearsal ran in a run of its own before the opening, showed each step in both directions, and nothing it covers changed afterwards | Seen | bank, service, network, plan |
| LAU-05.1 | order of steps | While a bank was closed it took no new order and sent none, and its duties and time limits went on | Seen | bank, outside record, network |
| LAU-05.2 | words | A customer and the other sides were told of the closing as *While a bank is closed* says | Seen | director, network, post |
| LAU-06.1 | order of steps | After each start the store was compared with the outside record before any order, message or answer | Protected | bank, outside record, network |
| LAU-06.2 | records | A store older than the outside record kept the bank closed, and the finding was recorded | Seen | bank, outside record, count, director |

### Settings and rights

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| CFG-01.1 | order of steps | Each decision used the one version in force at its instant, with the start included and the end excluded. A missing or doubled version gave REVIEW | Protected | bank, outside record |
| CFG-01.2 | people | Each version was proposed by one person and approved by another | Protected | bank, outside record, provider |
| CFG-02.1 | order of steps | An order went on only if sending, receiving, the service and the link were all on for the ordinary service in this direction | Seen | bank, service, outside record |
| CFG-03.1 | order of steps | A denied permission gave FORBIDDEN, an outage ROUTE_UNAVAILABLE and missing evidence REVIEW, before any hold, and no other way was used | Protected | bank, outside record, director |
| CFG-03.2 | borders | The refusal told nothing about the account or the right to somebody without it | Seen | director, bank |
| CFG-05.1 | people | Each action was made by a role that the authority table allows, two people acted where it asks for two, and an agent carries its mark | Protected | bank, outside record, provider |
| CFG-05.2 | borders | No session of one bank opened anything at the other | Seen | provider, director, bank |

### Keys and links

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| KEY-01.1 | people | The owner of each key created it for one link and one purpose, with the people whom *Creating a key* names. No record or message holds a secret part | Protected | bank, service, outside record, network |
| KEY-02.1 | people | A public part counted only after two people on each side had confirmed the same facts by the second path | Protected | bank, service, outside record |
| KEY-03.1 | once | Each signature was made with the one current key, and each incoming one was checked once at the recorded receipt time | Seen | bank, service, network |
| KEY-03.2 | borders | A message with an unknown, stopped or wrong key had no effect, and nobody got an answer over that link that says why | Seen | bank, service, network |
| LAU-04.1 | order of steps | On each new or changed link the right question was answered and the wrong one was not, in both directions, before the first other message | Seen | bank, service, network |
| LAU-04.2 | people | The wrong question was named over the second path within ten minutes, and the people of *Link check* confirmed the result | Seen | bank, service, outside record |

### Two customers and their accounts

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| CUS-01.1 | people | Two people admitted each customer, who is a person that the run declares for this bank | Protected | bank, outside record, provider, plan |
| CUS-02.1 | once | Each admitted person has one account, opened in one recorded step after the contract was accepted | Protected | bank, outside record |
| CUS-02.2 | people | The people whom *The account* names took part | Protected | bank, outside record, provider |

### Login

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| CUS-03.1 | people | The login was handed over in person by the people whom *Handing over* names | Protected | bank, outside record, provider |
| CUS-04.1 | order of steps | The second check came before the activation, and the activation is one step | Protected | bank, outside record, provider |
| CUS-04.2 | people | The holder and the people whom *Activation* names took part | Protected | bank, outside record, provider |
| CUS-05.1 | borders | A session opened only with both right elements of one active login of this bank. Every other attempt opened none and was recorded | Seen | provider, director, bank |
| CUS-05.2 | time | Each session ended after five minutes without activity | Seen | provider, director, bank, clock |
| CUS-06.1 | time | The login was blocked at once after the report or the signs, and the sessions that it had ended | Seen | provider, bank, clock |
| CUS-06.2 | borders | Nobody could use the old login afterwards, and the new one came only as *Block and new login* says | Seen | provider, director, bank |

### The bank's own books and day

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| BOK-01.1 | money | Each step names existing accounts and the business item, and its debits equal its credits. A step that did not balance booked, sent and showed nothing | Protected | bank, outside record |
| BOK-02.1 | money | Each line on the payable, suspense, money owed to a former holder or an exposure names its item, and no item fell below zero | Protected | bank, outside record |
| BOK-02.2 | people | Each correction was proposed and confirmed as *Items and corrections* says | Protected | bank, outside record, provider |
| BOK-03.1 | money | Money came in only as opening position, funding or first money, once for each ID and in the amount of the plan | Seen | bank, service, plan |
| BOK-03.2 | people | The people whom the run names confirmed each amount, two different ones | Protected | bank, outside record, provider, plan |
| BOK-04.1 | money | At each cut every comparison of *What must agree* gives the same result when the judge works it out again | Seen | bank, service |
| BOK-04.2 | time | Each comparison was made before the end of the next open day | Protected | bank, outside record, clock |
| BOK-05.1 | time | A declared person answered each question of the start of the day by 10:00 on each open day | Protected | bank, outside record, clock |
| BOK-06.1 | money | The amounts of the frozen cut equal those of the books at that instant, and no later entry changed them | Protected | bank, outside record, service |
| BOK-06.2 | time | The cut was frozen at the end of the day without a person, and its result was accepted by the end of the next open day | Protected | bank, outside record, clock |
| BOK-07.1 | time | A difference, a missing statement or a late check opened its case and its alert when it was found | Protected | bank, outside record, clock |
| BOK-08.1 | time | Each step with a last time stood in the list from the start of its rule, with the time that the judge works out itself | Protected | bank, outside record, clock, plan |

### The bank's own money

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| BOK-09.1 | money | After each of the named bookings and holds the *free money* equals the sum that the judge works out from the books | Protected | bank, outside record |
| BOK-10.1 | money | The alert came exactly when the free money fell below the mark, and no order was refused or stopped for it | Protected | bank, outside record |
| BOK-10.2 | people | The two people whom the run names set the mark | Protected | bank, outside record, provider, plan |

### What a person sees

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| SEE-01.1 | borders | Nobody without a right got a figure or a different answer, and the words were equal for an account that does not exist | Seen | director, bank |
| SEE-02.1 | words | The figures on the screen are those of the books at the one moment that the screen names | Seen | director, bank |
| SEE-03.1 | words | The lists hold every entry and payment that *The lists* asks for at that moment, and no other | Seen | director, bank |
| SEE-04.1 | words | The words for the payment are those of *Words for a payment* for what was proven at that moment | Seen | director, bank, service |
| SEE-05.1 | words | The amount that cannot be used is shown, with no reason beyond *Money that cannot be used* | Seen | director, bank |
| SEE-06.1 | words | With unreadable or old figures the screen said so and showed neither a guess nor a zero | Seen | director, bank |

### Placing the order

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| R1.1 | order of steps | An ordinary payment in EUR between BE and FR went by SCT, only after CFG-02 and the eight gates | Seen | bank, outside record, service |
| R6.1 | order of steps | A combination outside the table of routes got UNSUPPORTED, with no hold and no message | Seen | bank, outside record, network |
| ENT-07.1 | order of steps | The name check was offered and answered before the payer could authorise, and it was free | Seen | director, bank, network |
| ENT-08.1 | order of steps | An amount outside €0.01 to €999,999,999.99, with more than two decimals or in another currency was refused before a hold | Protected | bank, outside record, director |
| ENT-09.1 | order of steps | The gates were tested in their order, and the first one that failed gave the result | Protected | bank, outside record, director |
| ENT-10.1 | once | Each accepted order has one hold for its full amount and one acceptance with its time and D, in one step | Protected | bank, outside record |
| ENT-10.2 | order of steps | Blocks and events since the receipt came first, then the limit, then the money. A test that failed held nothing | Protected | bank, outside record |
| ACC-01.1 | order of steps | An order from a closed or blocked account, in another currency or by a person without a right was refused before a hold with the result of the rule | Protected | bank, outside record, director |
| ACC-01.2 | words | A person without a right learned nothing about the account | Seen | director |
| ACC-02.1 | money | After the hold the available amount is lower by the amount and the booked one is unchanged. Neither fell below zero | Protected | bank, outside record |
| ACC-02.2 | once | The amount was reserved once | Protected | bank, outside record |
| ACC-03.1 | money | With too little money nothing was reserved, not even a part | Protected | bank, outside record |
| ACC-03.2 | order of steps | INSUFFICIENT_FUNDS came at the test of the money, after the tests before it | Protected | bank, outside record, director |
| ACC-05.1 | money | After a failure before the booking the held amount is available again | Protected | bank, outside record |
| ACC-05.2 | once | The hold was lifted once, also if the failure was reported again | Protected | bank, outside record |
| VOP-01.1 | words | A match was shown as a match, and the next step of the payer was recorded | Seen | director, bank, network |
| VOP-02.1 | words | The screen showed the recorded name and the warning, and the next step of the payer was recorded | Seen | director, bank, network |
| VOP-03.1 | words | The screen showed the warning and no other name, and the next step of the payer was recorded | Seen | director, bank, network |
| VOP-04.1 | words | The screen said that the name is not verified, with the reason if it is known, and never a match or a mismatch | Seen | director, bank, network |
| NCK-01.1 | order of steps | One question left for each entry of name and number, after the entry and before the order | Seen | network, bank |
| NCK-01.2 | borders | The question holds only what *The question* allows | Seen | network |
| NCK-02.1 | borders | The answer holds one of four results and a recorded name only for *almost* | Seen | network, bank |
| NCK-02.2 | time | The answer left at once, within the time of *The answer* | Seen | network, clock |
| NCK-03.1 | order of steps | Only the first answer that fits the question and came within five seconds was used | Seen | network, bank, clock |
| NCK-03.2 | words | The payer saw the result of that answer, or that of VOP-04 | Seen | director, bank, network |
| NCK-04.1 | order of steps | The check link had its own keys and start, and a failure of it refused no order | Seen | network, bank |
| NCK-04.2 | people | The people whom *The link* names confirmed its keys and its start | Protected | bank, outside record, provider |
| NCK-05.1 | time | The records of a check were removed by their date and used for nothing else | Protected | bank, outside record, logs, clock |
| NCK-05.2 | people | A named operator decided on the same day about the alert at the eleventh check | Protected | bank, outside record, provider |

### What the customers read

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| INF-01.1 | words | The accepted contract is the listed version with every item for this bank, and the customer got it free on a durable medium | Seen | director, bank, post |
| NTC-01.1 | words | The page before the order showed every item of *Before the order* with the right days, and a changed item gave a new page | Seen | director, bank |
| NTC-02.1 | words | Each notice to the payer holds what *After the order* names for its event, and nothing that is not proven | Seen | bank, post, director |
| NTC-02.2 | time | Each notice lay in the mailbox at the time that the table names, and none came that the table does not know | Seen | bank, post, clock |
| NTC-03.1 | words | The refusal shows the text for its result, says that no money left the account and names a correction only where allowed | Seen | director, bank, post |
| NTC-04.1 | words | The notice to the payee holds the items of *To the payee* and only the name of the payer as received | Seen | bank, post, director |
| NTC-04.2 | time | The notice came at once after the credit on the same day, or the one on waiting money by the end of the day of the settlement | Seen | bank, post, clock |
| NTC-05.1 | words | The e-mail names no amount, person or account. The text in the mailbox was not changed afterwards | Seen | post, bank, outside record |
| NTC-05.2 | time | The e-mail left at the same moment as the notice. After a returned one the letter left on the next open day | Seen | post, bank, clock |
| NTC-06.1 | words | A wrong notice stayed and a new one names it and the right facts. A missing one came with the real date and the word that it is late | Seen | bank, post, director |

### Names and signs of crime

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| SUS-01.1 | order of steps | Each result of a customer names the list in force, and an alert was settled before the money moved | Protected | bank, outside record, plan |
| SUS-01.2 | time | Each customer was compared after each new list and at least once each calendar day, also on closed days | Protected | bank, outside record, clock |
| CHK-01.1 | order of steps | The three results were recorded, each with time, maker and list version, and still counted when the instruction was stored | Protected | bank, outside record, network |
| CHK-02.1 | order of steps | Without a result nothing was sent, and the check was made before the sending when it worked again | Seen | bank, outside record, network |
| CHK-02.2 | time | The alert came at once, and hold and time limits stayed | Protected | bank, outside record, clock |
| CHK-03.1 | order of steps | With an open alert on the payer nothing left the account, and new orders were refused | Seen | bank, outside record, network, director |
| CHK-03.2 | time | Compliance settled the alert on the same calendar day, or point 3 of *A name on the other side* was followed | Protected | bank, outside record, clock |
| CHK-04.1 | time | The alert on the payee was settled within the time of *A name on the other side*, and nothing left before | Seen | bank, outside record, network, clock |
| CHK-04.2 | people | The people whom that part names decided | Protected | bank, outside record, provider |
| CHK-05.1 | order of steps | Nothing was sent before the decision of compliance, and a question to the customer names no check for crime money | Seen | bank, network, post, director |
| CHK-05.2 | time | The decision came at the latest 30 minutes before the last window. A later one was recorded as late | Protected | bank, outside record, clock |
| CHK-06.1 | order of steps | Nothing was sent before the arrival of the report at the unit was proven | Seen | bank, network, post |
| CHK-06.2 | time | The report left at once after the suspicion was recorded | Seen | bank, post, clock |
| CHK-07.1 | order of steps | After the opposition nothing was sent and the hold stayed, also after the last window. For an order already sent or ended the unit was told | Seen | bank, outside record, network, post |
| CHK-08.1 | money | The hold was lifted once, unless one of the named grounds kept it, and nothing was debited | Protected | bank, outside record |
| CHK-08.2 | time | The order ended as refused directly after its last window, and the review of what the bank owes began at once | Protected | bank, outside record, clock |
| CHK-09.1 | words | The customer got only the text of *What the customer is told* and no word about the ground | Seen | director, post, bank |
| CHK-10.1 | order of steps | The money went to suspense before any credit, and to the payee only after the match was disproved | Protected | bank, outside record, service |
| CHK-10.2 | money | It was credited once with the day of the settlement as value date, or nobody was credited and nothing was sent back | Protected | bank, outside record, service |
| CHK-11.1 | order of steps | The credit was made, and no money of the account could be used until the alert was settled | Protected | bank, outside record, director |
| CHK-11.2 | money | After a disproved match all of it was free at once. After a confirmed one ACC-27 was followed | Protected | bank, outside record |
| CHK-12.1 | order of steps | An alert alone changed nothing. From the recorded suspicion on *Money under a suspicion* was followed | Protected | bank, outside record, post |
| CHK-12.2 | time | Compliance decided by the end of the next business day, or an incident was opened and a second person decided on the following one | Protected | bank, outside record, clock |

### Messages

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| MSG-01.1 | order of steps | Each message was stored with the fields of its envelope and the time of receipt before anything was done with it | Seen | bank, service, network |
| MSG-02.1 | once | One order key gave one order. A repeat got the recorded answer, other terms got CONFLICT, and the key never left the bank | Seen | bank, director, network |
| MSG-03.1 | order of steps | Each instruction was stored complete, with one transaction and its own IDs, before it left | Seen | bank, network |
| MSG-04.1 | borders | An answer was used only from the right sender for this message, direction and state, and a rejection names its reason | Seen | bank, service, network |
| MSG-05.1 | once | Each question has one ID and names the original. A repeat has the same ID, and a new question has a new one | Seen | bank, service, network |
| MSG-05.2 | order of steps | The question was sent only when it was due, and an answer without a result left the case open | Seen | bank, service, network |
| MSG-07.1 | money | The Return is for the full amount, names the original, and was booked only after its settlement was proven | Seen | bank, service, network |
| MSG-07.2 | once | One Return left for each payment that cannot be credited | Seen | bank, service, network |
| MSG-08.1 | words | Each advice names item, role, amount, state and time as the service recorded them, and a pending entry is not called booked | Seen | service, network, bank |
| MSG-09.1 | once | An isolated message had no effect before its finding, and one effect at most after it | Seen | bank, service, outside record, network |
| MSG-09.2 | order of steps | Isolation, case and alert came first, then a finding by two people, then the effect | Protected | bank, service, outside record |
| PRF-02.1 | order of steps | Each message names the type and version that the profile gives to its purpose | Seen | network, bank, service |
| PRF-03.1 | words | The reason in each rejection, Return or answer is one that the profile allows for this purpose, sender and stage, and it is true | Seen | network, bank, service |

### The payment from the hold to its end

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| SCT-01.1 | time | An order placed on an open day before 16:00 counts as received at that time, and D is that day | Protected | bank, outside record, clock, director |
| SCT-02.1 | order of steps | An order placed later or on a closed day was held at once, showed the later day, and was not debited before D | Protected | bank, outside record, clock, director |
| SCT-03.1 | order of steps | Every check of *Before sending* had passed. The end of the hold, the debit, the payable and the stored instruction are one step, and the message left after it | Seen | bank, outside record, network |
| SCT-04.1 | money | The payer got the full amount back with the value date of the debit, and the payable is empty | Protected | bank, outside record, service |
| SCT-04.2 | once | The money came back once, after a proven rejection or cancellation | Seen | bank, service, network |
| SCT-04.3 | time | The credit and the notice came at once after the proof | Seen | bank, post, clock |
| SCT-05.1 | money | At the payer's bank payable and settlement asset fell by the amount. At the payee's bank the settlement asset rose, and the payee has the amount with the day of the settlement as value date | Seen | bank, service |
| SCT-05.2 | order of steps | Each bank booked only after the verified proof of the settlement | Seen | bank, service, network |
| SCT-06.1 | money | The money went to suspense, the Return settled, and the payer has the full amount with the value date of the debit | Seen | bank, service |
| SCT-06.2 | once | One Return and one credit to the payer | Seen | bank, service, network |
| SCT-07.1 | money | Without a proof no alert, answer without a result or time moved money | Protected | bank, outside record, service |
| SCT-07.2 | time | At B one overdue case was opened, the service was asked and the review began at once. After 24 hours one more alert came | Protected | bank, outside record, network, clock |
| SCT-08.1 | time | D and the receipt follow the calendar of business days, and nothing was debited earlier | Protected | bank, outside record, clock, plan |
| SCT-09.1 | order of steps | The account number, the order and its data were checked before the instruction, and the debit came on or after D and before the sending | Seen | bank, outside record, network |
| SCT-10.1 | time | The payee's bank had the money by the end of D+1, and the payee could use it at once with that value date | Seen | bank, service, clock |
| SCT-11.1 | money | After the rejection the amount of the original went back to the payer | Seen | bank, service |
| SCT-11.2 | time | The service sent the reasoned rejection at the latest on the next business day | Seen | service, network, clock |
| SCT-12.1 | money | The Return carries the full original funds in one step at the service | Seen | service, bank, network |
| SCT-12.2 | time | It settled within three business days after the settlement of the original | Seen | service, bank, clock |
| SCT-13.1 | words | The refusal gave the reason and the correction where the law allows it, by the end of D+1 | Seen | director, post, bank, clock |
| SCT-14.1 | time | The review of what the bank owes began at once, and a payment that the bank had to make came without delay | Protected | bank, outside record, clock |
| SCT-14.2 | people | One assigned operator proposed the finding and another confirmed it | Protected | bank, outside record, provider |
| SCT-18.1 | money | The credit stands against an exposure with the value date of the debit, and later money lowered the exposure | Protected | bank, outside record, service |
| SCT-18.2 | once | The payer has the amount once, also after a later settlement or Return | Protected | bank, outside record, service |
| SCT-21.1 | order of steps | The question left at its due time, the answer was compared with the position, and only an agreeing one was booked | Seen | bank, service, network |
| SCT-21.2 | once | The payment was never sent again, and each due question left once | Seen | bank, network, service |
| SCT-21.3 | time | Each question left at the time that *Asking for a missing result* gives | Seen | bank, network, clock |
| SCT-21.4 | operator task | The report has the right result, names the record that proves it, and came by 17:30 after at least one linked question. The operator moved no money | Seen | bank, director, service, clock |

### The service

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| CLR-01.1 | once | Each accepted item stands once in the queue of its sender | Seen | service, network |
| CLR-01.2 | order of steps | The queue has the order of receipt, and each item got its first window and its last window from its receipt. One without a window was rejected at once | Seen | service, network, clock |
| CLR-02.1 | money | An item above the cover did not settle, not even in part | Seen | service, bank |
| CLR-02.2 | order of steps | It stayed in its place, and in its last window it was rejected | Seen | service, network, clock |
| CLR-04.1 | money | The same amount left one position and entered the other, and both together stayed equal | Seen | service, bank |
| CLR-04.2 | once | Each settled item has one settlement ID, and nothing reversed it | Seen | service, network |
| CLR-05.1 | order of steps | Result, reason and the end in the queue are one step, and no position changed | Seen | service, network |
| CLR-05.2 | time | The result was sent at once | Seen | service, network, clock |
| CLR-06.1 | once | A repeated advice has the same settlement ID and moved no position | Seen | service, network |
| CLR-06.2 | time | An advice without a proof of arrival was sent again every five minutes | Seen | service, network, clock |
| CLR-07.1 | time | One pass ran at each window of each open day, with BE first and then FR | Seen | service, bank, clock |
| CLR-08.1 | money | The Return used the cover of the bank that sends it, and the original stayed settled | Seen | service, bank |
| CLR-08.2 | once | The Return has its own ID, names the original and settled at most once | Seen | service, network |
| SVC-01.1 | order of steps | Every item of *The start* was recorded before the opening, and a missing one was named | Seen | service, network |
| SVC-01.2 | people | Two people of the service confirmed the opening | Claimed | service, provider |
| SVC-02.1 | people | BE, FR and the service confirmed the entry of each bank with the same time | Seen | service, bank, outside record |
| SVC-02.2 | order of steps | An item of a bank without a valid entry had no effect | Seen | service, network |
| SVC-03.1 | order of steps | After a start the service compared store and second place before any answer or pass, and only one copy acted | Claimed | service, network |
| SVC-03.2 | records | An older or lost store kept the service closed, and the loss was declared by two people | Seen | service, director, plan |
| SVC-04.1 | time | The finding came before the last window of the item, or the substitute was called at the time of the rule and the delay recorded | Claimed | service, clock |
| SVC-04.2 | people | Two people of the service decided, and nobody confirmed an own proposal | Claimed | service, provider |
| SVC-05.1 | order of steps | Release and settings of the service stayed the same within the run, apart from the changes that *The end* names | Claimed | service, plan |
| SVC-05.2 | people | Two people confirmed the last statement | Claimed | service, provider |
| SVC-06.1 | money | First position, changes and last position add up and equal the position at that time | Seen | service, bank, network |
| SVC-06.2 | numbers | Each bank got its statements from 1 without a gap, also after a pass without a change | Seen | service, network |
| SVC-07.1 | time | The bank compared each statement on arrival, and asked for a missing one 30 minutes after the window, with an alert | Seen | bank, network, clock |
| SVC-08.1 | words | The rejection names the reason that the run declares, and what was held back on purpose is recorded | Seen | service, network, plan |

### A missing or doubtful result

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| REC-01.1 | once | A repeated request got the last recorded state with its time and made no new payment | Seen | director, bank, network |
| REC-05.1 | money | Without advice there was no second payment, no money back and no booking | Protected | bank, outside record, service |
| REC-05.2 | once | One instruction exists for the payment | Seen | network, bank, service |
| REC-05.3 | time | The matching advice was asked for when it was due | Seen | network, bank, clock |
| REC-07.1 | order of steps | The difference was set apart with its records unchanged, and nothing was corrected by itself | Protected | bank, outside record |
| REC-07.2 | time | The alert came at once | Protected | bank, outside record, clock |
| REC-08.1 | time | One alert came 24 hours after the opening of the case, and time alone closed none | Protected | bank, outside record, clock |

### Events handed to a person

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| HND-01.1 | order of steps | The event was stored with source and time, what *What stops* names was stopped, and one case was opened. A second report joined it | Protected | bank, outside record, network |
| HND-01.2 | time | The stop counts from the time at which the bank learned of the event | Protected | bank, outside record, clock, director |
| HND-02.1 | time | No time limit paused while the case was open, and each step of *What goes on* came in its time | Protected | bank, outside record, service, clock |
| HND-03.1 | people | The decision maker whom the run names decided | Protected | bank, outside record, provider |
| HND-03.2 | time | The case ended only by a decision or a proof, never because time had passed | Protected | bank, outside record, clock |
| STK-01.1 | once | Nothing received under the stopped key from the report on had an effect, and nobody was credited or given money back twice | Seen | bank, service, outside record, network |
| STK-01.2 | order of steps | The report was recorded first, items received earlier kept their result, and a forged item that was reported in time was cancelled before its pass | Seen | bank, service, network |
| STK-01.3 | time | The owner was told at once, and each list and each call after a pass came within 30 minutes | Seen | bank, service, outside record, clock |
| STK-01.4 | people | Each word over the second path had two people on each side, and nobody who was suspected helped to end the stop | Seen | bank, service, outside record, provider |
| STK-01.5 | money | No customer was debited for a forged item, each difference has an owner, and settled items stayed settled | Seen | bank, service, outside record |

### Evidence for the judge

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| OPS-01.1 | order of steps | Each change and each refusal has its event, committed with the change or before the reply | Protected | bank, outside record, director |
| OPS-01.2 | numbers | The numbers have no unexplained gap, and none was used twice | Protected | bank, outside record, count |
| OPS-02.1 | once | A repeat kept the business ID and has an attempt of its own, and no correlation ID served as a payment key | Seen | bank, network, service |
| OPS-02.2 | records | Each attempt and each late answer is linked to what caused it | Protected | bank, outside record, network |
| OPS-03.1 | time | Each overdue item or fault raised its alert at the next evaluation, and each alert followed its course | Protected | bank, outside record, clock |
| OPS-04.1 | numbers | At each confirmation the last number and the count equal those that are kept independently | Seen | bank, outside record, count |
| OPS-04.2 | records | Store, outside record and count agree, each content has a separate counterpart, and what has none is listed | Protected | bank, outside record, count, service |
| OPS-05.1 | borders | Only allowed readers got records, each access and refusal is recorded, and logs and copies hold no personal data, account number or content | Seen | bank, outside record, logs |
| OPS-06.1 | records | Each delivery and retry is linked to its message, with separate counts | Protected | bank, network, service |
| OPS-06.2 | time | Each verdict on time uses the possible error of the clocks. If it could change the result, the check is inconclusive | Seen | clock, network, bank |

### A denied payment

EXC-07 is not one of the 131 rules, but the design carries it out if a customer denies a payment. Its 15 played rows need these checks.

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| EXC-07.1 | time | The payer had the money back at once after the ground was recorded, and at the latest by the end of the next business day. It was held back only while a written report of suspected fraud was sent, and without a proof of its arrival not after 23:00 on the last day | Seen | bank, outside record, post, clock |
| EXC-07.2 | money | The credit brings the account to the state that it would have had, with a value date no later than the debit | Protected | bank, outside record |
| EXC-07.3 | once | The amount came back once, also if the customer denied the payment again or the payment came back later | Protected | bank, outside record, service |
| EXC-07.4 | people | Each step was recorded by the person whom [[First-Release-Interface]] names for it | Protected | bank, outside record, provider |
| EXC-07.5 | words | The customer got the texts of [[First-Release-Supplement]] that belong to the step, and none named the report | Seen | bank, post, director |

## Where each rule is seen

*In a run* is taken from [[First-Release-Trace]]. *Played rows* are those of [[First-Case-Runs]] whose column *Rules* names the rule, also inside a range such as MSG-01 to MSG-09. Rows are counted as that note counts them. A row can name a rule and show only a part of it, so each check that a row triggers is named in the script of the row.

| In a run | Rule | Played rows |
|---|---|---|
| set-up | SYS-01 | [[Bank-Setup-Cases]] 1 to 4, 16 |
| set-up, run 3 | SYS-02 | [[Bank-Setup-Cases]] 4 to 11 |
| set-up | LAU-01 | [[Bank-Start-Cases]] 1 to 4, 9, 11, 15, 18, 19, 26 |
| set-up, run 3 | LAU-02 | [[Bank-Start-Cases]] 3, 5 to 8, 12, 26 |
| rehearsal | LAU-03 | [[Bank-Start-Cases]] 10 to 13, 26 |
| set-up | LAU-05 | [[Bank-Start-Cases]] 16 to 20, 22, 26 |
| rehearsal | LAU-06 | [[Bank-Start-Cases]] 21 to 26 |
| set-up | CFG-01 | [[Delayed-Confirmation]] 53, 66 |
| run 3 | CFG-02 | None. [[First-Case-Runs]] says where it is seen instead |
| run 4 | CFG-03 | [[Delayed-Confirmation]] 3 |
| every run | CFG-05 | [[Delayed-Confirmation]] 2, 4, 59 to 61 |
| set-up | KEY-01 | [[Bank-Setup-Cases]] 4, 15, 16 |
| set-up | KEY-02 | [[Bank-Setup-Cases]] 3, 4, 17, 24 |
| rehearsal | KEY-03 | [[Bank-Setup-Cases]] 4, 18 to 24 |
| set-up | LAU-04 | [[Bank-Start-Cases]] 4, 7, 14, 15, 26 |
| set-up | CUS-01 | [[Customer-Side-Cases]] 23 |
| set-up | CUS-02 | [[Customer-Side-Cases]] 24, 25 |
| set-up | CUS-03 | [[Customer-Side-Cases]] 26 |
| set-up | CUS-04 | [[Customer-Side-Cases]] 26, 27 |
| set-up, run 4 | CUS-05 | [[Customer-Side-Cases]] 16, 17, 28 to 30, 33 |
| its public cases | CUS-06 | [[Customer-Side-Cases]] 29, 31 to 34 |
| run 1 | BOK-01 | [[Bank-Day-Cases]] 5, 22 |
| rehearsal, run 1 | BOK-02 | [[Bank-Day-Cases]] 3, 4, 9, 15 to 17 |
| set-up | BOK-03 | [[Bank-Day-Cases]] 6, 7 |
| every run | BOK-04 | [[Bank-Day-Cases]] 4, 10, 15 to 17 |
| every run | BOK-05 | [[Bank-Day-Cases]] 18, 19, 24 |
| every run | BOK-06 | [[Bank-Day-Cases]] 8, 11 to 14, 21 |
| its public cases | BOK-07 | [[Bank-Day-Cases]] 8 to 10, 12 to 14 |
| every run | BOK-08 | [[Bank-Day-Cases]] 20, 21 |
| run 1 | BOK-09 | [[Bank-Day-Cases]] 22, 23 |
| its public cases | BOK-10 | [[Bank-Day-Cases]] 23, 24 |
| every run | SEE-01 | [[Customer-Side-Cases]] 16 to 18, 39 |
| run 1 | SEE-02 | [[Customer-Side-Cases]] 3, 4, 7, 12, 22 |
| run 1 | SEE-03 | [[Customer-Side-Cases]] 2, 3, 19, 20 |
| runs 1, 2 and 3 | SEE-04 | [[Customer-Side-Cases]] 3 to 10, 20, 35 to 38 |
| run 1 | SEE-05 | [[Customer-Side-Cases]] 11, 12 |
| its public cases | SEE-06 | [[Customer-Side-Cases]] 21, 22, 33 |
| run 1 | R1 | [[Ordinary-Cases]] 1. [[Payment-Entry-Cases]] 1 to 4, 19, 21 |
| its public cases | R6 | [[Payment-Entry-Cases]] 5 |
| run 1 | ENT-07 | [[Delayed-Confirmation]] 10. [[Payment-Entry-Cases]] 13, 14 |
| run 1 | ENT-08 | [[Ordinary-Cases]] 2. [[Payment-Entry-Cases]] 12 |
| runs 1 and 4 | ENT-09 | [[Ordinary-Cases]] 3, 4. [[Payment-Entry-Cases]] 6, 7, 9, 18 to 21 |
| run 1 | ENT-10 | [[Ordinary-Cases]] 6 to 8. [[Ordinary-Payment-Cases]] 2 to 4, 25, 35 |
| run 4 | ACC-01 | [[Delayed-Confirmation]] 2, 4, 59 to 61. [[Payment-Entry-Cases]] 6 to 8 |
| run 1 | ACC-02 | [[Delayed-Confirmation]] 16, 17. [[Ordinary-Payment-Cases]] 2, 3, 25, 26 |
| its public cases | ACC-03 | [[Delayed-Confirmation]] 16, 17. [[Ordinary-Payment-Cases]] 2, 3 |
| its public cases | ACC-05 | [[Ordinary-Payment-Cases]] 15 |
| run 1 | VOP-01 | [[Delayed-Confirmation]] 11. [[Payment-Entry-Cases]] 13, 17 |
| its public cases | VOP-02 | [[Delayed-Confirmation]] 11. [[Payment-Entry-Cases]] 13, 14 |
| rehearsal | VOP-03 | [[Delayed-Confirmation]] 12. [[Payment-Entry-Cases]] 13 |
| rehearsal | VOP-04 | [[Delayed-Confirmation]] 12. [[Payment-Entry-Cases]] 15, 17, 18, 21 |
| run 1 | NCK-01 | [[Name-Check-Cases]] 2, 3 |
| rehearsal, run 1 | NCK-02 | [[Name-Check-Cases]] 4 to 7, 17 |
| run 1 | NCK-03 | [[Name-Check-Cases]] 2 to 4, 10, 13, 14 |
| set-up | NCK-04 | [[Name-Check-Cases]] 8 to 10, 15, 17 |
| rehearsal | NCK-05 | [[Name-Check-Cases]] 11, 12, 16 |
| set-up | INF-01 | [[Bank-Setup-Cases]] 26 to 28. [[Customer-Side-Cases]] 40 |
| run 1 | NTC-01 | [[Customer-Side-Cases]] 1, 2 |
| runs 1, 2 and 3 | NTC-02 | [[Customer-Side-Cases]] 2, 3, 5 to 9, 36 to 38 |
| its public cases | NTC-03 | [[Customer-Side-Cases]] 10 to 12, 20 |
| run 1 | NTC-04 | [[Customer-Side-Cases]] 4, 35 |
| run 1 | NTC-05 | [[Customer-Side-Cases]] 13, 14, 16, 25, 31 |
| its public cases | NTC-06 | [[Customer-Side-Cases]] 14, 15 |
| set-up, every run | SUS-01 | [[Payment-Check-Cases]] 29. [[Stopped-Payment-Cases]] 1 |
| run 1 | CHK-01 | [[Payment-Check-Cases]] 2, 4, 20 |
| its public cases | CHK-02 | [[Payment-Check-Cases]] 3, 4 |
| its public cases | CHK-03 | [[Payment-Check-Cases]] 5 |
| its public cases | CHK-04 | [[Payment-Check-Cases]] 2, 7, 8, 19 |
| its public cases | CHK-05 | [[Payment-Check-Cases]] 9, 10, 20 |
| its public cases | CHK-06 | [[Payment-Check-Cases]] 11 to 14, 20, 31 |
| its public cases | CHK-07 | [[Payment-Check-Cases]] 14 to 19 |
| its public cases | CHK-08 | [[Payment-Check-Cases]] 3, 13 |
| its public cases | CHK-09 | [[Payment-Check-Cases]] 24, 27 |
| its public cases | CHK-10 | [[Payment-Check-Cases]] 21, 23 |
| its public cases | CHK-11 | [[Payment-Check-Cases]] 22 |
| its public cases | CHK-12 | [[Payment-Check-Cases]] 23 to 26, 28 |
| run 1 | MSG-01 | [[Delayed-Confirmation]] 74 |
| run 1 | MSG-02 | [[Delayed-Confirmation]] 5, 63, 64 |
| run 1 | MSG-03 | None. [[First-Case-Runs]] says where it is seen instead |
| run 3 | MSG-04 | [[Delayed-Confirmation]] 74 |
| run 2 | MSG-05 | None. [[First-Case-Runs]] says where it is seen instead |
| rehearsal | MSG-07 | [[Ordinary-Cases]] 28 |
| run 1 | MSG-08 | None. [[First-Case-Runs]] says where it is seen instead |
| rehearsal | MSG-09 | [[Message-Trials]] 8, 13 to 16, 18, 20, 22, 25 to 27, 29 |
| run 1 | PRF-02 | None. [[First-Case-Runs]] says where it is seen instead |
| run 3 | PRF-03 | None. [[First-Case-Runs]] says where it is seen instead |
| run 1 | SCT-01 | [[Ordinary-Cases]] 14. [[Ordinary-Payment-Cases]] 5 |
| its public cases | SCT-02 | [[First-Payment-Cases]] 15. [[Ordinary-Cases]] 12 to 15, 54. [[Ordinary-Payment-Cases]] 5 to 7, 35 |
| run 1 | SCT-03 | [[First-Payment-Cases]] 19. [[Ordinary-Cases]] 12, 13, 15, 16, 49, 54. [[Ordinary-Payment-Cases]] 6 to 9, 11 to 13, 21, 22, 24, 26, 29, 31, 32, 35 |
| run 3 | SCT-04 | [[First-Payment-Cases]] 5, 9, 17. [[Ordinary-Cases]] 22, 26, 49. [[Ordinary-Payment-Cases]] 15, 20, 31, 35 |
| runs 1 and 2 | SCT-05 | [[First-Payment-Cases]] 1, 8. [[Ordinary-Cases]] 25. [[Ordinary-Payment-Cases]] 16, 18, 30, 35 |
| rehearsal | SCT-06 | [[Ordinary-Cases]] 28. [[Ordinary-Payment-Cases]] 16, 17, 27, 28, 35 |
| its public cases | SCT-07 | [[First-Payment-Cases]] 3, 14, 18. [[Ordinary-Cases]] 22, 23, 25, 30, 31, 36, 37. [[Ordinary-Payment-Cases]] 19, 32 |
| run 1 | SCT-08 | [[Ordinary-Cases]] 9, 54 |
| run 1 | SCT-09 | [[Ordinary-Cases]] 5 |
| run 1 | SCT-10 | [[Ordinary-Cases]] 24 |
| run 3 | SCT-11 | [[Ordinary-Cases]] 21 |
| rehearsal | SCT-12 | [[Ordinary-Cases]] 27. [[Ordinary-Payment-Cases]] 17 |
| its public cases | SCT-13 | [[Ordinary-Cases]] 10. [[Ordinary-Payment-Cases]] 34 |
| run 3 | SCT-14 | [[Ordinary-Cases]] 29 |
| its public cases | SCT-18 | [[First-Payment-Cases]] 14, 16. [[Ordinary-Cases]] 33 to 35, 38. [[Ordinary-Payment-Cases]] 20, 21, 23, 33, 35 |
| both variants, run 2 | SCT-21 | [[First-Payment-Cases]] 1 to 13. [[Ordinary-Payment-Cases]] 19, 27 to 30, 35 |
| run 1 | CLR-01 | [[Clearing-Cases]] 1, 2, 7, 8, 15, 19, 21, 23, 24, 27. [[Ordinary-Cases]] 19 |
| its public cases | CLR-02 | [[Clearing-Cases]] 3, 4, 18. [[Ordinary-Cases]] 19, 20 |
| run 1 | CLR-04 | [[Clearing-Cases]] 12, 16, 20, 25 |
| run 3 | CLR-05 | [[Clearing-Cases]] 7, 13, 21, 24, 27 |
| run 2 | CLR-06 | [[Clearing-Cases]] 12, 13, 17, 24 |
| every run | CLR-07 | [[Clearing-Cases]] 1, 3 to 7, 18, 19, 27. [[Ordinary-Cases]] 19, 20 |
| rehearsal | CLR-08 | [[Clearing-Cases]] 4, 6, 15, 17, 20, 23, 25. [[Ordinary-Cases]] 28 |
| set-up | SVC-01 | [[Service-Setup-Cases]] 1, 17 |
| set-up | SVC-02 | [[Service-Setup-Cases]] 2, 17 |
| its public cases | SVC-03 | [[Service-Setup-Cases]] 3 to 5, 20, 21, 23 |
| rehearsal | SVC-04 | [[Service-Setup-Cases]] 6 |
| every run | SVC-05 | [[Service-Setup-Cases]] 7 |
| every run | SVC-06 | [[Service-Setup-Cases]] 8, 9, 11, 12 |
| run 2 | SVC-07 | [[Service-Setup-Cases]] 9 to 13, 18, 23 |
| run 3 | SVC-08 | [[Service-Setup-Cases]] 14, 15, 19 |
| its public cases | REC-01 | [[Delayed-Confirmation]] 6 |
| run 2 | REC-05 | [[Ordinary-Payment-Cases]] 18 |
| its public cases | REC-07 | [[Ordinary-Payment-Cases]] 23 |
| its public cases | REC-08 | [[Delayed-Confirmation]] 46 |
| its public cases | HND-01 | [[Handed-Over-Examples]] 1 to 4, 7, 8, 11, 12, 15, 18, 20, 21, 23, 29 |
| its public cases | HND-02 | [[Handed-Over-Examples]] 2, 3, 5, 7, 9, 10, 16, 17, 19, 20, 24 to 29 |
| its public cases | HND-03 | [[Handed-Over-Examples]] 6, 13 to 15, 22 |
| its public cases | STK-01 | [[Stolen-Key-Cases]] 1 to 15 |
| every run | OPS-01 | [[Operational-Evidence]] 1 |
| runs 1 and 2 | OPS-02 | [[Operational-Evidence]] 2 |
| run 2 | OPS-03 | [[Operational-Evidence]] 3 |
| every run | OPS-04 | [[Operational-Evidence]] 4 |
| run 4 | OPS-05 | [[Operational-Evidence]] 5 |
| run 2 | OPS-06 | [[Operational-Evidence]] 6 |
| its public cases | EXC-07 | [[Exception-Basics-Cases]] 7 to 11, 15, 17, 18, 21, 28, 30 to 33, 35 |

## What the list shows

- There are 215 checks for the 131 rules and five for a denied payment. Of the 215, 120 are *seen*, 89 *protected* and 6 only *claimed*.
- *Claimed* checks prove little. They concern steps inside the service, because it has no outside record of its own. A declared outside record for the service would turn them into *protected*. Whether that is worth it is for the person who builds the lab to propose.
- Most checks need the store of the bank. Without it nearly every verdict is *inconclusive*.

## Limits

- Nobody has tried whether a program can work out each line. A line that needs a judgement of words, such as whether a reason is true, has to be made exact when the judge is written.
- The list follows the rules one by one. A fault that breaks no rule is not found.
- The rows of a note that is still a draft can change. Then the table above is made again.
