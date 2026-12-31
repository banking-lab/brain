# Entry rules review

30 December 2026. Scope is R1, R2, R6, ENT-01, ENT-02, ENT-06 to ENT-09, VOP-01 to VOP-04 and ACC-01 in [[Payment-Entry]] with their cases in [[Payment-Entry-Cases]], and CFG-01 and CFG-03 in [[Bank-Configuration]], which they need. These are 16 rules. This is a documentary review by agents. Nothing was executed. The review itself gives no owner approval, legal conclusion or builder release. [[Decision-Log]] records the approval that the owner gave afterwards.

## Why this set

These rules decide the first steps of the payment that [[First-Payment]] follows. No open gap blocks them. R1 alone supports about 120 other rules. Their other prerequisites were approved before, and **Three renewed approvals** says why some of these approvals had to be renewed.

## Method

One agent followed orders through the earlier text and found nine points. The rules then moved into a note of their own and were rewritten. A reader who had seen no earlier version and a second reader followed entries and orders through the new text and recomputed the cases. A third reviewer compared each claim about the outside world with its source. All worked without editing. Some corrections use wording that a reviewer suggested. After each correction the text was read again, until nobody found anything that must be fixed.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| Filling in | A corrected typing error could end in CONFLICT, because a refusal is final | Filling in is a preview. The key is used only when the authorised order arrives |
| First reason | Several rules could refuse the same order for different reasons | One list of eight gates |
| Closed service | A service that is off could be reported as a missing right | It is always a closed route |
| Payee check | No limit of time and no answer for a late result | Five seconds. A later answer is discarded |
| Payee check and MA | The rule also reached payments to MA, for which the EU rule names no check | It covers BE and FR only |
| Joint account and company | Nobody said whose name is compared or returned | One holder is enough, and only that holder's name is returned |
| Crash | The settings at receipt and those at the restart could give two results | Those at receipt count for the gates |
| Several signatures | One signature could have paid | All are needed, with a new check for the last signer |
| Second order | It was open whether an old check still counts | Each order has its own check |
| Sources | The warning after an almost matching name looked like law | It is named as a choice of this lab |

## Result

All three passed the rules. The result applies to these readiness revisions only. Together they cover the 16 rules and their prerequisites.

```text
R1 411c5497b529f6c88a30d44be8c4257fd1fd7869d9d86bfb6a6777e860608d81
R2 4ebe958def737ec0d595292db442cc1b6695c01ccc162afdafb7ff2d84749b49
R6 386701bc438ab904dedf65bc824269fefb03ccaff2e8a9a45093f4cf0216245f
```

`python3 -B scripts/research.py --ready R1` prints the current revision, and the same works for the others. If one differs, this result no longer applies to it.

## Three renewed approvals

The owner approved the message rules, the clearing rules and EXC-01 at revisions that also covered the whole of [[Payment-Rules]]. The only reason was that this note repeated the links of two sources, S067 and S068, on which those rules rest. Moving the entry rules changed that note, so the three approvals no longer counted. The owner renewed them together with the approval of the 16 rules.

A reviewer compared everything that the three revisions cover with the state before. No word of these 23 rules, their cases, their sources or their table rows changed. Payment-Rules dropped out, and [[Payment-Amount-Evidence]] with the two links came in. The renewed revisions are these.

```text
MSG-09 a4211aa68b9e3f9b781e5c06746d4ce4d8c641a1f65060559c890f358272419f
CLR-08 7a4a2c26395206de4090642bb77ee93ea47bc6f90ee03a6eb097d8b3568f5503
EXC-01 4d8198ba424f130e03e31d20fa09917e33afe26bc0a5e524a0674b40a87c6e55
```

Later that day a correction of the script moved them once more, see [[Ordinary-Payment-Review]]. MSG-09 covers the 13 message rules, CLR-08 also the eight clearing rules and CFG-02. Payment-Rules now names its sources only by number. From now on an edit there reaches neither these approvals nor one of the 16 rules. OPS-09, EXC-04, EXC-05, EXC-07 and EXC-08 did not move.

## What the owner should know

- **Other banks.** A payment to a real bank in Belgium or France is refused, because the lab has three banks.
- **Late answer about the name.** If the payee's bank answers “no match” just after five seconds, the payer is not told, even before authorising. The rulebook of the check asks for this. The payer has already read that the name is not verified and can ask again.
- **The payer decides.** After any result of the check the payer can continue. The law allows this for the check. The money may then reach somebody else, or come back only later. After a correct warning the payer normally gets no refund from the bank for a wrong payee.
- **Check out of order.** Payments go on with a warning when the check is down. If the fault is at the payer's own bank, this bank may have to refund a payment that went wrong. A draft asks the same if nobody can tell where the fault was.
- **Numbers can be tried.** Any customer who may order can learn from the check whether the other bank has an open account with a number.
- **REVIEW is final for an order.** If a setting is missing, the customer has to order again later.
- **After the gates.** A freeze or a route that closes just after the receipt can still stop an order. Somebody who loses the right to the account a second after ordering has still given a valid order.
- **Every new order needs a new check,** also one that only corrects a refused order.
- **CFG-01 and CFG-03.** The approval includes them. They say that exactly one version of the settings counts at a time, and what follows from a missing right or a service that is down.

## Known limits

- The set ends before the money is held. Limits, funds, the hold, the check before sending and the notices to the customer are drafts, some of them behind open gaps.
- The specification of the messages for the payee check and the recommendations on almost matching names were not read.
- S041 and S043 were read only through a page reader. S037 gives only background.
- [[Payment-Entry]] and [[Bank-Configuration]] keep the heading of a draft, because an edit would change the revision.
- Approving this set does not approve CFG-04, ENT-03 to ENT-05, ENT-10 or any rule for MA or local payments.
