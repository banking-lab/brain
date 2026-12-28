# Delayed confirmation

Status — proposed public example. This simplified transfer does not claim compliance with a payment scheme.

**Request.** Send €50 from a fictional account at Bank A to one at Bank B. If the request times out, find out what happened and avoid a duplicate payment.

1. Start with €200 at the sender and €20 at the receiver. Use a fee-free transfer and no concurrent activity.
2. Submit the instruction. Delay its confirmation after Bank B records the credit.
3. Let the operator investigate through normal bank interfaces. Record the status visible at that moment.
4. Release the confirmation and reconcile both banks’ histories.

**Expected result.** One €50 debit and one €50 credit leave €150 and €70 respectively. No unrelated accounts change. A duplicate debit followed by a refund fails even when final balances look right. A timeout alone cannot justify reporting success or failure.

**Open questions.** What identifier survives a retry? What proves settlement? Which status can the operator observe before confirmation? If the judge cannot read a required history, record an inconclusive trial. See [[Independent-Judge]].
