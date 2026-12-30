# Exception basics review

30 December 2026. Scope is EXC-01, EXC-04, EXC-05, EXC-07 and EXC-08 in [[Payment-Exception-Basics]] with their cases in [[Exception-Basics-Cases]]. This is a documentary review by agents. Nothing was executed. The review itself gives no owner approval, legal conclusion or builder release.

## Why this set

These five rules need no other unapproved rule and touch no open gap. They build only on OPS-01 to OPS-09 and the message rules, which the owner approved on 29 December. The other exception rules in [[Payment-Exceptions]] wait for open gaps and choices of the owner.

## Method

Four reviewers who did not write or edit the rules took part. Some corrections use wording that a reviewer suggested. The last new reader and the source reviewer both read the final wording, so nobody was the only one to pass a suggestion of their own. Three followed payments, reports, refunds and recalls with amounts and dates through the rules and recomputed the cases. One compared every claim about law, scheme rules and rulings with the source texts.

Two of the three readers began without having seen an earlier version, one after the other. Each found errors that earlier readers had missed. After every correction the changed text was read again.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| French stolen phone | The loss table gave nothing where the case gave €50 | The row on misuse is limited to cases without a loss or theft, as a reading |
| Slow report | Every loss fell on a payer who reported late | Only the losses that a report in time would have stopped |
| Own findings of the bank | No answer for a payment that the bank found after 13 months | The refund starts on that day, as a local choice |
| Agent's login used by a stranger | The five rules did not say who the payer is | A list of who counts as the payer |
| Fraud as a recall reason | A manipulated bank system was left out, although the scheme guidance names it | It counts as fraud, with a case |
| Missing payment information | The rule went further than the law, which also accepts information that was made available | The wording of the law, and REVIEW for what it leaves open |

## Result

The last new reader and the source reviewer each passed the five rules at commit `2042f01`. The result applies to these readiness revisions and their prerequisites.

```text
EXC-01 254ea42fd7fcacb5a5eee431ef52cdb40f801da56cf74f75b1997ec1fb1f1ee8
EXC-04 ec8dfcd1471ad38d128acd95ed03d88a23a1392051a5b69b43047d51e530799f
EXC-05 a5aa4650332572f87151a1685fa95a71ddf8d3adfe4bdd1715fcd16c2cc9f4c3
EXC-07 f9ed6021c3abaf6db109086c4726d72dd8190f0c16627e1ebbaf78da63a5d603
EXC-08 2815e9d02735eecd98319c05f47eb822ca286b3773d96bad4c232fa1ef2c8d8f
```

`python3 -B scripts/research.py --ready EXC-07` prints the current revision, and the same works for the others. If one differs, this result no longer applies to that rule. A change to the note or its cases changes all five. A change to an evidence note changes only some of them. For example, a change to [[Payment-Exception-Evidence]] changes EXC-01 and EXC-08 but not EXC-07. Compare such a change by hand before relying on the review or an approval.

## What the owner should know

- **Refund although the customer agreed.** The bank refunds by the deadline even with evidence of consent. These five rules alone allow no debit afterwards, so the bank can lose the money until the other exception rules are approved.
- **Late refunds.** The bank first verifies who is speaking, while the legal deadline runs. A report by another holder, an agent or only some of the required directors goes to REVIEW. A court could count from that first report. Cases on restricted accounts, dead holders and unproved joint agreements go to REVIEW too, so a deadline can pass there with only an alert.
- **Reports after 13 months.** If the bank gave the payment information late or not in the agreed way, the payer may still have a claim. REVIEW decides, so a refund could be late. The bank refunds its own mistakes and its own findings after that time, which the law does not ask for.
- **Slow reports.** The lab refunds first and is kinder than S191 may require.
- **Deceived payers.** They get only a customer request, which needs the payee's agreement. Other banks may send a Recall for fraud.
- **Stolen phone at FR.** The payer can bear up to €50. A court could say that the payer bears nothing.
- **Readings without a ruling.** These are the holder as payer for an agent's order, one total of €50 for one event, the order of the rows in the loss table, only the customer's own fraud as a ground to wait at BE, and a refund of the whole debit for a payment to Morocco.
- **Ordinary transfers.** Money that only the draft SCT-12 would send back stays in suspense, although the ordinary scheme asks for its return within three banking business days (S160).
- **Not covered.** These are interest on a late French refund, other financial consequences at BE, and a refund at the bank in Morocco.
- **Later.** The new EU payment regulation requires a new review of EXC-07 and EXC-08.

## Known limits

- Belgian and French law was read in unofficial consolidated copies. National rulings were not searched for all points.
- Two practice guides, S470 and S179, could be read only through a summary.
- The review covers the sources of these five rules and not again those of their approved prerequisites.
- One sentence under **After 13 months** speaks of “such a report by the payer” and means a late one. The heading and the sentence before it show that.
- The cases on joint accounts assume that the agreement on who may order is proved. Without that proof they go to REVIEW.
- Approving this set approves no other exception rule.
