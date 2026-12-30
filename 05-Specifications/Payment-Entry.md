# Payment entry

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These rules say what happens from the moment a customer of BE or FR starts to fill in a single euro payment until the bank has checked the order. They cover the route, the amount, the check of the payee's name and the right to use the account. [[Payment-Entry-Cases]] has public cases. [[Payment-Entry-Evidence]] and [[Payment-Amount-Evidence]] have the sources. Nothing here has been executed.

The set ends just before the money is set aside. The limits that a customer sets, the funds, the hold and the last check before sending are drafts in [[Payment-Rules]], [[Customer-Accounts]] and [[Bank-Configuration]]. Payments of MA customers and payments inside one bank use [[Payment-Rules]] for their route and their own checks. There are no fees, scheduled orders or bulk files. Also outside are paper orders, orders through another payment service, a code in place of the payee's name, and accounts that a bank holds for several payees.

**Words.** An *entry* is what the payer has filled in so far. An *order* is an entry that the payer authorised and that reached the bank with a retry key. If the account needs several signatures, it becomes an order with the last one, and the bank sends nothing on under a key before that. A *flag* is a setting of a bank that lets it send or receive one service.

## Routes

| From and to | Service | What the lab offers |
|---|---|---|
| BE and FR, both ways | Ordinary euro payment | SCT |
| BE and FR, both ways | Instant euro payment, on every day of the year | SCT Inst |
| MA with BE or FR, both ways | International payment | See [[Payment-Rules]] |
| Two accounts at the same bank | Local payment | See [[Payment-Rules]] |

| Rule | When | Decision |
|---|---|---|
| R1 | A payer asks for an ordinary payment in EUR from an account at BE to one at FR, or the other way | SCT is the route. It is open when CFG-02 passes for the ordinary service in this direction. The order passes the gates of ENT-09. |
| R2 | A payer asks for an instant payment in EUR from an account at BE to one at FR, or the other way | SCT Inst is the route, also at night and on closed days. It is open when CFG-02 passes for the instant service in this direction. The order passes the gates under ENT-01. |
| R6 | The banks, the service and the currency together are not in the table of routes | Refuse with UNSUPPORTED. Nothing is held or sent, and no other service takes its place. |

**Which bank.** BE, FR and MA are the three banks of this lab, not their countries. The number of the payee's account names its bank in the directory of the payer's bank. A number of a bank that a complete directory does not list falls under R6. That includes other banks in Belgium and France.

**No silent change.** If a service is not offered or not open, the bank says so and names a service that is open, if there is one. The payer has to choose it as a new entry. For example, somebody who asks for an ordinary payment to an account at the same bank learns that a local payment is possible.

## Gates

| Rule | When | Decision |
|---|---|---|
| ENT-09 | A payer enters or authorises an ordinary or instant payment | Go through **The eight gates** in their order. The first gate that does not pass gives the result, and later gates are not reported. In a preview the result of a payee check that has started is still shown. |
| ENT-08 | An ordinary payment in EUR | The amount is in EUR, from €0.01 to €999,999,999.99, both included, with at most two decimal places. |
| ENT-02 | An instant payment in EUR | The same range as for an ordinary payment, from the message format of the instant service. |
| ENT-01 | An instant payment in EUR | Apply ENT-09 with the range of ENT-02 and retries under ENT-06. |
| ENT-06 | The same instant order arrives again | Apply MSG-02 first. A retry uses no new capacity of a limit and never moves the time of receipt. |
| ACC-01 | The source account is closed, blocked for debits or in a currency that the product does not use, or the person has no right to order from it | Refuse before a hold with FORBIDDEN, ACCOUNT_CLOSED, ACCOUNT_BLOCKED or, for the currency, UNSUPPORTED. Hide everything about the account from a person without a right. |

### The eight gates

| Gate | Passes when | Otherwise |
|---|---|---|
| 1. Right | The session belongs to this bank, and the person has a recorded right to order from this account (CFG-05) | FORBIDDEN. The answer is the same whether or not the account or an earlier order exists. A right that cannot be read counts as missing |
| 2. Key, for an order only | MSG-02 finds that the key is new | The recorded result for the same terms, CONFLICT for changed terms, and REVIEW if the history cannot be read |
| 3. Source account | The account is open and debits are possible (ACC-01) | ACCOUNT_CLOSED or ACCOUNT_BLOCKED. REVIEW if the bank cannot tell whether debits are possible |
| 4. Payee | A name is given, and the account number has a valid form and valid check digits | NAME_MISSING, then INVALID_ACCOUNT |
| 5. Route | The combination is offered and the route is open | See **What closes a route** |
| 6. Amount | The amount is within the range of the service (ENT-08 or ENT-02) | INVALID_AMOUNT if it is missing, not a number, zero, negative or has more than two decimal places. Only after that FIELD_RANGE if it is above the range |
| 7. Payee check | The check of this entry for this name and number has ended with a result of VOP-01 to VOP-04 that was shown, and the payer chose to continue | PAYEE_CHECK_MISSING. If the payer chose to stop, there is no order |
| 8. Authorisation, for an order only | Every authorisation that the recorded agreement of the account asks for is there. Each is bound to this account, payee, amount, currency and service and was not used for another order. See **Shared authority for direct orders** in [[Bank-Configuration]] | NOT_AUTHORISED. REVIEW if the bank cannot tell whether it was used |

The result names are internal. The words for the customer are not part of this set, see [[Customer-Information]]. A reason that must stay secret is never shown.

**What closes a route.** Gate 5 looks at these points in this order. The directory of a run also shows each bank the flags of the others.

1. One of the two banks has no single version of its settings in force (CFG-01), or the directory is missing or cannot be read. The result is REVIEW.
2. The combination is not offered. The result is UNSUPPORTED under R6.
3. A flag of one of the two banks is off, or the link is down. The result is ROUTE_UNAVAILABLE, also if another flag is missing.
4. A flag or the state of the link is missing. The result is REVIEW.

A flag says what a bank offers. It is no right of a person. A flag that is off therefore counts as a service that is down in CFG-03, never as FORBIDDEN. A mandate in CFG-03 is one between banks, and a euro payment between BE and FR needs none.

**Entry and order.** While the payer fills in the entry, the gates only give a preview. The screen can ask for the fields in any order, but the name and the number of the payee come together. Gates that lack a field wait for it. The payee check starts as soon as gates 1 to 5 have passed and does not wait for the amount. A preview uses no key, creates no order and holds nothing, and the payer can correct every field as often as needed. It is no promise. The key is used for the first time when the authorised order reaches the bank. Then all eight gates run once more, except that gate 7 uses the finished check and does not ask again. They use what was in force at the time of receipt, also if a crash delays them. Only then can a result be final under MSG-02. REVIEW in a preview tells the payer that the bank cannot offer the payment now, and it alerts operations.

**Changes after the receipt.** What changes later does not change the result of a gate. A flag, the link or a block that changed counts in the steps after the gates, before anything is held or sent. Which version of a limit counts is decided in [[Payment-Rules]]. A freeze that is recorded meanwhile therefore stops the order there. A person who loses the right after the receipt has still given a valid order.

**After the gates.** The limit of a person who acts for the holder, the limit of the payer, any limit of the bank and the funds follow in the drafts named above. An order that passed the eight gates is not yet accepted.

**Blocked for debits.** A restriction can leave part of the money free. Then the account is not blocked for debits, and the test of the funds decides about the amount.

**How an amount is written.** The bank receives digits with at most one point, for example 50, 50.0 or 50.00. These three are the same amount. 1.000 has three decimal places and is refused. It never means one thousand. If a retry has more than two decimal places, its amount differs from every valid amount, so 1.000 after an order of 1.00 gives CONFLICT. A screen that lets the payer type a comma or spaces shows the amount in full before the authorisation. Nobody rounds or splits an amount.

**Two orders.** Two orders with different keys are two orders, even if all terms are equal. Each passes the gates by itself.

**Crash.** Nothing goes on from a preview that a crash cuts off, and the payer starts again. What was recorded stays recorded. An order follows MSG-02 after a crash.

## Check of the payee

| Rule | When | Decision |
|---|---|---|
| ENT-07 | A payer enters name and account number for a single electronic payment in EUR between accounts at BE and FR, or between two accounts at one of them | Offer instant payments wherever the bank offers ordinary ones. Check name and number free of charge as soon as both are entered and before the payer can authorise. If they do not match, warn that the money may go to somebody else and explain what continuing means for liability and a refund. |
| VOP-01 | The bank of the payee answers that they match | Show the match. Record whether the payer continues or stops. |
| VOP-02 | It answers that they almost match | Show the name that it returned and the warning of ENT-07. Record whether the payer corrects the entry, continues or stops. |
| VOP-03 | It answers that they do not match | Show the warning of ENT-07 and no other name. Record whether the payer corrects the entry, continues or stops. |
| VOP-04 | It gives no usable answer within five seconds, or answers that it cannot check | Say that the name is not verified and why, if the reason is known, and warn that the money may go to somebody else. Do not say that continuing weakens the payer's rights. Record whether the payer continues, stops or asks again. Never show it as a match or a mismatch. |

**Time.** The five seconds start when the payer's bank sends the question. An answer that arrives at exactly 5,000 ms counts. A later one is discarded, also if the payer has not authorised yet. The bank records only that it came late. The payer can ask for a new check. A check service that is down alerts operations and does not close the route.

**What the payee's bank answers.** The run declares for each account which entered names give a match and which almost match. No method of comparing names is part of this lab.

- *Several holders.* One of them is enough. If the name almost matches, only the name of that holder is returned and never that of another.
- *A company.* Its legal name or a trade name that the bank has recorded can match.
- *No such account.* If the bank does not hold the number, or the account is closed, it answers that it cannot check, with the reason that it holds no open account with this number. The result is VOP-04.
- *A blocked account.* The check compares only name and number and says nothing about a block.

**How long a check counts.** It belongs to one entry with one name and one number. If either changes, the bank checks again. A changed amount needs no new check. The entry and its check end when the payer leaves it or signs out, or when its order is recorded under a key. A retry of that order needs no new check. Every other order does, also one that corrects a refused order or pays the same person again.

*Several signatures.* An entry that waits for another signature stays open when a signer leaves or signs out. How long it waits is in [[Account-Mandates]]. The last signer gets a new check, and this is the one that counts at gate 7. If its result differs from the one that the others saw, everybody signs again. An order that arrives under a key without all signatures is refused at gate 8, and the key then holds the refusal.

**What a check does not do.** For one entry, the law lets the payer continue after any result. No result authorises, books or blocks a payment, and a match is no guarantee. The warning never says that a refund is excluded or promised. The consequences of a missing or wrong check are not part of this set, see [[Wrong-Account-Payments]].

If both accounts are at the same bank and in EUR, the bank asks itself and the same four results apply.

## Who learns what

- The payer sees the result of each gate that stopped the entry and can correct it. The customer is told of a refused order. The form of this notice is not part of this set.
- The payee's bank learns only the name and the number that it is asked about. It does not learn the amount or whether a payment follows.
- The payee learns nothing about an entry, a check or a refused order.

**Records.** OPS-01 to OPS-09 in [[Operational-Evidence]] apply. For each order, and for each entry that the payer stopped after a check, record the result of every gate that ran, the versions of the settings, the times of the question and the answer about the payee, what was shown and what the payer chose. Records for operations hold no name and no account number. If one of these records is missing, a judgment that needs it is inconclusive.

## Sources and choices

The sources settle the range of the amounts (S067 and S068), the duty to offer instant payments wherever ordinary ones are offered and the free check before the authorisation of each payment (S051), the five seconds, that a late answer is discarded, that only a name that almost matches is returned, and how several holders are treated (S042). A run can switch instant payments off while ordinary ones stay on. This tests a failure and is no offer that the law would allow.

These points are choices of this lab: the order of the gates, the names of the results, the preview, that a flag that is off wins over a missing one, the way an amount is written, that an answer at exactly 5,000 ms counts, that a match is always shown, the warning and its words on liability after an almost matching name, the new check for the last of several signers, that a closed account is answered in the same words as an unknown one, and that a changed amount needs no new check.
