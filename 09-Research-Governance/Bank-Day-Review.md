# Bank day review

30 December 2026. Scope is BOK-01 to BOK-10 in [[Bank-Day]] with their cases in [[Bank-Day-Cases]]. They build on approved rules in [[Ordinary-Transfers]], [[Payment-Checks]], [[Clearing-Settlement]], [[Customer-Accounts]], [[Account-Change-Basics]], [[Message-Contracts]], [[Payment-Exception-Basics]] and [[Operational-Evidence]]. This is a documentary review by agents. Nothing was executed. The review gives no owner approval, legal conclusion or builder release.

## Why this set

The first release needs to know where a bank books an ordinary payment, how it finds a mistake and whether it has enough money at the service. The earlier rules for this, in [[Bank-Own-Accounts]], [[Operating-Day]], [[Settlement-Money]] and [[Corridor-Basics]], build on up to 109 rules outside the release. These ten reach only approved rules and no open gap.

## Method

One agent cut the rules for this payment out of the longer drafts. Three others, who did not write the text, read it three times without editing. The first followed payments, people and days through every state and recomputed the cases. The second compared the legal statements with S077 and the text with the approved rules. The third read the full difference. The text was corrected after each reading until none of them found anything that must be fixed.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| Stop on an account | A stop on the whole account for payments under way would have stopped every new order | Only an item that is known to be doubtful is stopped, and a customer's credit never waits |
| Stopping orders | A late check could have led the bank to refuse valid orders, which the law forbids | No check stops an order |
| Lost notice | Money that arrived without its message had no account and no end | It goes to suspense after one minute, with an owner, and a missing message has a last day |
| Return | A known Return would have waited in suspense | It reaches the payer at once, with the day of the original debit |
| Funding | No rule told a bank that new money had reached the service | The service sends a notice |
| Missing statement | Rule and example gave different results for a weekend | Statements are numbered, and a gap keeps the later days not proven |
| Secrecy | An operator could have seen that a name alert was open | Only compliance sees such an entry |

## Result

All three found nothing that must be fixed at commit 1700f93 of pull request 193. Each printed this revision there. It covers all ten rules.

```text
BOK-05 6436356702d43a01078f49beae06db49aed7c34f1065634f581ee369a0bc1fdf
```

The owner approved this revision on 30 December 2026, see [[Decision-Log]].

`python3 -B scripts/research.py --ready BOK-05` prints the current revision. If it differs, this result no longer applies.

Five small suggestions stayed open. They change no result of a case. One asks to say that nobody asks again for a Return that has come and is isolated. One asks what follows if a doubtful exposure turns out to be wrong and the payer never got the money. One asks to say that the payer hears the reason of a Return later if only its line is there. One would name the balances in the free money more exactly. The last would drop a prerequisite of BOK-09 that does no harm.

## What the owner should know

- **Orders without enough money.** The bank takes and sends an order although it has too little money at the service. The payment can then fail at 16:00 on the next open day. The payer gets the money back and hears the true reason. The law makes the bank answer for this, so it is a legal risk. To refuse the order instead would be one too.
- **Money without its message.** If the service has settled a payment and its message is lost, the payee waits until the message is there. The law wants the money to be available at once, so this is a legal risk.
- **Two people each day.** One person prepares the check of each day and another accepts it by the end of the next open day. Payments go on if the check is late, finds a difference or cannot be made. After three more open days a named person must deal with it.
- **Doubtful record.** If the bank's own record of a payment is in doubt, a customer still gets a credit that is due on time. The bank carries the amount until the case is settled.
- **Too much credited.** If the bank credited too much, nothing is taken back under these rules. A person decides.
- **Two new messages of the service.** They are a statement after every midnight and a notice of new money. The approved rules for the service do not have them.

## Limits

- No law on the accounts, the closing of books or the liquidity of a bank was searched for the review. A later search found no plain conflict with the ten rules and two points in tension with the law, see [[Bank-Books-Evidence]].
- The second reader used the HTML version of S077 from the EU Publications Office and not the PDF that [[Source-Registry]] names.
- Who finally bears an amount that the bank gave back, a restored copy and a shift handover are drafts in other notes.
