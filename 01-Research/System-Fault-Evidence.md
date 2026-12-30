# System fault evidence

Checked 30 December 2026. Question: what do law and guidance ask of a bank and a vendor when the software in use has booked wrongly or lets somebody into the account of another customer? See [[System-Faults]] for the proposals and [[System-Fault-Cases]] for the public cases. [[Data-Leak-Evidence]] holds the sources on leaked data and on reports to a supervisor, and they are not repeated here.

## The report of a hole

| Source and locator | Finding | Limit |
|---|---|---|
| S722 [Regulation (EU) 2024/2847, Articles 13(8), 14(1), 14(2), 14(8) and 71](https://publications.europa.eu/resource/celex/32024R2847) | The maker of software reports a hole that is actively used to the authorities within 24 hours, and more within 72 hours. It then informs the users who are affected, and says what they can do. It has a way to take reports of holes from outside. The duty to report applies since 11 September 2026, most of the rest from 11 December 2027 | It binds makers of products on the EU market. Whether a vendor of bank software for this lab would fall under it was not decided. Beside holes it covers a severe incident in the security of the product (Article 14(3) to 14(5)). Whether a plain booking fault is one was not decided. For a hole that nobody is known to use it sets no such report |
| S723 [Belgian centre for cybersecurity, procedure for reporting a hole, copy at ENISA, parts B to D](https://enisa.europa.eu/sites/default/files/ncss-map/strategies/national-implementation/BE_CVD_POLICY_en.pdf) | In Belgium a person can look for a hole in good faith under a law of 26 April 2024. They do no more than needed, tell the organisation and the centre within 24 hours and in full within 72 hours, do not publish without the centre, and ask for no money unless that was agreed before. If the organisation has its own procedure for such reports, they follow that one | Procedure of the authority, not the law itself. The law was not opened. The protection holds under Belgian law only. The texts for FR and MA were not looked for |
| S688, points 31 to 34 and the example of a firm that hosts websites | A bank that is told by somebody else of a possible leak may check for a short time and must begin at once. The example is a mistake in the code that lets each user see the accounts of the others. If nothing shows that it was used, a leak that must be reported may not have happened, but it is probably to be recorded | Guidance. The example is about a firm that works for others and must tell them. [[Data-Leaks]] draws the time limits |

## Wrong bookings

| Source and locator | Finding | Limit |
|---|---|---|
| S077, Article 72(1), as EXC-07 uses it | If a payer denies a payment, the bank must prove that no technical failure affected it | The rule is approved in [[Payment-Exception-Basics]]. That a known hole weakens this proof for each order of the time is a reading of this lab |
| S502, S384, S342, S385, S535 and S442, as [[Own-Bank-Recovery-Evidence]] reports them | Terms of several banks at BE and FR let the bank correct its own mistakes without asking, and so does the Moroccan model agreement for sight accounts. A French ruling refused such a debit without the payee's consent or a term in the contract | The ruling concerned a transfer from another bank. No ruling on a second booking by the bank's own software was found. One bank at FR has a term that also allows a block for up to five business days. Whether such terms are fair to a consumer was not checked |
| S613, Article 9(4)(e), as [[Installation-Evidence]] reports it | A bank tests and approves changes to its systems | It names no proof on the known wrong cases. That step is a proposal |

| S613, Article 8(7) with Article 3(3) | A bank looks at the risk of all old systems at least once a year. An old system is, among others, one that its supplier no longer supports and that is still in use | It sets no last day for such a system. The monthly look of FIX-05 is a proposal |

## What follows for the rules

- The law on holes gives the maker 24 hours for the authorities and names no hour for the users. A bank cannot count on hearing in time from the vendor. FIX-01 therefore takes a report from anybody.
- The guidance in S688 separates the hole from its use. FIX-03 therefore marks a line as *could be seen* and leaves the judgement to [[Data-Leaks]].
- The sources on terms differ from the ruling. FIX-04 asks the customer first, blocks nothing without a term, and leaves the choice to the owner as question 79.
- No source read says how fast a bank must find all wrong bookings, or in which order it corrects them. These times are proposals.

## Independent challenge

A reader who had seen no proposal followed both events through BE, FR, MA, the service and the vendor on 30 December 2026, at commit `5a9db85`. The reader named 30 situations. This came before the draft and does not test it. The main findings were that closing a bank does not stop a fault in Returns or a look at an account, that the proofs of a bank can share the fault of its software, that two older rules disagree on taking a wrong credit back, and that nobody may type a correction by hand.

The same reader then walked the first draft through these situations and its cases and named 18 faults. The most harmful were a second half of a correction that the service would refuse, a missing amount that was paid to the account and to the heirs as well, due refunds that stopped with the booking service, and a customer robbed through the hole who would never have heard of it. They are corrected.
