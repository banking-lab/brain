# Architecture of the first release

Proposal · 2026-12-31 · Second part of the technical design of [[First-Release]]. It builds on [[First-Release-Design-Choices]], lets nobody build, and nothing here has been tried.

This note says which programs there are, what each may reach, how one payment passes through them, and how each party starts and stops. [[First-Release-Parts]] says what each part must do. A rule comes before both.

## The programs

Each bank has the programs of the first table. BE and FR run the same release with other settings, keys and stores.

| Program of a bank | Does | Parts it carries out |
|---|---|---|
| Bank | Holds the rules and the books. The only program that changes the store. Makes each event with its number and reports the number to the independent count. Offers the functions for screens and programs, and serves the screens | P1 to P16 and P18. Of P17 the making of an event. Of P19 the proposal, the approval, the list of keys, the confirmation over the second path and the link check |
| Courier | Delivers what the bank program hands to it and hands over what arrives. Decides nothing and has no way into the store | The way of P9, P10 and P15 |
| Recorder | Enters each event in the outside record, strictly by number, and tells the bank program how far it is | Of P17 the entry outside |
| Signer | Creates and holds the secret keys and signs stored messages | Of P19 the secret part |
| Desk | Works without the store. Takes reports, blocks and denials while the records of the bank are lost or cannot be read or written. A closed bank takes them itself (LAU-05). Keeps the outage record. Watches the signs of life of the other programs and sends the alerts when one stops | The outage record of OPS-01, the list of [[Bank-Start]], and of P16 the alerts that the bank program cannot send |
| Remover | Deletes what has expired, everywhere. It records this in the place of the desk, and in the end with the count, which holds no content | Of P17 the removal |

A bank has three places for its data, each with its own keeper: the store, the outside record, and the place of the desk. A *keeper* runs a database for the lab. It is no administrator of the bank in the sense of [[Bank-Administrators]].

The service has the same programs with other contents. Its main program carries out Q1 to Q8, and P1 and P16 for its three people. Its recorder writes to the second place of SVC-03. Its desk has no list to enter at a start.

| Program of the lab | Does |
|---|---|
| Clock | Holds the one time and moves it on |
| Network | Carries each message between the parties. Loses, delays or changes one only as the run declares, and records it. In a rehearsal it also makes the wrong messages that no bank can make |
| Second path | Carries what two people of two parties tell each other. It uses neither the network nor a key of a link |
| Provider, one for each party | Says whether each element of a sign-in was right, and blocks a login |
| Post | Delivers or loses each e-mail and each letter as declared, and gives the proof |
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
| Browser of the staff | Desk | A report, a block or a denial that the bank program cannot take |
| Bank or service | Its store, signer, provider, courier, recorder and desk, and the count | Its work, the comparison at a start, the list of the desk |
| Courier | Bank or service of its party, the network, the post | Taking and delivering messages |
| Recorder | Its store, reading only, and the outside record | Entering events |
| Desk | Its own place, its provider, the other programs of its party, and a telephone of the lab for alerts | Blocks, reports, signs of life and alerts |
| Reader | The store, the outside record and the place of the desk of its party. It only reads, and keeps its own record of each access at the lab | The judge |
| Remover | The same three places, every copy, the records of the lab with the pictures and the plan, the working copy of the judge, and the count | Removing what has expired, and telling the count that it did |
| Network | The couriers of all three parties | Carrying messages |
| Second path | The screens of two people of two parties | Fingerprints, words and findings |
| Director | The programs that it starts and stops, the interface, and the clock, network, provider and post | Carrying out the plan of the run |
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
| 4 | BE, one transaction | Reads that nothing stops the order and that the signer has a current key. Ends the hold, debits Anna, owes €50 to the service, stores the instruction with its last window and the duty to send the second notice. Outside |
| 5 | BE, one transaction | The signer signs the stored bytes. The bank tests again that the last window has not passed and that nothing holds the delivery. It records *about to send* as an event of its own. Outside. Only now the courier gets the message and sends it once |
| 6 | Service, one transaction for each | Stores the bytes with the time of the receipt, checks signature, member and item, and confirms the receipt only if the signature passed. Puts the item in the queue. In the second place |
| 7 | BE, one transaction | Records that the receipt is proven |
| 8 | Service, one transaction for each item | At 12:00 settles with one settlement ID, changes both positions and stores the item for FR and the advice for BE. In the second place, and only then sent |
| 9 | Service, one transaction after the pass | Makes one statement for each bank, also after a pass without an item |
| 10 | FR, one transaction for each | Checks the item, compares the payer with the freeze lists, credits Marc with the duty to send his notice. Outside |
| 11 | BE, one transaction for each | On the advice ends what it owes against the settlement account. Compares the statement. Outside |

**The uncertain moment.** A message has one of four marks: *ready*, *about to send*, *receipt proven* and *proven not left*. Between *about to send* and the proven receipt nobody knows whether it left. An instruction may then have left and is asked about under SCT-21. While it is *ready*, it is proven that it has not left. If the network refuses a message in words, this is a proof too. Silence never is.

*About to send* stands outside before the message leaves. An older copy of the store that lacks this mark therefore differs from the outside record, and the bank stays closed instead of sending again.

**If the outside record cannot be written.** [[First-Run-Values]] lets payments under way, receipts and blocks go on. The bank program then allows its own steps 3, 4, 5, 7, 10 and 11 without the entry, records that it did so, and the recorder catches up in order. In step 5 it first writes *about to send* to the desk, so that an older copy of the store is still found out. The service has no such exception. SVC-03 lets it tell no result before the second place has the number. New orders and sign-ins of customers stop.

## Steps that wait for a time

The bank and the service keep one list of due steps in the store. Each entry names its rule, its item and its time. At one instant the order is: record what arrived, apply holds and blocks, work on what arrived, then do the due steps in the order of their numbers. A pass at 12:00 therefore includes an item that arrived at 12:00. A step that is done twice changes nothing, because it looks at the state of its item first.

A program is ready when no step is due, nothing waits to be worked on and the recorder has entered everything or reports that it cannot. The clock moves on when every running program is ready, also the network and the post, and when as many messages have arrived, been lost or been held back as were sent.

Three things stay hidden and are looked at in another way:

- *A step that the software forgot.* It is on no list. The judge works out each due time from the rules.
- *Slow software.* The clock stands while a program works. A step *at once* and the five seconds of a name check are therefore always in time, unless the run declares a delay. The release shows the order of steps and not their speed.
- *A program that hangs.* If it does not answer within a declared real time, the desk reports a fault, the clock goes on without it, and the alert follows OPS-03. What depends on it is inconclusive.

## Start and stop

The programs of one party start and stop as one. If one of them starts again, the whole party takes a new number. The store, the outside record, the signer, the network and the post keep the highest number and refuse a lower one.

| Step | A bank | The service |
|---|---|---|
| 1 | Compares the store with the outside record, as **Starting again** in [[Bank-Start]] says, and with each mark *about to send* that the desk holds | Compares its last number with the second place (SVC-03) |
| 2 | Enters outside what only the store has. In every other difference, or if one of them cannot be read, it stays closed | Stays closed if the store is older or one of them cannot be read |
| 3 | Enters the new number outside first and then in the store | The same with the second place |
| 4 | Enters the list of the desk: reports, blocks and denials | Has no list |
| 5 | Opens its exits and does its duties. If it was open before, it is open again. If it was closed, it stays closed until LAU-01 is met | Runs a missed window of the same day in order, and then goes on |

## When something fails

| What fails | What happens |
|---|---|
| The store cannot be written | Every change stands in one transaction with its event, so nothing is booked, accepted or confirmed. The service repeats its notices and statements. An instruction, a Return and a question about a name are not repeated, as [[First-Release-Design-Choices]] says. Customers cannot sign in or order. The desk takes reports, blocks the login at the provider and keeps the outage record for answers that change nothing. Its list is entered as soon as the store works again. Time limits go on |
| The outside record cannot be written | As said under **If the outside record cannot be written**. At a start the bank stays closed |
| The store is lost or older than the outside record, or the outside record is lost | The bank stays closed and people answer over the second path. It can start only if the newest undamaged store is found (LAU-06) |
| The signer | Before step 4 no payer is debited and the order waits. After step 4 the instruction stays *ready*. Once its last window has passed, the money goes back once (SCT-04) |
| The network | An instruction that is *ready* waits until its last window, one that is *about to send* is uncertain. A name check ends as *not checked* (VOP-04). Questions stay due |
| The provider | An alert goes out. Nobody can sign in and nobody can authorise an order. Open sessions end at their time. A report still blocks a login (CUS-05, CUS-06) |
| The clock | Nothing that needs a time is done. A block is made all the same, with its time marked as unknown. The run ends as inconclusive |
| The count | Work goes on with an alert. The time since its last confirmation is unproven (OPS-04) |
| The post | The notice stays due. A failed e-mail is followed by a letter as NTC-05 says |
| The courier, the recorder or the desk | The whole party starts again with a new number. While the desk is down, the bank program sends the alert |
| The same message arrives twice | The recorded state is answered, and nothing is done again |
| A damaged message | It is isolated and not confirmed |

## Rights in a store

| User of the database | May |
|---|---|
| Bank or service program | Add to every table. Change only what [[First-Release-Data]] marks as changeable. It can change or delete no booking, no event and no stored message |
| Recorder and reader | Read. The reader sees no proof, code or secret. It writes nothing into a place of a party |
| Remover | Read the table of periods and holds, delete what has expired, and add a line for it at the desk. It changes no such line |
| Keeper of the store | Everything. A change by the keeper shows only against the outside record, which has another keeper |

The database itself refuses a set of bookings whose sum is not zero, a second booking of the same kind for one payment, unless it is a correction that names the wrong one, and an account of a customer below zero. The store of the service also refuses a second settlement of an item. A bank keeps two results that contradict each other, because SCT-18 and REC-07 need both. This holds even if the bank program has a mistake. [[First-Release]] leaves overdrafts out, so no customer account needs a value below zero.

## What this design does not show

- Whoever controls the computer controls everything on it. The borders above are settings of one computer.
- One program does the steps of a party one after another. This says nothing about a bank with many customers.
- A second place on the same computer proves nothing about a fire or the loss of a building.
