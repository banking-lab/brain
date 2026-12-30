# Message rules review

29 December 2026. Scope is MSG-01 to MSG-09, PRF-01 to PRF-03 and CFG-05 in [[Message-Contracts]] and [[Bank-Configuration]]. This is a documentary review by agents. Nothing was executed. The review itself gives no owner approval, legal conclusion or builder release.

## Why this set

The owner had approved OPS-01 to OPS-09, and MSG-09 builds on them. Readiness reports showed no open gap in these 13 rules or their prerequisites. At review time 111 other rules in [[Coverage-Matrix]] depended on at least one of them. The set uses no account, holder event or joint account rule.

## Method

Four reviewers who proposed no wording read the set. One compared every external claim with the downloaded scheme documents. Three first wrote down the life of each order, key, message, request and sum of money, then walked it through the rules from start to finish and recomputed the public cases. One of these three joined only after the others had found nothing left to fix.

Every correction was new text, so the set was read again after each round.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| Isolated messages | A message could be isolated with no stated end, owner or person to decide | One section on the life of an isolated message, with a finding and an end for each kind |
| Money for an invalid instruction | The bank could answer that nothing was executed after the money had arrived | Book the money to suspense, follow the return rule and never claim non-execution |
| Order keys | Denial, outage, crash and REVIEW left it open whether the same key could still pay | One table of outcomes. An order stopped before acceptance needs a new key and authorization |
| What the customer is told | During an outage a customer could be told that an earlier accepted order would not pay, and then order twice | The bank says that the earlier state is unknown until it can prove it |
| Late replacement | A complete new instruction could cross the negative answer and pay after the payer was released | The end of the period fixes the result. The sender waits for the answer to its replacement |
| Repeated instant instruction | Reporting the first payment as accepted could make the service settle the repeat | That answer is never sent for a repeat |
| Who decides | No rule said who may close a case | One operator proposes, another confirms and the service carries it out. Exact matches stay automatic |
| Reason codes | Some codes were allowed in messages where the scheme documents do not allow them | PRF-01 to PRF-03 now state the message and direction for each code |

Several of these came from earlier corrections in this review. A new reader found the late replacement after two others had passed the text.

## Result

The three life cycle reviewers each passed the whole set. Later points were then corrected. Two of the three passed all but the last addition, one paragraph on repeated instructions. One of them and the source reviewer passed that paragraph. The source reviewer then confirmed one last citation change. The binding fingerprints of the affected checks were updated afterwards. A fifth reviewer, who had seen no earlier version, then read the final text in full with the same method and passed it with six minor points, which are listed below or settled by other rules. The result applies to MSG-09 and its prerequisites at this readiness revision.

```text
MSG-09 bdfdda0c604b2e1e7d93f13ac64b8053e7ceee886fae99257fc46172d69aecb6
```

`python3 -B scripts/research.py --ready MSG-09` prints the current revision. If it differs, this result no longer applies. The owner approved the set at this revision on the same day. [[Decision-Log]] holds that decision. On 30 December the owner renewed the approval at a new revision without a change of words, and later that day once more, see [[Entry-Rules-Review]] and [[Ordinary-Payment-Review]].

## Known limits

- No rule in this set sends unmatched money back. Without a return rule for the product it stays in suspense with an owner.
- PRF-01 names the messages for an instant recall. No rule here sets a response time or says who may agree to it.
- A report of a payment the holder did not order is recorded and investigated. This set has no refund rule.
- A payer authorization has no age limit.
- A bank with only one qualified operator cannot close an isolated message by judgement. The case stays open and escalates.
- A recall whose delivery is never settled stays open, and so does an invalid instruction that was already sent on.
- A recall that was closed as unusable cannot be corrected, because its ID is used and a new one is not allowed. If a crash delays a recall past its period, the text favors sending it but could say so more plainly.
- The text does not say outright whether an instruction found valid after run close is still processed, or whether a Return also bars a later replacement. Both stay visible.
- A message isolated by the fictional clearing or instant service has no stated end there. The banks follow their own clocks.
- CFG-05 relies on the alert course in OPS-03, but its row in [[Coverage-Matrix]] does not list that dependency. MSG-09 includes both.
- Some branches have text but no public case. Examples are an outage in which it is unproven whether an order was recorded, extra money with a repeated instruction and a repeated instant instruction.
- Some registry links open older copies of the scheme documents. The message and code rules checked are the same in the copies reissued in September 2026.
- Approving this set approves no other rule that uses it. CFG-06, CFG-07 and the payment product rules remain drafts.
