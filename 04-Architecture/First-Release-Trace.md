# Trace of the first release

Accepted by the owner on 31 December 2026, see [[Decision-Log]] · Last part of the technical design of [[First-Release]]. It lets nobody build, and nothing here has been tried.

This note follows each of the 131 rules that the release needs in full to the part that carries it out, to the check of the judge and to the place where it can be seen.

## How to read it

- **Part.** The numbers are those of [[First-Release-Parts]]. For STK-01 they come from [[First-Release-Supplement]]. [[First-Release-Architecture]] says which program holds each part, [[First-Release-Data]] where its facts are stored, and [[First-Release-Interface]] who may call it.
- **Checks.** The groups are those of [[First-Release-Judge]]. A rule can need several checks. The list with one line for each check is written before the judge is built and starts from this table.
- **Seen in.** The set-up, the rehearsal and the four runs are those of [[First-Run-Values]]. It names the place where the main case of the rule arises. *Its public cases* means that no run brings it about. 34 rules are of this kind. Case runs show them, as [[First-Release-Judge]] says. [[First-Release-Behaviour]] names the notes with these cases.

For three of them a run shows a part: the set-up sets the low mark of BOK-10, run 1 makes the comparison of CHK-10, and every run writes to the second place of SVC-03.

A rule seen in a run is not thereby tested in full. Its other public cases are played in the same way. A passed case shows that the software did what the case says, and not that the rule is right.

## The rules

| Group | Rule | Part | Checks | Seen in |
|---|---|---|---|---|
| Installing and opening a bank | SYS-01 | P18 | people, borders | set-up |
| Installing and opening a bank | SYS-02 | P3, P18 | people, time | set-up, run 3 |
| Installing and opening a bank | LAU-01 | P18 | order of steps, people | set-up |
| Installing and opening a bank | LAU-02 | P3, P18, Q1 | order of steps, people | set-up, run 3 |
| Installing and opening a bank | LAU-03 | P18 | people, order of steps | rehearsal |
| Installing and opening a bank | LAU-05 | P3, P18, Q1 | order of steps, words | set-up |
| Installing and opening a bank | LAU-06 | P18 | order of steps, records | rehearsal |
| Settings and rights | CFG-01 | P3 | order of steps, people | set-up |
| Settings and rights | CFG-02 | P3, Q1 | order of steps | run 3 |
| Settings and rights | CFG-03 | P3 | order of steps, borders | run 4 |
| Settings and rights | CFG-05 | P1 | people, borders | every run |
| Keys and links | KEY-01 | P19 | people | set-up |
| Keys and links | KEY-02 | P19 | people | set-up |
| Keys and links | KEY-03 | P9, P10, P19, Q2 | once, borders | rehearsal |
| Keys and links | LAU-04 | P18, P19 | order of steps, people | set-up |
| Two customers and their accounts | CUS-01 | P2 | people | set-up |
| Two customers and their accounts | CUS-02 | P2 | once, people | set-up |
| Login | CUS-03 | P2 | people | set-up |
| Login | CUS-04 | P2 | order of steps, people | set-up |
| Login | CUS-05 | P1, P2 | borders, time | set-up, run 4 |
| Login | CUS-06 | P1, P2 | time, borders | its public cases |
| The bank's own books and day | BOK-01 | P13 | money | run 1 |
| The bank's own books and day | BOK-02 | P13 | money, people | rehearsal, run 1 |
| The bank's own books and day | BOK-03 | P13, Q4 | money, people | set-up |
| The bank's own books and day | BOK-04 | P14 | money, time | every run |
| The bank's own books and day | BOK-05 | P14 | time | every run |
| The bank's own books and day | BOK-06 | P14, Q6 | money, time | every run |
| The bank's own books and day | BOK-07 | P12, P14 | time | its public cases |
| The bank's own books and day | BOK-08 | P14 | time | every run |
| The bank's own money | BOK-09 | P13 | money | run 1 |
| The bank's own money | BOK-10 | P13 | money, people | its public cases |
| What a person sees | SEE-01 | P1, P15 | borders | every run |
| What a person sees | SEE-02 | P15 | words | run 1 |
| What a person sees | SEE-03 | P15 | words | run 1 |
| What a person sees | SEE-04 | P15 | words | runs 1, 2 and 3 |
| What a person sees | SEE-05 | P15 | words | run 1 |
| What a person sees | SEE-06 | P15 | words | its public cases |
| Placing the order | R1 | P4 | order of steps | run 1 |
| Placing the order | R6 | P4 | order of steps | its public cases |
| Placing the order | ENT-07 | P5 | order of steps | run 1 |
| Placing the order | ENT-08 | P4 | order of steps | run 1 |
| Placing the order | ENT-09 | P4 | order of steps | runs 1 and 4 |
| Placing the order | ENT-10 | P7 | once, order of steps | run 1 |
| Placing the order | ACC-01 | P4 | order of steps, words | run 4 |
| Placing the order | ACC-02 | P7, P13 | money, once | run 1 |
| Placing the order | ACC-03 | P7 | money, order of steps | its public cases |
| Placing the order | ACC-05 | P9, P13 | money, once | its public cases |
| Placing the order | VOP-01 | P5 | words | run 1 |
| Placing the order | VOP-02 | P5 | words | its public cases |
| Placing the order | VOP-03 | P5 | words | rehearsal |
| Placing the order | VOP-04 | P5 | words | rehearsal |
| Placing the order | NCK-01 | P5 | order of steps, borders | run 1 |
| Placing the order | NCK-02 | P6 | borders, time | rehearsal, run 1 |
| Placing the order | NCK-03 | P5 | order of steps, words | run 1 |
| Placing the order | NCK-04 | P6, P19 | order of steps, people | set-up |
| Placing the order | NCK-05 | P5, P6 | time, people | rehearsal |
| What the customers read | INF-01 | P2 | words | set-up |
| What the customers read | NTC-01 | P15 | words | run 1 |
| What the customers read | NTC-02 | P15 | words, time | runs 1, 2 and 3 |
| What the customers read | NTC-03 | P15 | words | its public cases |
| What the customers read | NTC-04 | P15 | words, time | run 1 |
| What the customers read | NTC-05 | P15 | words, time | run 1 |
| What the customers read | NTC-06 | P15 | words | its public cases |
| Names and signs of crime | SUS-01 | P8 | order of steps, time | set-up, every run |
| Names and signs of crime | CHK-01 | P8 | order of steps | run 1 |
| Names and signs of crime | CHK-02 | P8 | order of steps, time | its public cases |
| Names and signs of crime | CHK-03 | P8 | order of steps, time | its public cases |
| Names and signs of crime | CHK-04 | P8 | time, people | its public cases |
| Names and signs of crime | CHK-05 | P8 | order of steps, time | its public cases |
| Names and signs of crime | CHK-06 | P8 | order of steps, time | its public cases |
| Names and signs of crime | CHK-07 | P8 | order of steps | its public cases |
| Names and signs of crime | CHK-08 | P8, P9 | money, time | its public cases |
| Names and signs of crime | CHK-09 | P8, P15 | words | its public cases |
| Names and signs of crime | CHK-10 | P12 | order of steps, money | its public cases |
| Names and signs of crime | CHK-11 | P12 | order of steps, money | its public cases |
| Names and signs of crime | CHK-12 | P12 | order of steps, time | its public cases |
| Messages | MSG-01 | P10, Q2 | order of steps | run 1 |
| Messages | MSG-02 | P7 | once | run 1 |
| Messages | MSG-03 | P9 | order of steps | run 1 |
| Messages | MSG-04 | P10 | borders | run 3 |
| Messages | MSG-05 | P11, Q5 | once, order of steps | run 2 |
| Messages | MSG-07 | P10, P12 | money, once | rehearsal |
| Messages | MSG-08 | P10, Q4 | words | run 1 |
| Messages | MSG-09 | P10, Q2 | once, order of steps | rehearsal |
| Messages | PRF-02 | P10 | order of steps | run 1 |
| Messages | PRF-03 | P10, Q4 | words | run 3 |
| The payment from the hold to its end | SCT-01 | P7 | time | run 1 |
| The payment from the hold to its end | SCT-02 | P7 | order of steps | its public cases |
| The payment from the hold to its end | SCT-03 | P9 | order of steps | run 1 |
| The payment from the hold to its end | SCT-04 | P11 | money, once, time | run 3 |
| The payment from the hold to its end | SCT-05 | P11, P12 | money, order of steps | runs 1 and 2 |
| The payment from the hold to its end | SCT-06 | P12 | money, once | rehearsal |
| The payment from the hold to its end | SCT-07 | P11 | money, time | its public cases |
| The payment from the hold to its end | SCT-08 | P7 | time | run 1 |
| The payment from the hold to its end | SCT-09 | P9 | order of steps | run 1 |
| The payment from the hold to its end | SCT-10 | P12 | time | run 1 |
| The payment from the hold to its end | SCT-11 | P11 | money, time | run 3 |
| The payment from the hold to its end | SCT-12 | P12 | money, time | rehearsal |
| The payment from the hold to its end | SCT-13 | P7 | words | its public cases |
| The payment from the hold to its end | SCT-14 | P11 | time, people | run 3 |
| The payment from the hold to its end | SCT-18 | P11 | money, once | its public cases |
| The payment from the hold to its end | SCT-21 | P11, Q5 | order of steps, once, time, operator task | both variants, run 2 |
| The service | CLR-01 | Q2 | once, order of steps | run 1 |
| The service | CLR-02 | Q3 | money, order of steps | its public cases |
| The service | CLR-04 | Q3 | money, once | run 1 |
| The service | CLR-05 | Q2, Q8 | order of steps, time | run 3 |
| The service | CLR-06 | Q4, Q5 | once, time | run 2 |
| The service | CLR-07 | Q3, Q7 | time | every run |
| The service | CLR-08 | Q3 | money, once | rehearsal |
| The service | SVC-01 | Q7 | order of steps, people | set-up |
| The service | SVC-02 | P3, Q1 | people, order of steps | set-up |
| The service | SVC-03 | P3, Q7 | order of steps, records | its public cases |
| The service | SVC-04 | Q8 | time, people | rehearsal |
| The service | SVC-05 | Q7 | order of steps, people | every run |
| The service | SVC-06 | Q6 | money, numbers | every run |
| The service | SVC-07 | P12, P14 | time | run 2 |
| The service | SVC-08 | P10, Q4 | words | run 3 |
| A missing or doubtful result | REC-01 | P11 | once | its public cases |
| A missing or doubtful result | REC-05 | P11 | money, once, time | run 2 |
| A missing or doubtful result | REC-07 | P14 | order of steps, time | its public cases |
| A missing or doubtful result | REC-08 | P11, P16 | time | its public cases |
| Events handed to a person | HND-01 | P16 | order of steps, time | its public cases |
| Events handed to a person | HND-02 | P16 | time | its public cases |
| Events handed to a person | HND-03 | P16 | people, time | its public cases |
| Events handed to a person | STK-01 | P9, P10, P11, P12, P14, P16, P19, Q2, Q3, Q4, Q5, Q6, Q8 | once, order of steps, time, people, money | its public cases |
| Evidence for the judge | OPS-01 | P17 | order of steps, numbers | every run |
| Evidence for the judge | OPS-02 | P17 | once, records | runs 1 and 2 |
| Evidence for the judge | OPS-03 | P16 | time | run 2 |
| Evidence for the judge | OPS-04 | P17 | numbers, records | every run |
| Evidence for the judge | OPS-05 | P17 | borders | run 4 |
| Evidence for the judge | OPS-06 | P17 | records, time | run 2 |

## The usual faults

[[First-Release-Behaviour]] lists faults that a design must place. This table says where each one goes.

| Fault | Where the design answers it |
|---|---|
| The answer to an order is lost | The order key, **The answers to an order** in [[First-Release-Interface]] |
| No answer about the name in time | The table of the check link under **Receiving** in [[First-Release-Messages]] |
| A check does not work, or FR cannot compare the name of the payer | The table *Checks*, the second test and the way into suspense under **What counts together** in [[First-Release-Data]] |
| BE stops after the debit and before the delivery | **The uncertain moment** in [[First-Release-Architecture]] |
| The service stops during a pass | One transaction for each item, and **Start and stop** in [[First-Release-Architecture]] |
| A message comes twice or with a wrong key | The tests under **Receiving** in [[First-Release-Messages]] |
| An e-mail comes back | The post and the duty to send a letter, **When something fails** in [[First-Release-Architecture]] |
| The records cannot be written, or a bank starts with an older copy | The desk, **When something fails** and **Start and stop** in [[First-Release-Architecture]] |
| A login is lost, a key may be in other hands, or a death or a complaint is reported | The functions *report a login*, *read the list after a reported key* and *record an event* in [[First-Release-Interface]] |

## What is still open

- Nothing has been built, so no time, size or cost has been measured.
