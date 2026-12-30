# Bank start review

30 December 2026. Scope is LAU-01 to LAU-06 in [[Bank-Start]] with their cases in [[Bank-Start-Cases]]. They build on INF-01 and on approved rules in [[Bank-Administrators]], [[Signing-Keys]], [[Bank-Day]], [[Account-Contract]], [[Bank-Configuration]], [[Clearing-Settlement]], [[Ordinary-Transfers]], [[Payment-Entry]], [[Payment-Checks]], [[Message-Contracts]] and [[Operational-Evidence]]. This is a documentary review by agents. Nothing was executed. The review gives no owner approval, legal conclusion or builder release.

## Why this set

The first release needs to know when a bank may open, how the two banks and the service agree on one start, and what a bank does when it is closed or starts again. The longer drafts for this, SYS-03, SYS-09, KEY-04, KEY-07 and KEY-08, build on up to 111 rules outside the release. These six reach only approved rules, INF-01 and no open gap. The new text of INF-01 belongs to [[Customer-Side-Review]] and is decided first or together with this set.

## Method

One agent cut the rules for this payment out of the longer drafts. Three others, who did not write the text, read it without editing. The first followed the set-up, each kind of start, a suspension and the loss of a store through every step and recomputed the cases. The second opened the sources and compared the legal statements with them. The third read the full difference and the links to approved text. A fourth then followed the four runs of [[First-Run-Values]] through all rule sets of the release together. The text was corrected after each reading until none of them found anything that must be fixed.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| Opening without payments | A bank that has not joined could never open, because it had no opening position | Its account at the service is at zero until it joins |
| Second opening | After a suspension with a gap, the test asked for accounts at zero again. No bank could pass it after its first payment | Only the points that can still hold are tested |
| Who hears of a closing | Nobody told the other bank. It would have debited its customers for a bank that is closed | A bank tells the others when it opens and closes |
| Earlier payment of a closed bank | The word of a closing would have stopped a payment that the bank had already debited | Only new payments to the closed bank stop |
| Crash during a start | A healthy store would have counted as an older copy for good | The number of the start is entered outside first, and a difference in it alone is no finding |
| Short outage | Five minutes without the outside record counted as a lost store | The bank waits, says so and tries again |
| Who opens a bank | Two operators could have done it | Two administrators do |
| Switching off a flag | A bank needed the agreement of all three sides to stop | It can stop alone and needs all three to start again |
| Name check | A bank could have sent without a way to ask for the check of a name | It needs that link before it sends |
| Tests before first use | The law that asks for them was missing | It is named, with its limits |

## Result

The three readers passed the text at commit 433a41e. One of them read the same text again at commit 4525eaa, beside the new customer rules, and found nothing that must be fixed. This revision covers all six rules, and it is the same at commit fa20265, which changed only the name check and the service.

```text
LAU-01 4f9961c5c42f0ef302972660264638e9e978b3b0825348ff75bb7581be8447d6
```

`python3 -B scripts/research.py --ready LAU-01` prints the current revision. If it differs, this result no longer applies.

One small suggestion stayed open. The case with the €80 could also forbid an answer that the software sends over the link.

## What the owner should know

- **Damaged records.** If a bank loses its newest records, it stays closed for the rest of the run. Its customers cannot use their money, and refunds and credits come late. This is a legal risk, because the law asks a bank to recover its data and to pay in time. The release shows only that the bank notices the loss.
- **Stopping a bank.** One administrator can stop a bank at once. New orders are then refused, and an order that waits can end unpaid. The payer's bank answers for that. While it is closed, the other bank refuses new orders to it too. Both carry a legal risk, because a bank may refuse a valid order only if a law forbids the payment.
- **The opening list.** A bank opens only when nine points are met and two administrators confirm it. The law asks for tests and approval before the first use of a system. The nine points, the rehearsal with the other bank and the test with a wrong key are choices of the lab.
- **All three must agree.** Payments start only when both banks and the service have confirmed the same facts. One silent side holds up all of them.
- **No new keys.** Each key lasts for the whole run. A change of a key is not shown.
- **No licence.** A real bank needs one. The list does not replace it, and nothing Moroccan was read.

## Limits

- The conditions of a private clearing service, the rules on fair access to payment systems and what a supervisor asks of a new bank were not searched.
- S613 and S614 were read in their original edition, S753 and S754 too. Later changes were not checked.
- How long a closing can last without a decision is declared by the run.
- MA, instant payments, a new key and a restored copy are drafts in other notes.
