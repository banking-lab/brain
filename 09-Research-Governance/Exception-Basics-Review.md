# Exception basics review

30 December 2026. Scope is EXC-01, EXC-04, EXC-05, EXC-07 and EXC-08 in [[Payment-Exception-Basics]] with their cases in [[Exception-Basics-Cases]]. This is a documentary review by agents. Nothing was executed. The review itself gives no owner approval, legal conclusion or builder release.

## Why this set

These five rules need no other unapproved rule and touch no open gap. They build only on OPS-01 to OPS-09 and the message rules, which the owner approved on 29 December. The other exception rules in [[Payment-Exceptions]] wait for open gaps and choices of the owner.

## Method

The review had two rounds on the same day. The first ended before a search for rulings on disputed consent was finished, and that search changed the text.

Five reviewers who did not write or edit the rules took part. Some corrections use wording that a reviewer suggested. The last new reader and the source reviewer both read the final wording, so nobody was the only one to pass a suggestion of their own. Four followed payments, reports, refunds and recalls with amounts and dates through the rules and recomputed the cases. One compared every claim about law, scheme rules and rulings with the source texts.

Three of these four readers began without having seen an earlier version, one after the other. Each found errors that earlier readers had missed. The last of them began in the second round. After every correction the changed text was read again.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| French stolen phone | The loss table gave nothing where the case gave €50 | The row on misuse is limited to cases without a loss or theft, as a reading |
| Slow report | Every loss fell on a payer who reported late | Only the losses that a report in time would have stopped |
| Own findings of the bank | No answer for a payment that the bank found after 13 months | The refund starts on that day, as a local choice |
| Agent's login used by a stranger | The five rules did not say who the payer is | A list of who counts as the payer |
| Fraud as a recall reason | A manipulated bank system was left out, although the scheme guidance names it | It counts as fraud, with a case |
| What the payer says | One trigger with no answer for a statement that is unclear, changes, concerns another amount or is about an agent | A paragraph on four kinds of statement, with cases |
| Own mistakes of the payer | A corrected text would have refunded a typing mistake | It gets a customer request and no refund |
| Order carried out wrongly by the payer's bank | No answer | The whole debit is refunded |
| Disputed consent | The text said that no source covers it | Two Belgian orders, a French ruling and a French recommendation are named |
| Missing payment information | The rule went further than the law, which also accepts information that was made available | The wording of the law, and REVIEW for what it leaves open |

## Result

The last new reader and the source reviewer each passed the five rules at commit `74c1085`. A pass of the first round at `2042f01` no longer applies. The result applies to these readiness revisions and their prerequisites.

```text
EXC-01 d368e8e97f7af17cd6d2fc190da67062916631e48ca43884025804eb730d7211
EXC-04 01cb906b5afa3be83a422e8870b454c59217ef2ff3b96ea254d626f9dab54aa5
EXC-05 e5343270cf92e3f90fbdb50ce137ed2cc1b83b3994b33a0ffb6b303a3b2b0e01
EXC-07 e3f3efef3628759572351fb40db883a58dfb5e10f33db3b7b4b9e192d21df61d
EXC-08 71492240cadd5beee4413379f6d150ef834a71c6e4d7ae0e904d62f1528c94f5
```

`python3 -B scripts/research.py --ready EXC-07` prints the current revision, and the same works for the others. If one differs, this result no longer applies to that rule. On 30 December the owner renewed the approval of EXC-01 at a new revision without a change of words, and later that day once more, see [[Entry-Rules-Review]] and [[Ordinary-Payment-Review]]. A change to the note or its cases changes all five. A change to an evidence note changes only some of them. For example, a change to [[Payment-Exception-Evidence]] changes EXC-01 and EXC-08 but not EXC-07. Compare such a change by hand before relying on the review or an approval.

## What the owner should know

- **Refund although the customer agreed.** The bank refunds by the deadline even with evidence of consent. One Belgian order supports this (S560). Another one and a French recommendation let the bank refuse if the evidence is already there (S561, S562), so the choice gives the customer more than they ask. These five rules alone allow no debit afterwards, so the bank can lose the money until the other exception rules are approved.
- **What the customer says decides.** Somebody who says that they thought they were cancelling a payment gets the refund, also if the app showed the amount and the payee. The Belgian order S561 points the other way. If a statement stays unclear, the bank refunds. A denial ends only through the person who made it.
- **Late refunds.** The bank first verifies who is speaking, while the legal deadline runs. A report by another holder, an agent or only some of the required directors goes to REVIEW. A court could count from that first report. Cases on restricted accounts, dead holders and unproved joint agreements go to REVIEW too, so a deadline can pass there with only an alert.
- **Reports after 13 months.** If the bank gave the payment information late or not in the agreed way, the payer may still have a claim. REVIEW decides, so a refund could be late. The bank refunds its own mistakes and its own findings after that time, which the law does not ask for.
- **Slow reports.** The lab refunds first and is kinder than S191 may require.
- **Deceived payers.** Somebody who knowingly approved the amount and the account, but was lied to, gets only a customer request, which needs the payee's agreement. A Belgian order fits this. Some French courts are reported to give more. Other banks may send a Recall for fraud.
- **Stolen phone at FR.** The payer can bear up to €50. A court could say that the payer bears nothing.
- **Readings without a ruling.** These are the holder as payer for an agent's order, one total of €50 for one event, the order of the rows in the loss table, and a refund of the whole debit for a payment to Morocco. That only the customer's own fraud is a ground to wait at BE rests on two provisional orders (S560, S561).
- **Ordinary transfers.** Money that only the draft SCT-12 would send back stays in suspense, although the ordinary scheme asks for its return within three banking business days (S160).
- **Mistakes of banks.** If the payer's bank carries out an order wrongly, it refunds the whole debit. The law asks for that too, without a fixed day. If another bank makes the mistake, the case goes to REVIEW, although the payer's bank can be liable.
- **Not covered.** These are interest on a late French refund, other financial consequences at BE, and a refund at the bank in Morocco.
- **Later.** The new EU payment regulation requires a new review of EXC-07 and EXC-08.

## Known limits

- Belgian and French law was read in unofficial consolidated copies. National rulings were not searched for all points.
- The French ruling S565 could be read only through a page reader and was not confirmed at its source. The French recommendation S562 was read in the same way.
- The two Belgian orders are provisional and come from one court. Whether they were appealed is not known.
- The draft *Taken back* in [[Payment-Exceptions]] lets a holder's statement end a finding of the bank. The five rules do not. It should follow them before it is approved.
- Two practice guides, S470 and S179, could be read only through a summary.
- The review covers the sources of these five rules and not again those of their approved prerequisites.
- One sentence under **After 13 months** speaks of “such a report by the payer” and means a late one. The heading and the sentence before it show that.
- The cases on joint accounts assume that the agreement on who may order is proved. Without that proof they go to REVIEW.
- Approving this set approves no other exception rule.
