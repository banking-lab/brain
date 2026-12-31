# Design choices of the first release

Accepted by the owner on 31 December 2026, see [[Decision-Log]] · Opening page of the technical design of [[First-Release]]. It lets nobody build, and nothing here has been tried.

**A new version is proposed.** On the same day the owner gave [[Design-Principles]]. They replace the choice of language for the banks here. [[Platform-Architecture]] opens the new version, and [[Platform-Changes]] lists each change. This text stands as it was accepted until the owner decides.

The choices below shape everything else. Each has a recommendation, the alternatives that were compared and what would change it. Six more notes complete the design. They are listed at the end. The design carries out what [[First-Release-Parts]] asks for and adds no duty, apart from what **What came first**, **What the design adds for the staff** and **One difference from the accepted specification** below name.

## For the owner

The bank software runs twice, once for BE and once for FR. The clearing service runs beside them. Each of the three has its own stores, keys and people, and they send each other signed messages. A lab program stands around them. It holds the clock, plays the outside world and loses or delays messages as declared. The judge is a separate program that only reads.

The owner accepted the technical design with the first five choices below. The sixth comes later.

| Choice | Recommended | What it means | Another way | Changing it later |
|---|---|---|---|---|
| Place and cost | One ordinary computer, with free programs | No cloud, no subscription and no access from outside. Whoever controls this computer can change every store, so the separation of the banks is a model and no proof | A cloud, if several people must use the same run. It costs money each month and needs an account | Little work. The programs run in containers, which a cloud can take over |
| Time | One made-up clock that the lab moves on | Eight days of a run should pass faster than real time, which is not measured yet, and can be repeated. The release then cannot say how fast the software, an operator or an agent works | Real time. Each run then takes eight days | Little for the banks, which only ask for the time. The way in which a run moves on is written again |
| Signing in | A small made-up provider for each bank | A run can declare which sign-in succeeds. It proves nothing about a real product | Keycloak, a free product. It has a clock of its own, so it needs real time or more work | Some work. Only the provider and the sign-in change |
| Form of the messages | A form of the lab that uses the names and meanings of the bank standard ISO 20022 | Easier to read and to check. The release cannot claim to speak the real format, and a real network would need a translation later | The real format in XML. More work now, and each message is harder to read | Some work at the edge of each program, because the names and meanings already agree. All message tests are written again |
| Languages, which the owner can leave to the builder | TypeScript for the banks, the service, the lab and the screens. Python for the judge | One language for screens and programs. The judge shares no program text with what it judges. It can still read a rule wrongly in the same way | Java for the programs. The screens stay in TypeScript, so each message is described twice | The dearest change. The programs are written again |
| Where the program text lies, and who can read it | Not decided here | It does not belong in this vault. The builder must not read the judge and its controls. The owner decides this before anybody builds | | |

**What accepting does.** It fixes these choices for the builder. The owner accepted [[First-Release-Supplement]] on the same day, so both texts now count together. It allows no building, no new repository and no paid model. A later change is possible, but parts of the design are then written again.

**What came first.** The accepted specification asks for the exact words of the contracts and notices before the design is accepted. The owner accepted them on 31 December 2026, see [[Decision-Log]]. More sentences between the banks and the service were added after that: W17 to W20, a few words in W08 and W14, and more exact reasons in V01. With W17 to W20 two sides ask and say whether a message or money has arrived, or that a message was closed without effect. V01 gives the reason for a rejection. [[First-Release-Agreements]] lists them under **Added after the acceptance**. The rule on stolen keys, STK-01, was approved after the specification. It adds W21 to W30 there. They are read out on the telephone after a key is reported stolen, and W21 and W25 hold account numbers, W25 also the name of a payer. The law on personal data was not compared for this. A bank has only two operators. If a report suspects one of them, nobody can confirm that a payment set apart under this key is genuine, so it ends unpaid. [[First-Release-Supplement]] says what STK-01 and a few other points add to the screens, the parts and the texts. The owner accepted it with all these sentences on 31 December 2026. The design is written for both.

**What the design adds for the staff.** The approved rule EXC-07 needs four actions that neither the accepted specification nor the supplement has. Accepting the design accepts these and the others named below the list:

- *B6.* An operator records what a payer says about a payment, at first and each later time. A payer who takes the denial back before the refund ends it.
- *B6.* Two operators record that the bank itself found that nobody with authority ordered a payment.
- *B7.* Compliance can record that it has sent a written report of a suspicion of fraud by the payer, before it has the proof that the authority received it. The refund then waits for this proof, at most until 23:00 on the last day of its deadline. This is our choice and not the words of the rule. A customer may wait a day longer, and a real bank would carry the legal risk. The supplement asks for the proof first. Because the money goes back at once, a proof of the next morning would then always come too late. The owner accepted both on 31 December 2026, so this line counts.
- *B7.* Compliance records the date of the next check of a refund that is held back, and that the grounds no longer hold.

A fifth addition writes a whole text, such as the answer to a complaint, with a second reader. A group of functions serves only the case runs, in which the judge plays the public cases of the rules. They record or end a restriction, close an account, decide that money must go back although nobody denied the payment, end an assignment, and hold evidence or hand out a copy of it. They are part of the normal program, so staff could use them in any run. [[First-Release-Interface]] lists them under **States that only the case runs need**. Nobody can pay out the rest of a closed account in this release. It stays a debt to the former holder, and a real bank would have to pay it.

A risk stays. If the bank itself finds that an order in its records came from nobody with authority, the payer gets the money back, but no approved rule lets the bank ask for the end of the waiting payment. It can still settle, and the bank is then short of the money.

**One difference from the accepted specification.** It says that payments under way go on when the records cannot be written. In this design that holds if the outside record fails. If the store of a bank itself fails, its payments wait until it works again, because the books lie in the same store. If the store only stops for a time, nothing recorded is lost, but a payment can miss its last window and then does not take place. If the store is lost and no undamaged copy with the newest entries is found, the bank stays closed for the rest of the run. Accepting the design accepts this.

**What the owner decides later, each by itself:**

- the values of a run in [[First-Run-Values]], which the owner approved on 31 December 2026
- where the program text lies and who can read it
- whether building may begin
- how an AI agent is tested, and whether one with a paid model does the operator task. Such a model usually runs outside, so the invented data of the task would leave the computer

The column on later changes is a judgement and not a measurement.

**What nobody knows yet.** The work of building has not been estimated, and nobody has tested whether one ordinary computer is enough.

## Words

| Word | Meaning here |
|---|---|
| Container | A closed box on the computer in which one program runs with its own files and network name |
| Transaction | Several changes in a database that count all together or not at all |
| Store | The database in which a party keeps its books, orders, messages and records |
| Broker | A program between others that takes in messages and hands them on |
| Envelope | The data around a message: who sends it to whom, its ID and its time |
| Exit | The one place in a program through which money or a message leaves |

## Choices for the builder

| Choice | Recommended | Also compared | Why | What would change it |
|---|---|---|---|---|
| 1. Parts of the software | One program for a bank, with inner parts that have clear borders. The service is another program | Many small services. One program for all three parties | SCT-03 ends a hold, debits, owes and stores the instruction in one step. That needs one store, and many services would split it. One program for all would let a bank reach the store of another | A part needs another speed or another owner |
| 2. Store | PostgreSQL 18, a server for each party. Each program and each server runs in a container of its own | SQLite. A store that keeps only events | It has separate users and rights, so a role can be kept from changing an entry, and nobody goes round the server by opening a file. A store of events alone would make each balance on a screen a calculation | A trial shows that rights on files do the same |
| 3. One step | One transaction in the strictest mode of PostgreSQL holds the change, its event and the message to send. It starts again if it conflicts with another | Send first and book afterwards. One transaction across two parties | A message never leaves unless its change counts. OPS-01 asks for the event together with the change | None is expected |
| 4. Outside record | A server of its own with its own files, keys and administrator. One writer enters the events strictly by number, and the server refuses a number that does not follow the last one | A copy that the database makes by itself. A second database on the same server | A copy repeats a deletion too. Two databases on one server share one administrator and one failure | The rules on the outside record change |
| 5. Messages | A fixed text with its envelope. The signature lies beside it and covers exactly these bytes. The message goes directly to the other party | A broker. A signature over a web request with a digest of its content | A stored message can be signed again unchanged, as KEY-03 allows, and the judge can check it later without the connection. A broker would add a store and repeats of its own | A later release speaks to a real network |
| 6. Keys | A small signing program for each party creates and holds its secret keys. It signs only a message that is stored, and only with the current key. The one exception are the texts that the plan of a rehearsal lists by their check value (LAU-03). For a link check it uses the newest confirmed key (KEY-03). For the wrong question of LAU-04 it uses a key that nobody knows. It refuses an older start | Keys in the store. A device for keys | KEY-01 forbids the secret part in a record and in a readable backup | A device is available without cost |
| 7. Independent records | The lab keeps the independent count of each party. The program that changes the store reports each number to it on a way of its own. The outage record and the list of reports of a closed bank lie on a third place of the party, apart from the store and the outside record | All of them in the store | OPS-04 wants a feed that does not come from the store. OPS-01 needs the outage record exactly when the store fails | None is expected |
| 8. Screens and program interface | One set of functions with two kinds of session, one for screens and one for programs. Each function checks the right itself. The server writes the mark *by program* | A separate interface for programs | What both show and refuse is then less likely to differ. The program session exists only for staff and lacks the check of who was appointed first | None is expected |

## What follows from them

**One after the other.** The number of an event comes from one row that is counted up inside the transaction. A built-in counter of PostgreSQL does not give a number back when its transaction ends without effect, so it would leave gaps that OPS-01 wants explained. The steps of one party therefore run one after another. That is enough for two customers.

**Told only after the outside record.** The order is: commit in the store, enter in the outside record, then answer, show or send. If the program stops in between, the store holds more than the outside record, which step 3 of **Starting again** in [[Bank-Start]] covers. If the outside record cannot be written, the setting in [[First-Run-Values]] applies: sign-ins of customers and new orders stop, and payments under way, receipts, blocks and refunds that are due go on and are entered later.

**The independent count.** It cannot change in the same moment as the store. [[First-Run-Values]] therefore allows it one second. If it cannot be reached, the work goes on, an alert is raised, and the time since its last confirmation counts as unproven (OPS-04).

**What is repeated.** Each kind of message has its own rule.

| Message | Repeated? |
|---|---|
| Notice, advice and statement of the service | Until its receipt is proven, with the same ID |
| Instruction, Return, positive answer to a recall | Leaves once. If it is uncertain whether it left, the bank asks, also without a crash. If it is proven that it never left, **After a crash** in [[Ordinary-Transfers]] says what follows |
| Question about a name | Sent once (NCK-01) |
| Question about an item or a statement | If its arrival is not proven, the same question goes again with the same ID at the next due time of its rule. The linked question that an operator requests is a new one with an ID of its own (SCT-21) |

A receiver keeps each message ID and answers a repeat with the recorded state. A repeated question to the service is different. It gets what is known then, with an ID and time of its own.

**Starting a bank.** Compare the store and the outside record. Enter outside what only the store has. If they differ in any other way, or one cannot be read, the bank stays closed. Enter the new number of the start in the outside record first and in the store second. Enter what the desk wrote down: reports, blocks, denials, restrictions of an account and whatever else a refund under EXC-07 needs, and then the messages that it kept. Only then deliver and accept orders. Every exit, the signing program and the outside record refuse an older start.

**Starting the service.** Compare its last number with the second place (SVC-03). If the store is older or one of them cannot be read, the service stays closed. The new number of the start goes to the second place first and to the store second. Every exit and the store refuse an older start. Then it enters what its people wrote down at the desk, and after that the messages that were kept there. No pass runs before that (STK-01).

**Values that were read.** In the strictest mode a value counts only once its transaction has ended well. A screen gets a balance only after that.

**Form of a message.** Each message of the lab names the type and version of the standard that it stands for, as PRF-02 lists them.

**Signing in.** The provider of each bank can block a login by itself, also while the bank is closed (LAU-05).

**Money.** Amounts are whole cents in the programs, the messages and the stores. No part of the software uses fractions for money.

**The clock.** Each program asks the lab for the time and never the computer or the database. The clock moves on when every running party has nothing left to do before the next time. It stops at each minute at which a rule wants something evaluated, at each window and at each due time. It never jumps over one. A party that is stopped as declared does not hold it. While a person or an agent works, the clock stands. Each of their actions then takes a declared length of time, and they can ask to wait until a time or an event. A session can therefore end, and a report can be late, but never because an agent thinks for long. If a program does not answer within a declared real time, the clock goes on without it, an alert goes out, and what depends on it is inconclusive. After the follow-up the clock goes on until the records are removed.

**Removing records.** The outside record accepts new entries and never a change. A separate role removes what has expired, in one recorded step (OPS-05).

**What the judge reads.** It uses a reader in front of each store that records each access and each refusal. The keys lie in the signing program, so no store that it reads holds one. It has its own description of the messages, written from [[Message-Contracts]] and not taken from the banks. This keeps a shared program error from hiding. It does not help if both sides read a rule wrongly in the same way.

**Faulty banks.** The controls that behave wrongly are separate versions of the bank program, each with one change. The normal bank has no switch for wrong behaviour. The service has one declared function, because a rehearsal wants it to hold back, double or leave out messages. It works only in a rehearsal and is refused in a real run. The bank cannot make a late answer, a wrong signature or an unknown ID on the check link. The network delays the answer or damages the signature. For a text that needs a right signature the lab brings the listed text, and the signer signs it, only in a rehearsal.

**One computer.** Whoever controls the computer can change every store. The borders between the parties are therefore a model of independence and no proof of it.

## Sources and limits

The pages were read on 31 December 2026. They describe the products and prove nothing about this design.

| Used for | Source | Limit |
|---|---|---|
| Transactions that behave as if they ran one after another, the need to repeat them, values that count only after the end, and counters that leave gaps | [PostgreSQL 18, Transaction isolation](https://www.postgresql.org/docs/18/transaction-iso.html) | Describes the product, not this design |
| Version 18.7, supported until November 2030. Version 19 came out on 19 November 2026 | [PostgreSQL, Versioning policy](https://www.postgresql.org/support/versioning/) | Version 19 is left aside because it is six weeks old. That is a judgement |
| One writer at a time | [SQLite, Write-ahead logging](https://www.sqlite.org/wal.html) | Holds for this mode of SQLite |
| A message stored together with the change, and the chance that it is sent twice | [Chris Richardson, Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html) | A described pattern and no measurement |
| A signature over a web request, the digest of its content, and the danger that somebody sends it again | [RFC 9421, sections 7.2.2 and 7.2.8](https://www.rfc-editor.org/rfc/rfc9421.txt) | The danger is the same for the recommended form. Only the kept message ID stops it |
| Runs that can be repeated with simulated time and faults | [FoundationDB, Simulation and testing](https://apple.github.io/foundationdb/testing.html), and [Unmesh Joshi, Deterministic simulation testing, 17 November 2026](https://martinfowler.com/articles/deterministic-simulation-testing.html) | Both also simulate their store. This design uses a real one, so two runs should agree in the books and not in the order of every inner step |
| Node.js 26, which runs TypeScript programs, supported until April 2029 | [Node.js, Evolving the release schedule](https://nodejs.org/blog/announcements/evolving-the-nodejs-release-schedule) | Says nothing about fitness for a bank |

Nothing was built or measured. How long a run takes is not known. Claims about effort are judgements.

## The rest of the design

1. [[First-Release-Architecture]]: the programs, the way between them, the start and the stop.
2. [[First-Release-Data]]: the tables, the changes of state and what counts together.
3. [[First-Release-Messages]]: the messages, their fields and what a repeat gets.
4. [[First-Release-Interface]]: the functions, each with its right.
5. [[First-Release-Judge]]: the run, the judge and its controls.
6. [[First-Release-Trace]]: each of the 131 rules with its part, its check and the place where it is seen.
