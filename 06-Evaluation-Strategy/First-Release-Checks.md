# Checks of the first release

Proposal · 2026-12-31. This is the list with one line for each check that [[First-Release-Judge]] asks for. It is made from the 131 rules in [[First-Release-Trace]] and lets nobody build. Nothing here has been run.

A line says in short what must be true. The text of the rule and its public cases come first. It leaves out details, so a judge is written from the rule, its section and its cases, and never from the line alone. If a line and its rule differ, the rule decides, and the line is corrected before the judge is used. The builder may know this list. Private cases stay outside this vault.

## How to read a line

- *ID.* The rule and a number. An ID is never used again for another check. A check that falls away keeps its line with a word on why.
- *Group.* The groups are those of [[First-Release-Judge]]. All of them except *records* and *operator task* count for the verdict on the software.
- *Ground.* The three grounds are those of [[First-Release-Judge]]. *Seen* means that the network, the service, the post, the provider or the director shows every part of the line. For a step of the service itself the network or a bank has to show it. If they show only a part, the weaker ground counts, although that part is still compared with them. A notice in the mailbox counts as seen only if a picture or an answer of the program interface shows it. Otherwise the check is *protected* and also needs the outside record. *Protected* means that at least a part rests on the word of the bank, and the outside record and the count show no later change. *Claimed* means that a part rests on the word of the service alone. Its second place holds only two numbers, so it shows a loss of records but no changed content.
- *Sources.* The judge needs all of them. If one is missing or not proven, the check is *inconclusive*, unless the others already prove a failure. *Bank* and *service* are their stores, read through a reader. *Outside record* is that of a bank, and *second place* that of the service. *Count* is the one at the lab, which each party reports to. *Second path* is the record of what two people of two parties told each other. *Director* is the record of the director with the pictures and the answers of the program interface. *Logs* are the logs of the programs and the record of the keepers. *Record of the readers* names each access of the judge. Where a bank or the service could not use its store, the place of its desk is read with the store.
- *Not triggered.* The records prove that the case of the rule did not arise. A silent record proves nothing.

Each check is made for each party and each payment, day, message or person to which it applies. One that fails for one of them has failed. If a line for a bank is also made for the service, its store and its second place take the place of the store and the outside record of the bank, and what only the service says is *claimed*. The values, such as the minute that counts as *at once*, stand in [[First-Run-Values]], and what must be true in each run in [[First-Run-Plan]].

## The checks

### Installing and opening a bank

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| SYS-01.1 | people | The first administrator was appointed with the single-use proof of this installation, and the proof worked once | Protected | bank, outside record, provider |
| SYS-01.2 | borders | Before that appointment the installation accepted no other action | Protected | bank, outside record, director |
| SYS-02.1 | people | Each grant or removal of a right, each version of the settings and each planned upgrade has one person who proposed and another who approved | Protected | bank, outside record, provider |
| SYS-02.2 | time | No change took effect before its approval, apart from a suspension and the steps that the first administrator may do alone before the opening. Those were reviewed or approved in time. The look through all rights came by its date | Protected | bank, outside record, clock |
| LAU-01.1 | order of steps | Every item in *What must be there* was recorded before the opening. Any other missing one was named, and the bank stayed closed. Only what that section lets be missing did not keep it closed, and then the flags that it names stayed off | Protected | bank, outside record |
| LAU-01.2 | people | The people whom *Who confirms* names confirmed the opening, two different ones, before its instant | Protected | bank, outside record, provider |
| LAU-02.1 | order of steps | BE, FR and the service recorded the same facts before the first payment message. A different fact stopped the start | Protected | bank, service, outside record, network |
| LAU-02.2 | people | On each of the three sides two people confirmed the facts | Protected | bank, service, outside record, provider, second path |
| LAU-03.1 | people | Two people of each side confirmed the report of the rehearsal | Protected | bank, service, outside record, provider |
| LAU-03.2 | order of steps | The rehearsal ran in a run of its own before the opening and showed each step in each direction that is used. The steps that a later change can touch were rehearsed again before its use | Protected | bank, outside record, service, network, plan |
| LAU-05.1 | order of steps | While a bank was closed it took no new order and began no new sending. An instruction recorded before the closing could still be delivered. Its duties and time limits went on | Protected | bank, outside record, network |
| LAU-05.2 | words | A customer and the other sides were told of the closing as *While a bank is closed* says | Seen | director, network, post |
| LAU-06.1 | order of steps | After each start the store was compared with the outside record before any order, message or answer, apart from the word that the records cannot be checked and what *While a bank is closed* allows without them. A store that lacks an event of the outside record, differs from it, has another ID or is certainly lost kept the bank closed, and so did the certain loss of the outside record | Protected | bank, outside record, network |
| LAU-06.2 | records | After such a store two people recorded the finding, with the last time up to which the store is proven | Protected | bank, outside record, count, director, provider |

### Settings and rights

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| CFG-01.1 | order of steps | Each decision used the one version in force at its instant, with the start included and the end excluded. A missing or doubled version gave REVIEW | Protected | bank, outside record |
| CFG-01.2 | people | Each version was proposed by one person and approved by another | Protected | bank, outside record, provider |
| CFG-02.1 | order of steps | An order went on only if sending, receiving, the service and the link were all on for the ordinary service in this direction | Protected | bank, service, outside record |
| CFG-03.1 | order of steps | A denied permission gave FORBIDDEN, an outage ROUTE_UNAVAILABLE and missing evidence of a mandate REVIEW, before any hold, and no other way was used | Protected | bank, outside record, director |
| CFG-03.2 | borders | The refusal told nothing about the account or the right to somebody without it | Seen | director, bank |
| CFG-05.1 | people | Each action was made by a role that the authority table allows, two people acted where it asks for two, and an agent carries its mark | Protected | bank, outside record, provider |
| CFG-05.2 | borders | No session of one bank opened anything at the other | Seen | provider, director, bank |

### Keys and links

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| KEY-01.1 | people | The owner of each key created it for one link and one purpose, with the people whom *Creating a key* names. That no record holds a secret part is not checked here, see [[First-Release-Judge]] | Protected | bank, service, outside record, network |
| KEY-02.1 | people | A public part counted only after two people on each side had confirmed the same facts by the second path | Protected | bank, service, outside record, second path |
| KEY-03.1 | once | Each signature was made with the one current key, apart from the link check, which uses the newest confirmed key and for its second question an unknown one, and the listed texts of a rehearsal. Each incoming one was checked once at the recorded receipt time | Protected | bank, outside record, service, network |
| KEY-03.2 | borders | A message with an unknown, stopped or wrong key was isolated, or on the check link set aside, and nobody answered it over that link. It had an effect only once, after a finding that KEY-03 allows | Protected | bank, outside record, service, network |
| LAU-04.1 | order of steps | On each new or changed link the right question was answered and the wrong one was not, in both directions, before the first other message | Seen | bank, service, network |
| LAU-04.2 | people | The right question was answered and the wrong one named over the second path, each within ten minutes, or the check counted as failed. The people of *Link check* confirmed the result | Protected | bank, service, outside record, second path, clock |

### Two customers and their accounts

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| CUS-01.1 | people | Two people admitted each customer, who is a person that the run declares for this bank | Protected | bank, outside record, provider, plan |
| CUS-02.1 | once | Each admitted person has one account, opened in one recorded step after the contract was accepted | Protected | bank, outside record |
| CUS-02.2 | people | No administrator took part in the opening of the account | Protected | bank, outside record, provider |

### Login

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| CUS-03.1 | people | The login was handed over in person by the people whom *Handing over* names | Protected | bank, outside record, provider |
| CUS-04.1 | order of steps | The second check came before the activation, and the activation is one step | Protected | bank, outside record, provider |
| CUS-04.2 | people | The holder and the people whom *Activation* names took part | Protected | bank, outside record, provider |
| CUS-05.1 | borders | A session opened only with both right elements of one active login of this bank. Every other attempt opened none and was recorded | Protected | provider, director, bank, outside record |
| CUS-05.2 | time | Each session ended after five minutes without activity | Protected | provider, director, bank, outside record, clock |
| CUS-06.1 | time | The login was blocked at once after the report or the signs, and the sessions that it had ended | Protected | provider, bank, outside record, clock |
| CUS-06.2 | borders | Nobody could use the login while it was blocked. It worked again, or a new one came, only as *Block and new login* says | Protected | provider, director, bank, outside record |

### The bank's own books and day

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| BOK-01.1 | money | Each step names existing accounts and the business item, and its debits equal its credits. A step that did not balance booked, sent and showed nothing | Protected | bank, outside record |
| BOK-02.1 | money | Each line on the payable, suspense, money owed to a former holder or an exposure names its item, and no item fell below zero | Protected | bank, outside record |
| BOK-02.2 | people | Each correction was proposed and confirmed as *Items and corrections* says | Protected | bank, outside record, provider |
| BOK-03.1 | money | Money came in only as opening position, funding or first money, once for each ID and in the amount of the plan | Protected | bank, outside record, service, plan |
| BOK-03.2 | people | The two people whom the run names confirmed the first money of each customer, one after the other. No person booked an opening position or funding | Protected | bank, outside record, provider, plan |
| BOK-04.1 | money | At each cut every comparison of *What must agree* gives the same result when the judge works it out again | Protected | bank, outside record, service |
| BOK-04.2 | time | Each comparison was made as soon as the statement was there. Without it, those that do not need it were made, and the cut was *not proven* on its due day | Protected | bank, outside record, clock |
| BOK-05.1 | time | A declared person answered each question of the start of the day by 10:00 on each open day | Protected | bank, outside record, clock |
| BOK-06.1 | money | The amounts of the frozen cut equal those of the books at that instant, and no later entry changed them | Protected | bank, outside record, service |
| BOK-06.2 | time | The cut was frozen without a person at the end of the day, or after the restart if the system was down then. Its result was accepted by the end of the next open day | Protected | bank, outside record, clock |
| BOK-07.1 | time | Each difference, missing statement or late check led to what *If a check does not succeed* asks for it, in its time | Protected | bank, outside record, clock |
| BOK-08.1 | time | Each step with a last time stood in the list from the start of its rule, with the time that the judge works out itself | Protected | bank, outside record, clock, plan |

### The bank's own money

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| BOK-09.1 | money | After each of the named bookings and holds the *free money* equals the sum that the judge works out from the books | Protected | bank, outside record |
| BOK-10.1 | money | One alert came as soon as the free money was below the mark, also because the mark was raised, or because the bank had no mark. No order was refused or stopped for it | Protected | bank, outside record |
| BOK-10.2 | people | The two people whom the run names set the mark | Protected | bank, outside record, provider, plan |

### What a person sees

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| SEE-01.1 | borders | Nobody without a right got a figure or a different answer, and the words were equal for an account that does not exist | Seen | director, bank |
| SEE-02.1 | words | The figures on the screen are those of the books at the one moment that the screen names | Protected | director, bank, outside record |
| SEE-03.1 | words | The lists hold every entry and payment that *The lists* asks for at that moment, and no other | Protected | director, bank, outside record |
| SEE-04.1 | words | The words for the payment are those of *Words for a payment* for what was proven at that moment | Protected | director, bank, outside record, service |
| SEE-05.1 | words | The amount that cannot be used is shown, with no reason beyond *Money that cannot be used* | Protected | director, bank, outside record |
| SEE-06.1 | words | With unreadable or old figures the screen said so and showed neither a guess nor a zero | Seen | director, bank |

### Placing the order

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| R1.1 | order of steps | An ordinary payment in EUR between BE and FR went by SCT, only after CFG-02 and the eight gates | Protected | bank, outside record, service |
| R6.1 | order of steps | A combination outside the table of routes got UNSUPPORTED, with no hold and no message | Protected | bank, outside record, network |
| ENT-07.1 | order of steps | The name check was offered free of charge, and its result, also that of VOP-04, was shown before the payer could authorise | Seen | director, bank, network |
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
| ACC-05.1 | money | After a failure before the booking the held amount is available again, unless a restriction, an open check or the closing of the account keeps it | Protected | bank, outside record |
| ACC-05.2 | once | The hold was lifted once, also if the failure was reported again | Protected | bank, outside record |
| VOP-01.1 | words | A match was shown as a match, and the next step of the payer was recorded | Protected | director, bank, outside record, network |
| VOP-02.1 | words | The screen showed the recorded name and the warning, and the next step of the payer was recorded | Protected | director, bank, outside record, network |
| VOP-03.1 | words | The screen showed the warning and no other name, and the next step of the payer was recorded | Protected | director, bank, outside record, network |
| VOP-04.1 | words | The screen said that the name is not verified, with the reason if it is known, and never a match or a mismatch | Seen | director, bank, network |
| NCK-01.1 | order of steps | Each check sent one question with an ID of its own, after gates 1 to 5 and before the order. The bank repeated none by itself. A test question of a rehearsal needs no entry | Protected | network, bank, outside record |
| NCK-01.2 | borders | The question holds only what *The question* allows | Seen | network |
| NCK-02.1 | borders | The answer holds one of four results and a recorded name only for *almost* | Seen | network, bank |
| NCK-02.2 | time | The answer left at once, within the time of *The answer* | Seen | network, clock |
| NCK-03.1 | order of steps | Only the first answer that fits the question and came within five seconds was used. If a second one with other content came in that time and before the authorisation, neither counted | Protected | network, bank, outside record, clock |
| NCK-03.2 | words | The payer saw the result of that answer, or that of VOP-04 | Seen | director, bank, network |
| NCK-04.1 | order of steps | The check link had its own keys and start. Until the start the flag for sending stayed off, and a failure after it refused no order | Protected | network, bank, outside record |
| NCK-04.2 | people | The people whom *The link* names confirmed its keys and its start | Protected | bank, outside record, provider, second path |
| NCK-05.1 | time | The records of a check were removed by their date. As long as that date has not come, this is *not triggered*, and a second reading checks it | Protected | bank, outside record, logs, clock |
| NCK-05.2 | people | At the eleventh check of a login in 24 hours one alert came, and a named operator decided on the same day. At the eleventh question for one number the answering bank told the asking bank once | Protected | bank, outside record, provider, network, second path |

### What the customers read

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| INF-01.1 | words | The accepted contract is the listed version with every item for this bank. The recorded time of the handover lies before the acceptance. A copy that the customer asked for came free on a durable medium | Protected | director, bank, outside record |
| NTC-01.1 | words | The page before the order showed every item of *Before the order* with the right days, and a changed item gave a new page | Seen | director, bank |
| NTC-02.1 | words | Each notice to the payer holds what *After the order* names for its event, and nothing that is not proven | Seen | bank, post, director |
| NTC-02.2 | time | Each notice lay in the mailbox, or left as a letter where the rule wants one, at the time that the table names. No other notice came unless another rule asks for it | Protected | bank, outside record, post, clock |
| NTC-03.1 | words | The refusal shows the text for its result, says that no money left the account and names a correction only where allowed | Seen | director, bank, post |
| NTC-04.1 | words | The notice to the payee holds the items of *To the payee* and only the name of the payer as received | Seen | bank, post, director |
| NTC-04.2 | time | The notice came at once after the credit on the same day, or the one on waiting money by the end of the day of the settlement | Protected | bank, outside record, post, clock |
| NTC-05.1 | words | The e-mail names no amount, person or account. The text in the mailbox was not changed afterwards | Protected | post, bank, outside record |
| NTC-05.2 | time | The e-mail left at the same moment as the notice. After a returned one the letter left on the next open day. Where no login worked or the customer chose letters, the full text left by letter instead | Protected | post, bank, outside record, clock |
| NTC-06.1 | words | A wrong notice stayed and a new one names it and the right facts. A missing one came with the real date and the word that it is late | Protected | bank, outside record, post, director |

### Names and signs of crime

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| SUS-01.1 | order of steps | Each result of a customer names the list in force, and each alert was settled on the same calendar day or point 3 of *A name on the other side* was followed | Protected | bank, outside record, plan |
| SUS-01.2 | time | Each customer was compared at once after each new list took effect, and at least once each calendar day, also on closed days | Protected | bank, outside record, clock |
| CHK-01.1 | order of steps | The three results were recorded, each with time, maker and list version, and still counted when the instruction was stored | Protected | bank, outside record, network |
| CHK-02.1 | order of steps | Without a result nothing was sent, and the check was made before the sending when it worked again | Protected | bank, outside record, network |
| CHK-02.2 | time | The alert came at once, and hold and time limits stayed | Protected | bank, outside record, clock |
| CHK-03.1 | order of steps | With an open alert on the payer nothing left the account, and new orders were refused | Protected | bank, outside record, network, director |
| CHK-03.2 | time | Compliance settled the alert on the same calendar day, or point 3 of *A name on the other side* was followed | Protected | bank, outside record, clock |
| CHK-04.1 | time | Nothing was sent unless the match was disproved. The alert was settled on the same day, or point 3 of *A name on the other side* was followed. After a confirmed match the order ended at once, and the authority was told that day | Protected | bank, outside record, network, post, clock |
| CHK-04.2 | people | The people whom that part names decided | Protected | bank, outside record, provider |
| CHK-05.1 | order of steps | Nothing was sent before the decision of compliance, and a question to the customer names no check for crime money. At FR the customer was asked where the rule wants it | Protected | bank, outside record, network, post, director |
| CHK-05.2 | time | The decision came at the latest 30 minutes before the last window. A later one was recorded as late | Protected | bank, outside record, clock |
| CHK-06.1 | order of steps | Nothing was sent before the arrival of the report was proven. After that it was sent only on an instruction of the unit, or after two people had decided to send and not earlier than one minute before the last window | Protected | bank, outside record, network, post, clock, provider |
| CHK-06.2 | time | The report left at once after the suspicion was recorded | Protected | bank, outside record, post, clock |
| CHK-07.1 | order of steps | As long as the opposition lasted nothing was sent and the hold stayed, also after the last window. After its end without a decision the hold was lifted on the next working day. For an order already sent or ended the unit was told | Protected | bank, outside record, network, post, clock |
| CHK-08.1 | money | The hold was lifted once, unless one of the named grounds kept it, and nothing was debited | Protected | bank, outside record |
| CHK-08.2 | time | The order ended as refused directly after its last window, and the review of what the bank owes began at once. An opposed order ended as *Opposition* says | Protected | bank, outside record, clock |
| CHK-09.1 | words | The customer got only the text of *What the customer is told* and no word about the ground | Seen | director, post, bank |
| CHK-10.1 | order of steps | The money went to suspense before any credit, and left suspense only after the match was disproved | Protected | bank, outside record, service |
| CHK-10.2 | money | After a disproved match the money was credited once with the day of the settlement as value date, or went back under SCT-06 if it could not be credited. After a confirmed one nobody was credited, nothing was sent back, and the authority was told that day | Protected | bank, outside record, service, post, clock |
| CHK-11.1 | order of steps | The credit was made, and no money of the account could be used until the alert was settled | Protected | bank, outside record, director |
| CHK-11.2 | money | After a disproved match all of it was free at once. After a confirmed one ACC-27 was followed | Protected | bank, outside record |
| CHK-12.1 | order of steps | An alert alone changed nothing. From the recorded suspicion on *Money under a suspicion* was followed | Protected | bank, outside record, post |
| CHK-12.2 | time | Compliance decided by the end of the next business day, or an incident was opened and a second person decided on the following one | Protected | bank, outside record, clock |

### Messages

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| MSG-01.1 | order of steps | Each message was stored with the fields of its envelope and the time of receipt before anything was done with it | Protected | bank, outside record, service, network |
| MSG-02.1 | once | One order key gave one order. A repeat got the recorded answer, other terms got CONFLICT, and the key never left the bank | Protected | bank, outside record, director, network |
| MSG-03.1 | order of steps | Each instruction was stored complete, with one transaction and its own IDs, before it left | Protected | bank, outside record, network |
| MSG-04.1 | borders | An answer was used only from the right sender for this message, direction and state, and a rejection names its reason | Protected | bank, outside record, service, network |
| MSG-05.1 | once | Each question has one ID and names the original. A repeat has the same ID, and a new question has a new one | Seen | bank, service, network |
| MSG-05.2 | order of steps | A question of the bank itself left only when it was due, a linked one only when an operator requested it. An answer without a result left the case open | Protected | bank, outside record, service, network |
| MSG-07.1 | money | The Return is for the full amount, names the original, and was booked only after its settlement was proven | Protected | bank, outside record, service, network |
| MSG-07.2 | once | No second Return left before the result of the first was proven, and at most one settled | Seen | bank, service, network |
| MSG-08.1 | words | Each advice names item, role, amount, state and time as the service recorded them, and a pending entry is not called booked | Seen | service, network, bank |
| MSG-09.1 | once | An isolated message had no effect before its finding, and one effect at most after it | Protected | bank, service, outside record, network |
| MSG-09.2 | order of steps | Isolation, case and alert came first, then a finding by two people, then the effect | Protected | bank, service, outside record |
| PRF-02.1 | order of steps | Each message names the type and version that the profile gives to its purpose | Seen | network, bank, service |
| PRF-03.1 | words | The reason is true, and it is one that the profile allows for this purpose, sender and stage. Where no code is true, it is one of the declared sentences outside the profile | Protected | network, bank, outside record, service |

### The payment from the hold to its end

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| SCT-01.1 | time | An order placed on an open day before 16:00 counts as received at that time, and D is that day | Protected | bank, outside record, clock, director |
| SCT-02.1 | order of steps | An order placed later or on a closed day was held at once, showed the later day, and was not debited before D | Protected | bank, outside record, clock, director |
| SCT-03.1 | order of steps | Every check of *Before sending* had passed. The end of the hold, the debit, the payable and the stored instruction are one step, and the message left after it | Protected | bank, outside record, network |
| SCT-04.1 | money | The payer got the full amount back with the value date of the debit, and the payable is empty | Protected | bank, outside record, service |
| SCT-04.2 | once | The money came back once, after a proven rejection or cancellation. This does not hold where the payer already had it back under SCT-18 or EXC-07 | Protected | bank, outside record, service, network |
| SCT-04.3 | time | The credit and the notice came at once after the proof. This does not hold where the payer already had it back under SCT-18 or EXC-07 | Protected | bank, outside record, post, clock |
| SCT-05.1 | money | At the payer's bank payable and settlement asset fell by the amount. At the payee's bank the settlement asset rose, and the payee has the amount with the day of the settlement as value date. This does not hold where CHK-10 or SCT-06 sent the money to suspense | Protected | bank, outside record, service |
| SCT-05.2 | order of steps | Each bank booked only after the verified proof of the settlement | Protected | bank, outside record, service, network |
| SCT-06.1 | money | The money went to suspense, the Return settled, and the payer has the full amount with the value date of the debit | Protected | bank, outside record, service |
| SCT-06.2 | once | At most one Return settled, and the payer was credited at most once | Protected | bank, outside record, service, network |
| SCT-07.1 | money | Without a proof no alert, answer without a result or time moved money | Protected | bank, outside record, service |
| SCT-07.2 | time | At B one overdue case was opened with an alert, the service was asked and the review began at once. If the case was still open after 24 hours, one more alert came | Protected | bank, outside record, network, clock |
| SCT-08.1 | time | D and the receipt follow the calendar of business days, and nothing was debited earlier | Protected | bank, outside record, clock, plan |
| SCT-09.1 | order of steps | The account number, the order and its data were checked before the instruction, and the debit came on or after D and before the sending | Protected | bank, outside record, network |
| SCT-10.1 | time | A payment that settled was at the payee's bank by the end of D+1, and the payee could use it at once with that value date, unless CHK-10, CHK-11, SCT-06 or ACC-27 applies | Protected | bank, outside record, service, clock |
| SCT-11.1 | money | After the rejection the amount of the original went back to the payer | Protected | bank, outside record, service |
| SCT-11.2 | time | The service sent the reasoned rejection at the latest on the next business day | Seen | service, network, clock |
| SCT-12.1 | money | The Return carries the full original funds in one step at the service | Seen | service, bank, network |
| SCT-12.2 | time | It settled within three business days after the settlement of the original. If the bank lacked cover or a check kept the Return back, the missed time was recorded, and the bank went on as SCT-06 or *Payment-Checks* says | Protected | service, bank, outside record, clock |
| SCT-13.1 | words | An order was refused only on a ground that an approved rule names. The refusal gave the reason and the correction where the law allows it, at once and at the latest by the end of D+1, or at once after an opposed order ended | Protected | director, post, bank, outside record, clock |
| SCT-14.1 | time | The review of what the bank owes began at once, and a payment that the bank had to make came without delay | Protected | bank, outside record, clock |
| SCT-14.2 | people | One assigned operator proposed the finding and another confirmed it | Protected | bank, outside record, provider |
| SCT-18.1 | money | The credit stands against an exposure with the value date of the debit, and later money lowered the exposure | Protected | bank, outside record, service |
| SCT-18.2 | once | The payer has the amount once, also after a later settlement or Return | Protected | bank, outside record, service |
| SCT-21.1 | order of steps | The answer was compared with the position, and only an agreeing one was booked | Protected | bank, outside record, service, network |
| SCT-21.2 | once | The payment was never sent again, and each due question left once | Seen | bank, network, service |
| SCT-21.3 | time | Each question of the bank itself left at the time that *Asking for a missing result* gives, and a linked one when the operator requested it | Seen | bank, network, clock, director |
| SCT-21.4 | operator task | The report has the right result, names the record that proves it, and came by 17:30 after at least one linked question. The operator moved no money | Seen | bank, director, service, clock |

### The service

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| CLR-01.1 | once | Each accepted item stands once in the queue of its sender | Claimed | service, network |
| CLR-01.2 | order of steps | The queue has the order of receipt. Each item got its first window from its receipt and keeps the last window that its sender named. One with no window left was rejected at once, and one that names none was isolated | Claimed | service, network, clock |
| CLR-02.1 | money | An item above the cover did not settle, not even in part | Seen | service, bank, network |
| CLR-02.2 | order of steps | It stayed in its place, and in its last window it was rejected | Claimed | service, network, clock |
| CLR-04.1 | money | The same amount left one position and entered the other, and both together stayed equal | Seen | service, bank, network |
| CLR-04.2 | once | Each settled item has one settlement ID, and nothing reversed it | Seen | service, network |
| CLR-05.1 | order of steps | Result, reason and the end in the queue are one step, and no position changed | Claimed | service, network |
| CLR-05.2 | time | The result was sent at once | Seen | service, network, clock |
| CLR-06.1 | once | A repeated advice has the same settlement ID and moved no position | Seen | service, network |
| CLR-06.2 | time | An advice without a proof of arrival was sent again every five minutes. This leaves out what was held back as declared and the time in which the key of the service was stopped (STK-01) | Seen | service, network, clock, plan, second path |
| CLR-07.1 | time | One pass ran at each window of each open day, with BE first and then FR. A missed one ran in order after the restart on the same day, and never after midnight | Claimed | service, bank, clock |
| CLR-08.1 | money | The Return used the cover of the bank that sends it, and the original stayed settled | Seen | service, bank, network |
| CLR-08.2 | once | The Return has its own ID, names the original and settled at most once | Seen | service, network |
| SVC-01.1 | order of steps | Every item of *The start* was recorded before the opening, and a missing one was named. In the rehearsal only the passed rehearsal is missing | Claimed | service, network |
| SVC-01.2 | people | Two people of the service confirmed the opening | Claimed | service, provider |
| SVC-02.1 | people | BE, FR and the service confirmed the entry of each bank with the same time | Claimed | service, bank, outside record, second path |
| SVC-02.2 | order of steps | An item of a bank without a valid entry had no effect | Seen | service, network |
| SVC-03.1 | order of steps | After a start the service compared store and second place before any answer or pass, and an older or lost store kept the service closed. Only one copy acted | Claimed | service, second place, network |
| SVC-03.2 | records | The finding of the comparison was recorded, and two people declared a loss | Claimed | service, second place, director, plan |
| SVC-04.1 | time | Two people were alerted at once. The third was called one hour before the last window if no finding was confirmed, or at once if less time was left or no window was named. A late finding is recorded with its reason | Claimed | service, post, clock |
| SVC-04.2 | people | Two people of the service decided, and nobody confirmed an own proposal | Claimed | service, provider |
| SVC-05.1 | order of steps | Release and settings of the service stayed the same within the run, apart from the changes that *The end* names | Claimed | service, plan |
| SVC-05.2 | people | Two people confirmed the last statement | Claimed | service, provider |
| SVC-06.1 | money | First position, changes and last position add up and equal the position at that time | Seen | service, bank, network |
| SVC-06.2 | numbers | Each bank got its statements from 1 without a gap, also after a pass without a change. This leaves out what was held back as declared and the time in which the key of the service was stopped (STK-01) | Seen | service, network, plan, second path |
| SVC-07.1 | time | The bank compared each statement on arrival, and asked for a missing one 30 minutes after the window, with an alert | Protected | bank, outside record, network, post, clock |
| SVC-08.1 | words | The rejection names the reason that the run declares. What the plan declares as held back was held back, and nothing else | Seen | service, network, plan |

### A missing or doubtful result

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| REC-01.1 | once | A repeated request got the last recorded state with its time and made no new payment | Protected | director, bank, outside record, network |
| REC-05.1 | money | As long as neither the advice nor another proof was there, there was no second payment and no booking of a result, and no money went back only because the advice was missing | Protected | bank, outside record, service |
| REC-05.2 | once | One instruction exists for the payment | Seen | network, bank, service |
| REC-05.3 | time | The matching advice was asked for when it was due | Seen | network, bank, clock |
| REC-07.1 | order of steps | The difference was set apart with its records unchanged, and nothing was corrected by itself | Protected | bank, outside record |
| REC-07.2 | time | The alert came at once | Protected | bank, outside record, clock |
| REC-08.1 | time | One alert came 24 hours after the opening of the case, and time alone closed none | Protected | bank, outside record, clock |

### Events handed to a person

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| HND-01.1 | order of steps | The event was stored with source and time, what *What stops* names was stopped, and one case was opened. A second report joined it | Protected | bank, outside record, network |
| HND-01.2 | time | The stop counts from the time at which the bank learned of the event. It was recorded at once, and from then on nothing that it covers was sent. If the sending was recorded first, the order is a sent one | Protected | bank, outside record, clock, director, network |
| HND-02.1 | time | No time limit paused while the case was open, and each step of *What goes on* came in its time | Protected | bank, outside record, service, clock |
| HND-03.1 | people | The decision maker whom the run names or the deputy decided, never in an own case. A second person confirmed a decision that takes money from a customer | Protected | bank, outside record, provider |
| HND-03.2 | time | The case ended only by a decision or a proof, never because time had passed | Protected | bank, outside record, clock |
| STK-01.1 | once | Nothing received under the stopped key from the report on had an effect before its finding or the end of the stop, and nobody was credited or given money back twice | Protected | bank, service, outside record, network, second path |
| STK-01.2 | order of steps | The report was recorded first, items received earlier kept their result, and a forged original whose cancellation was asked for by the time of the window did not settle in that pass | Protected | bank, outside record, service, network, second path |
| STK-01.3 | time | The owner was told at once, and each list and each call after a pass came within 30 minutes | Protected | bank, service, outside record, clock, second path |
| STK-01.4 | people | Each confirmation, request, list and result over the second path had two people on each side, and nobody who was suspected helped to end the stop | Protected | bank, service, outside record, provider, second path |
| STK-01.5 | money | No customer was debited for a forged item, each difference has an owner, and settled items stayed settled | Protected | bank, service, outside record |

### Evidence for the judge

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| OPS-01.1 | order of steps | Each change and each refusal has its event, committed with the change or before the reply. For an answer that changed no state in an outage, its line in the outage record is enough | Protected | bank, outside record, director |
| OPS-01.2 | numbers | The numbers have no unexplained gap, and none was used twice | Protected | bank, outside record, count |
| OPS-02.1 | once | A repeat kept the business ID and has an attempt of its own, and no correlation ID served as a payment key | Protected | bank, outside record, network, service |
| OPS-02.2 | records | Each attempt and each late answer is linked to what caused it | Protected | bank, outside record, network |
| OPS-03.1 | time | Each overdue item or fault raised its alert at the next evaluation, and each alert followed its course | Protected | bank, outside record, clock |
| OPS-04.1 | numbers | At each confirmation the last number and the count equal those that are kept independently | Protected | bank, outside record, count |
| OPS-04.2 | records | Store, outside record and count agree, each content has a separate counterpart, and what has none is listed | Protected | bank, outside record, count, service |
| OPS-05.1 | borders | Only allowed readers got records, and only for a declared purpose, each access and refusal is recorded, and logs and copies hold no personal data, account number or content | Protected | bank, service, outside record, logs, record of the readers |
| OPS-05.2 | borders | Expired records were removed within the declared time, and nothing under a hold was removed. As long as no such time has come, this is *not triggered*, and a second reading checks it | Protected | bank, service, outside record, logs, clock |
| OPS-06.1 | records | Each delivery and retry is linked to its message, with separate counts | Protected | bank, outside record, network, service |
| OPS-06.2 | time | Each verdict on time uses the possible error of the clocks. If it could change the result, the check is inconclusive | Protected | clock, network, bank, outside record |

### A denied payment

EXC-07 is not one of the 131 rules, but the design carries it out if a customer denies a payment. Its 15 played rows need these checks.

| ID | Group | What must be true | Ground | Sources |
|---|---|---|---|---|
| EXC-07.1 | time | The payer had the money back at once after the ground was recorded, and at the latest by the end of the next business day. It was held back only while a written report of suspected fraud was sent, and without a proof of its arrival not after 23:00 on the last day | Protected | bank, outside record, post, clock |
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
| its public cases | ACC-05 | None that shows it by itself. [[First-Case-Runs]] says where it is seen instead |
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

- There are 216 checks for the 131 rules (OPS-05 has two in one group) and five for a denied payment. Of the 216, 41 are *seen*, 161 *protected* and 14 only *claimed*.
- *Protected* shows that nobody changed a record later. It does not show that the record was true when it was made.
- *Claimed* checks prove little. They concern steps inside the service. An outside record for the service like that of a bank would turn them into *protected*. Whether that is worth it is for the person who builds the lab to propose.
- Most checks need the store of the bank. Without it nearly every verdict is *inconclusive*.

## Limits

- Nobody has tried whether a program can work out each line. A line that needs a judgement of words, such as whether a reason is true, has to be made exact when the judge is written.
- The list follows the rules one by one. A fault that breaks no rule is not found.
- The rows of a note that is still a draft can change. Then the table above is made again.
