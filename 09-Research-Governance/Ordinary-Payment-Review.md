# Ordinary payment review

30 December 2026. Scope is ENT-10, SCT-01 to SCT-14, SCT-18 and SCT-21 in [[Ordinary-Transfers]] with their cases in [[Ordinary-Payment-Cases]], [[Ordinary-Cases]] and [[First-Payment-Cases]]. It also includes the rules that they need: ACC-02, ACC-03 and ACC-05 in [[Customer-Accounts]], ACC-25 to ACC-27 in [[Account-Change-Basics]], and REC-01 and REC-05 to REC-08. These are 28 rules. This is a documentary review by agents. Nothing was executed. The review itself gives no owner approval, legal conclusion or builder release. [[Decision-Log]] records the approval that the owner gave afterwards.

## Why this set

These rules continue the payment that [[First-Payment]] follows, from the hold at the payer's bank to the credit for the payee, a rejection, a return or a missing result. None of the 28 reaches an open gap. Rules that wait for a legal answer stand in [[Transfer-Recovery]] and are not part of the set.

## Method

One agent followed 15 payments through the earlier text and found eight points and three missing endings. The rules were then rewritten. A reader who had seen no earlier version followed orders through the new text and recomputed the cases. A second reviewer compared each claim about the outside world with its source. A third read the full difference and tried to break the changed check. All worked without editing. The text was corrected and read again until nobody found anything that must be fixed. Some corrections use wording that a reviewer suggested.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| Time of sending | Nobody said when the bank sends an accepted order | It sends at once when every check passes. An order that never passes them ends as before, after 16:00 on the open day after its receipt, and the bank reviews what it owes |
| Change before sending | A death, a loss of the right or a block after the order was not tested | **Before sending** lists the checks, and ENT-10 tests recorded blocks first |
| Crash | It was open whether a stored instruction is sent again | Only if it is proven that it never left the bank |
| Missing result | The part that needs no legal answer was mixed with the open questions. A return had no times for questions | The questions, alerts and the decision of a person stand in this set, also for a return. The open questions stand in [[Transfer-Recovery]] |
| Return | No codes, no value date and no end of the questions about it | **Return** has all three |
| Position at the service | A net change could be taken as proof | Only the entry for the item counts |
| Overlooked block | No result for an order that was sent in spite of a recorded block or closing | ACC-25 opens an incident and says what follows |
| Sources | Some choices looked like law | They are listed as choices of this lab |

## Result

The reader and the reviewer of the full difference passed the 28 rules, and the reviewer of sources passed what the text says about them. Three small wordings in ACC-25 and SCT-21 followed, which reviewers had suggested. The reader and the reviewer of the full difference read them again and passed. After that the script changed, and SCT-21 was added to the prerequisites of SCT-06 in [[Coverage-Matrix]], because the return rule asks its questions under SCT-21. Both gave the revisions below. No word of the rules or their cases changed. The reviewer of the full difference then confirmed SCT-06 and SCT-21 at these revisions, at commit 60afce6 and again at ad9aeaa. It reviewed SCT-06 once more at 14aedb0, a commit without the review line, and the line in [[Decision-Log]] was written from that report. The result applies to these readiness revisions only. Together they cover the 28 rules and their prerequisites.

```text
SCT-21 d184ebf29abc290e5244b0028269e6ee680eb28af526f4fba66b9350b9bcb799
SCT-06 f25f995a00835c98dad21aa38fefee9cea1a9b51bd5d4de9d0cdbf8b9d232c64
```

`python3 -B scripts/research.py --ready SCT-21` prints the current revision, and the same works for SCT-06. If one differs, this result no longer applies to it.

## Three renewals

The approvals of the message rules, the clearing rules and EXC-01 needed a renewal, although no word of their rules, cases, sources or table rows changed. A revision used to cover the whole file with the recorded reviews of models. A change for one rule therefore undid the approval of others. The script now counts the checks that belong to the rule set and every other check that tests one of its rules. That correction itself changes the three revisions once.

```text
MSG-09 1c4e49488e826c9785ab0611f5149485f314698af6a2b168c3dd022ac6165eee
CLR-08 8417532b26bb2ff08746a2e51eb25ef38bca96f7a66dbb9ed2f09a5a5934ae20
EXC-01 693f249053a0af6207d1fc1236a73f6e1ccd0c0fb46915e41e134287343dd1eb
```

A reviewer compared what the old and the new state cover with the same script and found it identical. Work on checks that test only other rules no longer reaches these approvals. A first version of the correction overlooked some checks that belong to another group, which the separate project Banking Lab Evals found. A second version overlooked rows whose example also tests a covered rule, which a reviewer found. A new test now changes and deletes every row of the model for each of the five revisions. Each row that names a covered rule, itself or through its example, moves the revision. R1, R2, R6, OPS-09, EXC-04, EXC-05, EXC-07 and EXC-08 did not move.

## Correction of 31 December 2026

The refund limit stood in one place of [[Ordinary-Transfers]], and a builder who read only the other places could have paid a payer twice. The owner approved the correction and the renewal of the 22 rule sets that rest on the changed text, see [[Decision-Log]]. The revisions above are therefore history, and `--ready` prints the present ones.

Three readers who had not written the text found these gaps on the way, and all are corrected:

- An instruction could still be delivered after the payer had been refunded.
- The answer "No such item" of the service pointed past the new exceptions.
- [[Handed-Over-Cases]] cleared the exposure only at the last window, and a person could have released the payment until then.
- [[Bank-Start]] did not say that kept reports of stolen logins come before the first delivery after a stop.
- The legal risk of not delivering a valid order was missing.

## What the owner should know

- **Sent at once.** Every order is sent as soon as its checks pass, not in batches. The payer can then hardly withdraw it.
- **Closed route.** The money stays held until 16:00 on the open day after the day on which the order counts as received. Then the order ends, the money is free again and the bank reviews what it owes. An order from Friday at 17:00 counts as received on Monday and ends after 16:00 on Tuesday.
- **Late orders.** An order from 16:00 on, or on a closed day, holds the money at once. It is sent only on the next open day at 09:00.
- **Undecided withdrawal.** While nobody has decided on a request to withdraw, nothing is sent. If nobody decides in time, the order ends unpaid and the bank reviews what it owes.
- **No result.** The bank asks at fixed times. If nothing is proven at the deadline, a person decides whether the payer gets the money back.
- **Settled after a refund.** The payer keeps the money, and the bank carries the loss until it is cleared.
- **Return.** The payer gets the money back with the value date of the original debit.
- **What the payer sees last.** The bank of the payee has the money. The payer does not learn whether the payee was credited.
- **Overlooked block.** If the bank sends a valid order in spite of its own block and the payment has left or may have left, the debit stays and the bank reviews what it owes. If it is proven that nothing has left, a person decides. Without a decision in time the money goes back.
- **Not enough to build.** The checks on crime signs and names, and the rules on deaths, legal restrictions and disputes, are still drafts. The set takes their result as given.

**Sources and choices** in [[Ordinary-Transfers]] lists all local choices.

## Known limits

- The clearing service is fictional. The set does not claim to follow the rules of a real one.
- Two questions stay open in the sources: when a missing proof alone requires a refund, and whether the payer can withdraw between the order and its day.
- The notes keep the heading of a draft, because an edit would change the revision.
- Approving this set approves no rule in [[Transfer-Recovery]], no instant payment and no rule for MA.
