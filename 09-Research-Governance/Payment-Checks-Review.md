# Payment checks review

30 December 2026. Scope is CHK-01 to CHK-12, SUS-01, SUS-03 and SUS-08 in [[Payment-Checks]] with their cases in [[Payment-Check-Cases]] and [[Stopped-Payment-Cases]]. These are 15 rules. They build on approved rules in [[Ordinary-Transfers]], [[Payment-Entry]], [[Customer-Accounts]], [[Account-Change-Basics]] and [[Operational-Evidence]]. This is a documentary review by agents. Nothing was executed. The review itself gives no owner approval, legal conclusion or builder release. [[Decision-Log]] records the approval that the owner gave afterwards.

## Why this set

The approved rules for an ordinary euro payment from BE to FR take the result of the checks for listed names and signs of crime money as given. These rules say how the checks are made, when a result counts and how a stopped order or credit ends. None of the 15 reaches an open gap. [[Stopped-Payments]] keeps the rules for all other payments.

## Method

One agent followed made-up payments through the earlier drafts and cut the rules for this payment out of them. A reader followed orders through every state and recomputed the cases. A second reviewer compared each claim about the outside world with its source. A third read the full difference. All worked without editing. The text was corrected after each reading until nobody found anything that must be fixed. Some corrections use wording that a reviewer suggested.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| Undecided suspicion | Nobody ended a reported order on which nobody had decided | It ends once after the last window, and an incident is opened |
| New list | A name cleared in the morning still counted after a new list had come | Both names are compared again with the new entries before the sending |
| Moment of sending | Waiting for the last window left no time to send | The order is cleared one minute before it |
| Joint account | An alert on the other holder stopped nothing | It stops the whole joint account |
| Return | Nothing said what happens to money for a closed account under a suspicion | The Return waits and has an end in every case |
| Not yet delivered | An instruction that never left the bank could go to a confirmed person or under an opposition | The approved rule for a restriction after the sending applies |
| Secrecy | The table that SUS-08 names stood outside the set | Its lines for BE and FR stand in [[Payment-Checks]] |
| Sources | Several choices with a legal risk were not named | **Sources and choices** lists them |

## Result

All three passed the text at commit 3b8071a. The reader and the reviewer of the full difference each read these revisions there. Together the three cover the 15 rules.

```text
CHK-01 b76c03777a2ec0044227e2170b6aed5697d06c1150a66973ae971dadfa4cd116
CHK-11 39993ec6770fdcdf2e45e89c69d8de5dc7bc6207bbb2adfcabc8fadfb21ec24c
CHK-12 ce24af75af6468d97844b25d13d275abafb2ff870f68b4947f700c443cdd11c9
```

`python3 -B scripts/research.py --ready CHK-01` prints the current revision, and the same works for the other two. If one differs, this result no longer applies to it.

## What the owner should know

- **Not cleared in time.** An order that not every check has cleared by 16:00 on the open day after its receipt ends unpaid. A European rule allows a refusal of a valid order only if other law forbids the payment, so this is a legal risk.
- **Silence after a report.** If the authority says nothing, BE normally refuses and FR normally sends. Two people decide each time.
- **Hidden reason.** The customer reads only that the order was not executed. For a report the law asks for this secrecy. For a possible name match, and at FR for a mere alert, it is a choice with a legal risk.
- **Credited money.** The payee can use it while there is only a sign of crime money. After a report it is stopped until one working day has passed without an answer.
- **Opposition.** The money stays held until the opposition has ended, also if the payer withdraws the order. Saturday does not count at FR as a choice, so the money can stay held a few days too long.
- **Listed payee.** The payer gets the money back if two people find no link between the two.
- **Already sent.** An order that the service may already have is not stopped, even if an opposition arrives before it settles.

## Limits

- The reviewers could not open paragraphs 161 to 167 of the French guidance S340 again. Their content rests on the first reading.
- No Belgian text on comparing both names was read beyond the European guidelines.
- What a recorded freeze does to the money waits for a legal answer in another set. Until then such a case goes to a person.
- Instant payments and payments with MA have their own rules, which are drafts.
