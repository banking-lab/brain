# Tokenised deposits

Draft for owner review · 2026-12-28 · Separate fictional experiment. Use [[Business-Specifications]] evidence rules. The comparisons in [[Bank-Infrastructure-Reuse]] motivate this design. It does not assert that any named bank uses these entries or that any jurisdiction authorizes the product.

## What the customer owns

One unit represents one unit of the issuer's deposit currency. Amounts use integer cents or centimes. In this first study a customer converts between two forms of a claim on the same bank. The core owns the liability register. The issuer's permissioned ledger records the token allocation and locks. Both must agree before newly issued value becomes transferable. A token cannot be sold to an unidentified holder or sent directly to a different issuer.

Only fictional BE and FR EUR accounts are enabled for issue, same-bank transfers and redemption in this study. MA remains on its existing MAD accounts. Enabling tokenised MAD, transferring claims between issuers or adding cross-border redemption requires new evidence and decisions. No public wallet, bearer instrument, yield, overdraft, FX or network fee. This study is independent of R4 mirror mode.

## Proposed acceptance rules

| Rule | Condition | Required behavior |
|---|---|---|
| DEP-01 | Bank enabled, account active, holder entitled, wallet belongs to that customer at that bank and currency matches | Proceed. Explicit mismatch refuses. Missing ownership or permission evidence yields REVIEW before locking. |
| DEP-02 | Positive amount in exact cents, within available source funds | Permit equality. Reject zero, excess precision and any shortfall. No universal commercial cap is assumed. An explicitly configured bank limit also applies. |
| DEP-03 | Issue requested | Reserve conventional funds and record a single issuance ID. Create a nontransferable allocation. After finalized allocation, reclassify liabilities once and then enable that allocation. |
| DEP-04 | Another account at the same issuer receives tokens | Check both accounts, reserve available tokens, confirm transfer and update holder allocations under one reference. Total issuer liability stays constant. No interbank settlement. |
| DEP-05 | Redemption requested | Lock the units against transfer, retire them once and use the confirmed retirement to restore the same holder's conventional deposit. Never release conventional money on a submission receipt. |
| DEP-06 | Missing response, halt or conflicting entries | Freeze only affected work where possible, query the issuer by operation ID and reconcile. Never create a fresh issue to repair an unanswered one. Block further spending against a disputed position. |
| DEP-07 | Confirmed failure before any irreversible effect | Cancel the pending allocation or remove the lock only after establishing that no executable request remains. Release the original hold once. |
| DEP-08 | Post-commit activation or posting is missing | Resume the missing step on the same identity. Never undo the earlier confirmed effect merely because its partner is delayed. |
| DEP-09 | End of value day or recovery | Compare opening, issue, retirement, transfers, closing, locks and uncompleted work per issuer, holder and currency. Carry unresolved items forward unchanged. |
| DEP-10 | A restriction, a stop, an alert or a block of the bank covers the account or its holder | It covers both forms of the money. Follow **One balance in two forms**. |
| DEP-11 | A death, a loss of control or an insolvency of the holder is recorded or reported | Lock all units in the step that stops the ordinary money. The rules for that event decide about both forms together. Units that somebody else sends still arrive once and are locked too. If the ordinary money stays usable, for example because the holder keeps control, the units do too. |
| DEP-12 | The account ends, or money must be paid out by a rule or a decision | Turn units back before their part is paid. Follow **Back to ordinary money**. |
| DEP-13 | A holder denies a transfer of units, reports a wrong account, or the bank made the mistake | Follow **A transfer that went wrong**. |
| DEP-14 | The account is a joint account or belongs to a child or a company, or an agent asks | Refuse tokens in this study. The rules for several people who act on one account have not been checked against units. |

## What reaches the units

This study treats a unit as the same claim on the same bank as ordinary money. That is a reading, see [[Tokenised-Deposit-Evidence]]. As a local choice every rule about the money on an account therefore reaches it. No text or ruling on these events was found for tokens.

**One balance in two forms**

- *Balance.* Ordinary money and units count together, locked units included, wherever a rule asks for the balance, a restricted amount, a protected part or the use of an account. A transfer of units is a payment of the holder.
- *What is locked.* If a rule stops the whole balance, all units are locked. If it stops an amount, ordinary money covers it first and units only for the rest. What the rule leaves free stays usable in its form.
- *Same step.* The core records the stop and the lock in one step. The core decides which came first, the stop or a transfer. A transfer that comes second is not booked, also if the network already shows it. DEP-06 then repairs the network.
- *A freeze.* Frozen units stay in their form until the freeze ends or an authority allows a step. The holder is told the same as for ordinary money.
- *A blocked login.* It gives no order for units either. Units still arrive.
- *Without the holder.* The bank must be able to lock and retire units without a key of the holder, with two operators and a recorded ground. If it cannot, it does not offer the product.

**Back to ordinary money**

1. The bank locks the units and retires them once under DEP-05. The ground is recorded, for example the end of the account or a decision to pay a creditor.
2. Only then does the rule for that event pay this part, from ordinary money. As a local choice ordinary money that is free is paid on its own day and does not wait for the units. Units that are not retired are not free. Each part is paid once. Nobody receives units from an estate, an attachment or a closing.
3. An account closes only when it has no units, no staged issue and no open request. If the account must end earlier, for example at the end of a notice, all units are locked and the bank owes the whole amount under ACC-11. Ordinary money moves to that obligation at once, and each unit only when it is retired, so the total never changes. The retirement then goes on.
4. If the network stands still, the case gets an owner and is reviewed on every business day. The last day of another rule does not move, and a payout after it is recorded as late. *Compensation* in [[Customer-Information]] decides about harm to the customer.
5. A freeze or another restriction comes first, as DEP-10 says.

**A transfer that went wrong**

- *Denied or without authority.* EXC-07 to EXC-13 in [[Payment-Exception-Basics]] and [[Payment-Exceptions]] apply as for a payment inside one bank. That the law on refunds covers units is a reading. The authors of S582 support it, and no ruling was found. The bank gives the amount back in ordinary money by the same day as for any other payment. It does not wait for the network or for the payee. A transfer that the core has not booked is ended and not refunded. Its units stay locked until DEP-07 proves that no request can still run.
- *Only the form changed.* If somebody without authority turned ordinary money into units or back, nothing is refunded, because the holder still has the money. The change is turned back once if the holder wants that. A change that is still running is first finished or cancelled under DEP-07 and DEP-08.
- *Wrong account or amount.* [[Wrong-Account-Payments]] applies in the same way.
- *The payee.* The bank asks before it takes anything. Units and ordinary money of the payee both count as money for an answer of yes. A report alone locks nothing of the payee.
- *Mistake in the network only.* If the books of the core are right, nothing is refunded. DEP-06 and DEP-08 repair the units.

**Choices for the owner**

| Choice | Suggestion | Alternative |
|---|---|---|
| Rules for the account and units | They reach units as they reach ordinary money | Turn all units back at every event. Simpler, but a freeze may forbid it |
| What covers a restricted amount first | Ordinary money | Units. The holder keeps ordinary money for bills |
| Refund of a transfer that nobody ordered | Ordinary money | New units. The holder then waits for the network |
| Who may hold units | One adult with an account alone | Everybody, after the rules for several people have been checked |

## Bookkeeping and race conditions

| Transition | Core journal | Spendability while incomplete |
|---|---|---|
| Issue €80 | Debit ordinary deposit liability €80, credit tokenised deposit liability €80 | Before reclassification the €80 hold blocks ordinary spending. After reclassification the allocation stays locked until activation. |
| Same-bank transfer €30 | Debit payer tokenised liability €30, credit payee tokenised liability €30 | Payer allocation locked first. Recipient cannot use the incoming units before the corresponding core update. |
| Redeem €20 | Debit tokenised liability €20, credit ordinary deposit liability €20 | Retired value cannot transfer. If core credit is delayed, show redemption pending and retain the outstanding claim. |

Start with €200 ordinary and no tokens. Issue €80 and the customer has €120 ordinary plus €80 tokenised. Transfer €30 to a second customer at the same bank and redeem €20 from the original holder. Final positions are €140 ordinary and €30 tokenised for the first customer, €30 tokenised for the second. Across both holders the bank still owes €200. The two token balances mirror the €60 token liability. They add no further €60 of money.

If €60 of the €80 is already locked for redemption, a concurrent €20 transfer can reserve the remainder. €20.01 cannot. Serialize competing requests by issuer acceptance order. Unactivated units, outgoing locks and retired units awaiting core credit are never simultaneously spendable in both forms.

At a stable checkpoint the core tokenised liability equals outstanding issuer units, including locked units and excluding staged issuance. During transitions reconcile by ID. Add retired amounts pending core credit to outstanding units and include reclassified issuance awaiting activation exactly once. A transfer pending holder allocation changes the holder comparison but not aggregate supply. A missing journal makes verification inconclusive. Any unexplained excess spendable value fails.

## If customer credit precedes settlement

The base case has zero permitted advance exposure. A commitment alone cannot release a cent. To study the Swift-inspired timing separately, first designate which bank lends, the counterparty, currency, agreed credit line, maturity, settlement calendar, default treatment and authority to draw. Without all of them keep the feature disabled.

Illustrative boundary only. If a future EUR lender has a €1,000 line with €900 outstanding and no other reservations, €100 fits and €100.01 does not. Count pending authorizations against the same limit. An early €100 customer credit would debit a receivable and credit a customer liability. On settlement debit received cash and credit the receivable. Never credit the customer twice. A missed settlement leaves exposure outstanding and requires a case. No unilateral customer clawback. This illustration grants no credit and does not define a Moroccan lending arrangement.
See [[Exception-Comparison]] for the limits of reusing other products’ recovery procedures. No new reversal authority follows.
