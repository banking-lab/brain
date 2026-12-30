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
| Own flag switched off | The text did not name the legal risk | It is named, and the text says that this is no way to withdraw ordinary payments |
| Tests before first use | The law that asks for them was missing | It is named, with its limits |

## Result

All three readers passed the text at commit 6879b95 and found nothing that must be fixed. A fourth found at the same commit that the last correction agrees with the name check, the service and the four runs. This revision covers all six rules.

| Reader | Commits that were read last |
|---|---|
| Steps and cases | Passed 433a41e, 4525eaa and 6879b95 |
| Sources and law | Passed ae56b59, found one missing legal risk at 433a41e, passed the corrected text at 6879b95 |
| Full difference and links | Passed 6150d25, 433a41e and 6879b95 |

Two earlier versions of this note were wrong. The first said that all readers had found nothing at commit 4525eaa, but only one of the three had read it. The second said that all three had passed 433a41e, where the reader of the sources then found a missing legal risk. The owner chose to approve on 30 December 2026 at 23:39:54 UTC, before this risk was named. The revision on record then began with 4f9961c5. That choice is not recorded as an approval of the present text.

```text
LAU-01 20dce2ccbab63c634eb890ebc4dff8988b137808b4d0bf5fafa5e2b136c3ceb5
```

`python3 -B scripts/research.py --ready LAU-01` prints the current revision. If it differs, this result no longer applies.

One small suggestion stayed open. The case with the €80 could also forbid an answer that the software sends over the link.

## What the owner should know

- **Damaged records.** If a bank loses its newest records, or its outside record for good, it stays closed for the rest of the run. Its customers cannot use their money, refunds and credits come late, and a payment cannot be traced. This is a legal risk, because the law asks a bank to recover its data and to pay in time. The release shows only that the bank notices the loss. When it must tell an authority or its customers is a draft in another note.
- **Stopping a bank.** One administrator can stop a bank at once. New orders are then refused, and an order that waits can end unpaid. The payer's bank answers for that. While it is closed, the other bank refuses new orders to it too, even if some could still arrive in time. Both carry a legal risk, because a bank may refuse a valid order only if a law forbids the payment.
- **Stopping only one part.** A bank can also stop only sending, only receiving or only ordinary transfers, without the agreement of the others. It tells them. For as long as this lasts, new orders that need this part are refused, at the other bank too if the bank no longer receives. No longest time is set. An order that waits can end unpaid. A payment already under way can be rejected. The customer then gets the money back, but the payment has not arrived. To switch sending or receiving on again, all three sides must confirm it, so one silent side can keep it off. After a stop of ordinary transfers the confirmation by the service is enough. This is a legal risk too. A bank may refuse a valid order only if a law forbids the payment, and a bank that receives transfers at home must be able to receive them from the whole Union.
- **The opening list.** A bank opens only when nine points are met and two administrators confirm it. If only the point on payments is missing, it can open without payments to the other bank, or only receive them if just the name check is missing. The law asks for tests and approval before the first use of a system. The nine points, the rehearsal with the other bank and the test with a wrong key are choices of the lab. Each side also confirms its own result of the rehearsal. The law asks a real bank, unless it is very small, to have its tests done by independent people. The release does not ask for that.
- **All three must agree.** Payments start only when both banks and the service have confirmed the same facts. One silent side holds up all of them.
- **No new keys.** Each key lasts for the whole run. A change of a key is not shown.
- **No licence.** A real bank needs one. The list does not replace it, and nothing Moroccan was read.

## Limits

- The conditions of a private clearing service, the rules on fair access to payment systems and what a supervisor asks of a new bank were not searched.
- S613 and S614 were read in their original edition, S753 and S754 too. Later changes were not checked.
- How long a closing can last without a decision is declared by the run.
- MA, instant payments, a new key and a restored copy are drafts in other notes.
