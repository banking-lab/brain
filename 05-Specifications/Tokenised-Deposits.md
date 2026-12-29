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
