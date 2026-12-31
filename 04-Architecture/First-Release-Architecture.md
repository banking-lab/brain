# Architecture of the first release

Accepted by the owner on 31 December 2026, see [[Decision-Log]] · Second part of the technical design of [[First-Release]]. It builds on [[First-Release-Design-Choices]], lets nobody build, and nothing here has been tried.

**A new version is proposed.** On the same day the owner gave [[Design-Principles]]. They change the list of programs and the way from a page to the bank here. [[Platform-Architecture]] opens the new version, and [[Platform-Changes]] lists each change. This text stands as it was accepted until the owner decides.

This note says which programs there are, what each may reach, how one payment passes through them, and how each party starts and stops. [[First-Release-Parts]] says what each part must do. A rule comes before both.

## The programs

Each bank has the programs of the first table. BE and FR run the same release with other settings, keys and stores.

| Program of a bank | Does | Parts it carries out |
|---|---|---|
| Bank | Holds the rules and the books. The only program that changes the store. Makes each event with its number and reports the number to the independent count. Offers the functions for screens and programs, and serves the screens | P1 to P16 and P18. Of P17 the making of an event. Of P19 the proposal, the approval, the list of keys, the confirmation over the second path and the link check |
| Courier | Delivers what the bank program hands to it and hands over what arrives. Decides nothing and has no way into the store | The way of P9, P10 and P15 |
| Recorder | Enters each event in the outside record, strictly by number, and tells the bank program how far it is | Of P17 the entry outside |
| Signer | Creates and holds the secret keys and signs stored messages. Only in a rehearsal it also signs the texts that the plan lists by their check value, such as one that names another sender (LAU-03). A real run refuses this | Of P19 the secret part |
| Desk | Works without the store. Takes reports, blocks, denials, restrictions of an account and whatever else a refund under EXC-07 needs while the records of the bank are lost or cannot be read or written. A closed bank takes them itself (LAU-05). Keeps the outage record. Watches the signs of life of the other programs and sends the alerts when one stops | The outage record of OPS-01, the list of [[Bank-Start]], and of P16 the alerts that the bank program cannot send |
| Remover, one for each of the three places | Deletes in its own place what has expired. It can delete nothing in another place. It reads the list of periods and holds at the desk, leaves a line there that it cannot change, and in the end with the count, which holds no content | Of P17 the removal |

A bank has three places for its data, each with its own keeper: the store, the outside record, and the place of the desk. A *keeper* runs a database for the lab. It is no administrator of the bank in the sense of [[Bank-Administrators]].

The service has the same programs with other contents. Its main program carries out Q1 to Q8, and P1 and P16 for its three people. Its recorder writes to the second place of SVC-03. Its desk takes what one of its people writes down while the service is closed or its store cannot be read: a report about a key, and a confirmation, a request to cancel or a question that a bank says over the second path. A second person confirms each of the last three (STK-01).

| Program of the lab | Does |
|---|---|
| Clock | Holds the one time and moves it on |
| Network | Carries each message between the parties. Loses, delays or changes one only as the run declares, and records it. In a rehearsal it also delivers the declared wrong messages. It has no key of a party |
| Second path | Carries what two people of two parties tell each other. It uses neither the network nor a key of a link |
| Provider, one for each party | Says whether each element of a sign-in was right, and blocks a login |
| Post | Delivers or loses each e-mail, each letter and each call that brings an alert, as declared, and gives the proof |
| Reader, one for each party | Lets the judge read, and keeps a record of each access and each refusal at the lab. It never shows a proof, a code or a secret (OPS-05). The lab supplies it, so that a bank cannot leave something out |
| Count | Holds the independent number and count of each party |
| Director | Reads the plan of the run, starts and stops programs, and plays customers and staff through the same screens and functions as anybody else. As *test caller* it also asks what no screen would ask, for example for a thing that does not exist, and plays the public cases of the rules |

The judge stands outside all of them. It has a note of its own.

## Who may reach whom

A connection that is not in this table does not exist.

| From | To | For |
|---|---|---|
| Browser, or a program of the staff | Bank or service | The functions of the interface |
| Browser of a customer or of the staff | The provider of the same party | Showing both elements for a sign-in or a consent. A program never does this |
| Program of the staff that belongs to a run | Director | Asking to go on until a time |
| Browser of the staff | Desk | A report, a block, a denial, a restriction of an account or whatever else a refund under EXC-07 needs, if the bank program cannot take it. While the store must not be used, also the finding of LAU-06, the words said to the others, and N28. At the service a report about a key, a confirmation, a request to cancel and a question of a bank |
| Bank or service | Its store, signer, provider, courier, recorder and desk, and the count | Its work, the comparison at a start, the list of the desk |
| Courier | Bank or service of its party, the network, the post, and the desk of its party | Taking and delivering messages, and keeping arrivals while the main program or the store is down |
| Recorder | Its store, reading only, and the outside record | Entering events |
| Desk | Its own place, its provider, the other programs of its party, and the post for the calls of an alert and, while the store must not be used, for the letter N28 | Blocks, reports, signs of life and alerts |
| Reader | The store, the outside record and the place of the desk of its party. It only reads, and keeps its own record of each access at the lab | The judge |
| Each remover | Its own place with its copies, the desk to read the list of periods and holds and to add its line, and the count | Removing what has expired, and telling the count that it did |
| Remover of the lab | The records of the lab with the pictures and the plan, and the working copy of the judge | The same for the lab. It reaches no place of a party |
| Network | The couriers of all three parties | Carrying messages |
| Second path | The screens of two people of two parties | Fingerprints, words and findings |
| Director | The programs that it starts and stops, the interface, and the clock, network, provider and post. At the start it gives each party its own part of the declarations. Only in a rehearsal it brings the listed texts to a signer | Carrying out the plan of the run |
| Judge | The readers, the logs of the programs, and the records of the readers, clock, network, second path, provider, post, count, director and keepers | Its verdict |
| Every program | The clock | Asking for the time |

No program of a party reaches a store, a signer or a provider of another party. No program of the lab except the reader reaches a store. For the rehearsal that starts from an older copy, the keeper of the store makes the copy and puts it back at the declared times. Both are recorded.

## One payment through the programs

This is run 1. *Outside* means that the recorder has entered the event in the outside record. Nobody is told anything of a step before that.

| Step | Where | What |
|---|---|---|
| 1 | BE and FR | BE asks FR for the name over the check link and shows Anna the answer. Nothing is held |
| 2 | BE, one transaction | The function *order* checks the session and the gates. It records the acceptance, the time, the day of receipt, one hold and the duty to send the first notice. Outside. Anna gets her answer |
| 3 | BE, one transaction for each | The results of the three checks. Outside |
| 4 | BE, one transaction | Reads that nothing stops the order, that the signer has a current key and that neither key of the link is stopped. Ends the hold, debits Anna, owes €50 to the service, stores the instruction with its last window and the duty to send the second notice. Outside |
| 5 | BE, one transaction | The signer signs the stored bytes. The bank tests again that the last window has not passed, that its own key is not stopped and that nothing else holds the delivery. A report about the key of the service alone does not hold an instruction that was stored before it. It records *about to send* as an event of its own. Outside. Only now the courier gets the message and sends it once |
| 6 | Service, one transaction for each | Stores the bytes with the time of the receipt, checks signature, member and item, and confirms the receipt only if the signature passed. Puts the item in the queue. In the second place |
| 7 | BE, one transaction | Records that the receipt is proven |
| 8 | Service, one transaction for each item | At 12:00 settles with one settlement ID, changes both positions and stores the item for FR and the advice for BE. In the second place, and only then sent |
| 9 | Service, one transaction after the pass | Makes one statement for each bank, also after a pass without an item |
| 10 | FR, one transaction for each | Checks the item, compares the payer with the freeze lists, credits Marc with the duty to send his notice. Outside |
| 11 | BE, one transaction for each | On the advice ends what it owes against the settlement account. Compares the statement. Outside |

**The uncertain moment.** A message has one of four marks: *ready*, *about to send*, *receipt proven* and *proven not left*. Between *about to send* and the proven receipt nobody knows whether it left. An instruction may then have left and is asked about under SCT-21. While it is *ready*, it is proven that it has not left. If the network refuses a message in words, this is a proof too. At a new start the network first gets the new number, so nothing of an older start can leave any more. If it then says that it never took a message, this proves that it did not leave. Silence never proves it.

*About to send* stands outside before the message leaves. An older copy of the store that lacks this mark therefore differs from the outside record, and the bank stays closed instead of sending again.

**If the outside record cannot be written.** [[First-Run-Values]] lets payments under way, receipts, blocks and refunds that are due go on. The bank program then allows its own steps 3, 4, 5, 7, 10 and 11 as well as a refund that is due under EXC-07 or SCT-18 and the request to cancel under HND-02 without the entry, records that it did so, and the recorder catches up in order. The desk notes when this outage began and ended. It ends only when the recorder has entered everything. In step 5 the bank first writes *about to send* to the desk, with the ID of the message and the number and ID of the event that it announces, so that an older copy of the store is still found out. The service has no such exception. SVC-03 lets it tell no result before the second place has the number. New orders and sign-ins of customers stop. A notice of a step that went on in this way leaves only after its event stands outside. If its day has passed by then, it carries the line *late*.

## Steps that wait for a time

The bank and the service keep one list of due steps in the store. Each entry names its rule, its item and its time. At one instant the order is: record what arrived, apply reports about a key, holds and blocks (a report that is entered after a message of the same instant was tested gets the next millisecond), work on what arrived, then do the due steps in the order of their numbers. A step that is done twice changes nothing, because it looks at the state of its item first.

**Two rounds in each instant.** First every program works on what arrives, until nothing is on the way any more. Only then the due steps of this instant start, a pass of the service before everything else. What leaves in the second round arrives one millisecond later. A pass at 16:00 therefore includes every item that the service recorded in the first round, in each run in the same way (CLR-07). What a due step of 16:00 sends comes too late for it.

**When the clock moves on.** Each program gives one of three answers:

- *Ready.* No step is due and nothing waits to be worked on. What the desk keeps while the main program is down does not hold the clock.
- *Working.* The clock waits.
- *Blocked by a named fault,* for example a store that cannot be written. The clock goes on as if it were ready. The step that failed is tried again every minute until its last time, and never twice in the same instant.

The network ends each try of a message with *delivered to the store*, *kept at the desk*, *lost*, *held until a time*, *refused before it was taken* or *not deliverable*. It refuses a message if the courier of the other side is already stopped. If only the main program or the store is down, the courier keeps each arrival with its time at the desk and gives no receipt over the link. The entry at the desk is the recorded receipt, and its time counts for a window, for a stopped key and for a late pass (CLR-07). At the start the reports written down at the desk are entered first and then these arrivals (STK-01). *Not deliverable* is one that it took and that the other side then could not store. Every one of these lets the clock go on. *Not deliverable* and *lost* are known only to the lab. The sender learns nothing from them.

A person or an agent works only between an answer and the next call. The clock waits then. While a call is open it follows the programs, so the five seconds of a name check can pass.

Three things stay hidden and are looked at in another way:

- *A step that the software forgot.* It is on no list. The judge works out each due time from the rules.
- *Slow software.* The clock stands while a program works. A step *at once* and the five seconds of a name check are therefore always in time, unless the run declares a delay. The release shows the order of steps and not their speed.
- *A program that hangs.* If it does not answer within a declared real time, the desk reports a fault, the clock goes on without it, and the alert follows OPS-03. What depends on it is inconclusive.

## Start and stop

The programs of one party start and stop as one, except that the courier and the desk go on while the main program or the store is down. If one of them starts again, the whole party takes a new number. The store, the outside record, the desk, the count, the signer, the network and the post keep the highest number and refuse a lower one. *Refused because older* is no outage. The program that gets this answer ends at once.

| Step | A bank | The service |
|---|---|---|
| 1 | Takes a number above the highest that the store, the outside record and the five places after this know, and gives it first to its courier, which drops every message that it has not handed over and takes none from an older start. Then to the network, the signer, the post, the desk and the count. From then on nothing of an older start can leave. Compares the store with the outside record, as **Starting again** in [[Bank-Start]] says, with the number at the count, and with each mark *about to send* that the desk holds | Takes the next number in the same way. Compares its last number with the second place (SVC-03) |
| 2 | Enters outside what only the store has. In every other difference, or if one of them cannot be read, it stays closed | Stays closed if the store is older or one of them cannot be read |
| 3 | Enters the new number outside first and then in the store | The same with the second place |
| 4 | Enters the list of the desk: reports, blocks, denials, restrictions of an account and whatever else a refund under EXC-07 needs. Each line has an ID, so none is entered twice. Then the arrivals that the desk kept, each arrival ID once. Until then every new arrival goes to the desk too, and none is worked on. Then the desk ends both lists and sends every further caller and message to the bank, in one step that both confirm. Then the bank asks the network about each uncertain message of an older start | The same, each line with the time that was written down. No pass runs before the desk has handed over |
| 5 | Opens its exits only after step 4 is confirmed, and does its duties. If it was open before, it is open again. If it was closed, it stays closed until LAU-01 is met | Runs a missed window of the same day in order. After midnight it first works on the requests to cancel and then rejects each item whose last window has passed. Then it goes on |

**The count at a start.** The count hears of an event only after the store has it.

- If the count is higher than the store, the store is an older copy, also if the outside record agrees with it. The bank stays closed. This finds a copy from the time when the outside record could not be written.
- If the count is lower, it is only late.
- If the desk notes an outage of the outside record that had not ended, and the count cannot be read, the bank stays closed.
- If the desk holds a mark *about to send* whose event neither the store, the outside record nor the count has, this proves nothing yet, because the count can be a second late. After the network has the new number in step 1, and before step 2 decides, the bank asks it about the message. If the network never took it, the program stopped before it stored the event. The mark is closed and the bank goes on. If the network took it, the store is an older copy, and the bank stays closed. Without an answer it stays closed until there is one.

**If the store must not be used,** the desk takes over what LAU-06 still asks for: the finding of two people, the last proven time, the state *closed because of its records*, the alert and the words that are said to the others. The two people sign in at the desk through the provider of their bank.

## When something fails

| What fails | What happens |
|---|---|
| The store cannot be written | Every change stands in one transaction with its event, so nothing is booked, accepted or confirmed, and payments under way wait. Nothing is lost by this, and [[First-Release-Design-Choices]] names it to the owner. The service repeats its notices and statements. An instruction, a Return and a question about a name are not repeated, as [[First-Release-Design-Choices]] says. Customers cannot sign in or order. The desk takes reports, restrictions of an account and what a refund under EXC-07 needs, blocks the login at the provider and keeps the outage record for answers that change nothing. As soon as the store works again its list and the arrivals are entered as in step 4 of a start. Before the desk has handed over no message leaves, no arrival is worked on, no refund and no pass runs (LAU-05). Time limits go on |
| The outside record cannot be written | As said under **If the outside record cannot be written**. At a start the bank stays closed |
| The store is lost or older than the outside record, or the outside record is lost | The bank stays closed and people answer over the second path. It can start only if the newest undamaged store is found (LAU-06) |
| The signer | Before step 4 no payer is debited and the order waits. After step 4 the instruction stays *ready*. Once its last window has passed, the money goes back once (SCT-04) |
| The network | An instruction that is *ready* waits until its last window, one that is *about to send* is uncertain. A name check ends as *not checked* (VOP-04). Questions stay due |
| The provider | An alert goes out. Nobody can sign in and nobody can authorise an order. Open sessions end at their time. A report still blocks a login (CUS-05, CUS-06) |
| The clock | Nothing that needs a time is done. A block is made all the same, with its time marked as unknown. The run ends as inconclusive |
| The count | Work goes on with an alert. The time since its last confirmation is unproven (OPS-04) |
| The post | The notice stays due. A failed e-mail is followed by a letter as NTC-05 says |
| The courier, the recorder or the desk | The whole party starts again with a new number. While the desk is down, the bank program sends the alert |
| A key of a payment link is reported | The key stops at the recorded time of the report. The service isolates what it receives from then on and goes on with the rest. What it received before keeps its result. Within 30 minutes it gives the owner the list of what the key signed, so that a forged item can be cancelled before its window. If it is a key of the service, results go to this bank over the second path. In both cases this bank takes new orders, and they wait with their hold until their last window. A Return waits in the same way, also one that was stored before the report, and its money stays in suspense. For a stopped key this goes before the refusal that KEY-03 gives a link without a current key (HND-01, STK-01). Its questions are asked by two operators over the second path. The service gets no receipt from it, and the alert after four hours is expected unless somebody asks with W18 (STK-01) |
| The same message arrives twice | The recorded state is answered, and nothing is done again. If its key is stopped by then, the second one is isolated and gets no answer (STK-01) |
| A damaged message | It is isolated and not confirmed |

## Rights in a store

| User of the database | May |
|---|---|
| Bank or service program | Add to every table. Change only what [[First-Release-Data]] marks as changeable. It can change or delete no booking, no event and no stored message |
| Recorder and reader | Read. The reader sees no proof, code or secret. It writes nothing into a place of a party |
| Remover | A user of its own for each place. Read the list of periods and holds at the desk, delete in its own place what has expired, and add a line for it at the desk. It changes no such line. The user for the store has no right in the outside record, and the other way round |
| Keeper of the store | Everything. A change by the keeper shows only against the outside record, which has another keeper |

The database itself refuses a set of bookings whose sum is not zero, money that would be given back or credited twice for one payment, and an account of a customer below zero. [[First-Release-Data]] has the full list under **What the database refuses by itself**. The store of the service also refuses a second settlement of an item. A bank keeps two results that contradict each other, because SCT-18 and REC-07 need both. This holds even if the bank program has a mistake. [[First-Release]] leaves overdrafts out, so no customer account needs a value below zero.

## What this design does not show

- Whoever controls the computer controls everything on it. The borders above are settings of one computer.
- One program does the steps of a party one after another. This says nothing about a bank with many customers.
- A second place on the same computer proves nothing about a fire or the loss of a building.
