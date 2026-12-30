# First release

Proposed list · 2026-12-30. The owner decided to design this release before the rest, see [[Decision-Log]]. That decision chose the order of work. It approved no rule, and nothing here lets anybody build. This note says which rules the release needs, so that their approval can be counted.

## What the release does

Two banks, BE and FR, run the same software, each with its own store, login service and staff. One simulated service settles ordinary euro transfers. Two made-up customers each have a login and money at the start. Four things happen.

1. *A payment.* The customer of BE pays the customer of FR.
2. *A lost confirmation.* The payment settles, but BE does not hear of it. The service can answer before the end of the next business day.
3. *A rejection.* The service rejects the payment, and the payer has the money back.
4. *A denied access.* A login of one bank opens nothing at the other.

**Not in it.** MA, instant payments, international payments, businesses, joint accounts, standing orders, daily service over months, strangers who open an account, tokens and blockchains. The owner also left overdrafts, direct debits, cards, cash and the deposit guarantee out of the first version.

## How far the rules are

Run `python3 -B scripts/release.py`. It reads the list below and prints how many of these rules are approved now. With `--rules` it prints the state of each rule. The state is worked out from [[Decision-Log]] and [[Coverage-Matrix]] and is not written here, because it would soon be wrong.

- *Approved* means that the owner approved the present text, and that the check of readiness still passes.
- *Open for review* means that no open legal question stands in the way. The rule still needs an independent review and the owner.
- *Held up* means that the rule, or a rule that it builds on, waits for an open question in [[Knowledge-Gaps]].

The share says nothing about the design or about work on rules that are missing. **What no rule covers yet** lists those.

## The list

*In full* means that the rule speaks in one of the four runs or while the two banks are set up, or that its own answer is needed if something small goes wrong. *Recognised* means that the event can happen, but the release does not handle it to the end. It is enough that the software notices it, stops safely and gives it to a person.

| Part | In full | Recognised |
|---|---|---|
| Installing and opening a bank | SYS-01 SYS-02 SYS-03 SYS-04 SYS-08 SYS-09 | SYS-05 |
| Settings and rights | CFG-01 CFG-02 CFG-03 CFG-05 | CFG-04 CFG-06 CFG-07 |
| Keys and links | KEY-01 KEY-02 KEY-03 KEY-04 KEY-07 KEY-08 | KEY-05 KEY-06 |
| Two customers and their accounts | OPN-02 OPN-04 OPN-08 OPN-09 | OPN-11 ACC-08 ACC-09 ACC-13 ACC-15 ACC-16 ACC-17 ACC-18 |
| Login | FLG-01 FLG-02 FLG-03 LGN-04 LGN-05 | FLG-04 FLG-05 FLG-07 LGN-01 LGN-02 LGN-03 |
| The bank's own books | OWN-01 OWN-02 OWN-03 BKS-01 BKS-02 | OWN-04 BKS-04 DAY-01 DAY-02 |
| The bank's own money | | LIQ-01 LIQ-02 LIQ-03 LIQ-06 LIQ-07 |
| What a person sees | VEW-01 VEW-02 VEW-03 VEW-04 VEW-05 VEW-06 | |
| Placing the order | R1 R6 ENT-07 ENT-08 ENT-09 ENT-10 ACC-01 ACC-02 ACC-03 ACC-05 VOP-01 VOP-02 VOP-03 VOP-04 | |
| What the customers read | INF-01 INF-03 INF-04 INF-05 INF-06 INF-09 | INF-10 CPL-01 |
| Names and signs of crime | SUS-04 SUS-12 | SUS-02 SUS-03 SUS-05 SUS-07 SUS-08 SUS-09 SUS-10 SUS-11 |
| Messages | MSG-01 MSG-02 MSG-03 MSG-04 MSG-05 MSG-07 MSG-08 MSG-09 PRF-02 PRF-03 | |
| The payment from the hold to its end | SCT-01 SCT-02 SCT-03 SCT-04 SCT-05 SCT-06 SCT-07 SCT-08 SCT-09 SCT-10 SCT-11 SCT-12 SCT-13 SCT-14 SCT-18 SCT-20 SCT-21 | SCT-15 SCT-16 SCT-17 SCT-19 SCT-22 ACC-25 ACC-26 ACC-27 ACC-28 |
| The service | CLR-01 CLR-02 CLR-04 CLR-05 CLR-06 CLR-07 CLR-08 | |
| A missing or doubtful result | REC-01 REC-05 REC-07 REC-08 | EXC-01 EXC-07 WAP-04 |
| Evidence for the judge | OPS-01 OPS-02 OPS-03 OPS-04 OPS-05 OPS-06 | OPS-07 |

An independent reader made this list from the notes, step by step, without having seen another one. The author then checked it against [[First-Payment]] and the texts of the rules, and kept it whole.

## Why rules are held up

On 30 December 2026 the script named 35 held-up rules in the middle column. **None of them contains an open question.** Each builds on a rule about something outside this release. SUS-12, for example, waits for a Moroccan rule, INF-04 for instant payments, and the login for changed limits. More legal research would therefore not free them soon, but a smaller text can.

[[Payment-Exception-Basics]] and [[Account-Change-Basics]] show how. The clear part of a rule becomes a rule of its own with the same result, and names what it leaves to the full rule. Then the clear part can be reviewed and approved alone.

## Order of the remaining approvals

| Step | Rules | What is needed |
|---|---|---|
| 1 | SYS-01 SYS-02 KEY-01 KEY-02 KEY-03 INF-01 | Review them as they are. No open question stands in the way |
| 2 | SUS-04 SUS-12 | A part for an ordinary payment between BE and FR. Every payment passes it |
| 3 | All rules in the right-hand column | One new stop rule for this release: recognise the event, send nothing more, change no booking, keep the deadlines and texts that the full rule names, and give the case to a person. It can point to the parts that are approved already |
| 4 | INF-03 INF-04 INF-05 INF-06 INF-09, VEW-01 to VEW-06 | A part for one adult with one account and ordinary payments |
| 5 | SYS-04 FLG-01 FLG-02 FLG-03 LGN-04 LGN-05 | A part for one person with one login |
| 6 | OPN-02 OPN-04 OPN-08 OPN-09 | A short admission of two made-up customers whom the run declares as checked |
| 7 | OWN-01 OWN-02 OWN-03 BKS-01 BKS-02 SCT-20 | A part without MA, exchange and old accounts |
| 8 | SYS-03 SYS-09 KEY-04 KEY-07 SYS-08 KEY-08 | A part for one service and two banks. It comes last, because it names most of the others |

**What could be left out.** SYS-08 and KEY-08 are needed only because SYS-03 asks for a tested restore before a bank opens, and KEY-04 only because the rehearsal of KEY-07 changes a key. The release could refuse to open a restored copy, and end before a key does. The suggestion is to leave these three out of the first design and to say so in step 8. Then the middle column has 99 rules.

## What no rule covers yet

The same reader found these points. The share above does not count them.

| Missing | Why it matters |
|---|---|
| The way in which BE asks FR for the name check | [[Bank-Keys]] and [[Message-Contracts]] define no link and no message for it. A design of the third step of the order cannot start without them |
| How the service itself is set up, and who may take part in it | No rule covers its store, its start or its people |
| A rehearsal before the opening | KEY-07 asks for payments before customers can use the link, and only an open bank takes payments. A sentence must allow the rehearsal in a separate run |
| Why the payment of the third run is rejected | Several causes are possible. Too little cover brings rules on the bank's own money with it |
| What FR does if it never hears of a payment that settled | SCT-21 speaks only of the payer's bank |
| Where the freeze list and the result of the crime check come from | The run must declare both |
| Strong authentication and the reading rights of the judge | Both stand only in the text around a rule, so no list or matrix shows them |
| Values that a run must declare | For example how long an unused proof of the first administrator lasts, the length of a session and the time for which evidence is kept |

## Limits

- The list is a proposal by one reader and one author, not a proof that nothing is missing. Of the long notes on events of a holder, disputed payments and wrong accounts, mainly the rule tables were read.
- The Moroccan and instant parts of a named rule are not part of this release, even where the rule contains them.
- A change of a rule can add or remove another one. Whoever changes a rule in the list checks the list too.
