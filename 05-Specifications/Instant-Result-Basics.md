# The result of an instant payment

Draft for owner review · 2026-12-30 · These three rules say what the payer's bank does with the result of an instant payment, whatever the answer to one open question is: whether a payment without a result still counts against the payer's daily limit. They repeat the settled part of INS-06 to INS-09, INS-11 and INS-14 in [[Instant-Transfers]] and of LIM-01 in [[Payment-Rules]]. The shared evidence and failure rules are in [[Business-Specifications]], the public examples in [[Instant-Result-Cases]] and the sources in [[European-Credit-Transfers]]. T is the receipt of the order by the payer's bank, as in INS-15. Everything here is a local proposal for the fictional banks, and it grants no legal clearance.

**Limit use.** LIM-01 holds the question, and G002 waits for an answer. It is only about what a second order on the same day may still use. No rule here answers it. A bank that uses LIM-02 and LIM-03 in [[Open-Payment-Limit]] follows them, as the owner chose for the lab. As long as a bank uses neither them nor LIM-01, it goes, as a local choice, to REVIEW whether a second order that depends on it is accepted, and until the decision that order is refused before acceptance. An order that fits the limit either way is accepted, and one that exceeds it either way is refused as always. The money that was given back is free in every case. The question ends with a rejection. What a late success does to the limit of that day is part of it.

| Rule | Condition | Result |
|---|---|---|
| INS-17 | The payer's bank receives a valid result by T + 10,000 ms | Require the evidence that **Evidence at each bank** in [[Instant-Transfers]] asks for, and handle valid arrivals at the same moment before the timers. On proven success turn the hold into one final debit. On a definitive rejection lift the hold once and supply the reason. Tell the payer at once and free of charge. Record a missed target if the result came after 5,000 ms (INS-03), and another one after 9,000 ms (INS-05). A legal restriction follows ACC-25 and ACC-26 instead of the debit, and a holder event ACC-29 and ACC-30. A rejection still lifts the hold |
| INS-18 | No valid result by T + 10,000 ms | Lift only this hold, once, so that the account is as if this payment had not been ordered. Book no refund. Tell the payer at once and free of charge that it is not confirmed whether the money arrived. The payment stays unresolved between the banks. Never send it again, and never read the silence as a failure. Once the outgoing settlement is proven, record the amount once as an exposure of the bank against the settlement asset, also while the result is still missing, or reuse the entry that is already there. If a rejection has already lifted the hold, nothing is lifted again. **Limit use** applies to a second order |
| INS-19 | The first valid result arrives after the message of INS-18 | Tell the payer at once whether the payment succeeded or was rejected, with the details of a rejection. A definitive rejection ends the item without a second release if no settlement is proven. If one is, or is proven later, the exposure stays and REC-07 applies. After a success nothing is debited automatically, and the exposure of INS-18 is recorded once the settlement is proven. The message gives no right to collect. [[Unfinished-Payments]] says how the bank asks for the money |

## What comes from a source and what is a choice

- *Law (S051, Article 5a(4)(e) and (5)).* Telling the payer at once and free of charge whether the money is available at the payee, and restoring the account at once if no confirmation has come within ten seconds.
- *Scheme (S050, steps 7a to 8 and §4.2.3, unchanged in S039).* After a result that arrives within nine seconds, at once the debit or the lifted hold, and the message to the payer. If no result has come within ten seconds, at once the restored account and the message, as in the law. The message to the payer about a late result. The rule that silence is no failure, and that the bank keeps its money at the service reserved until a result comes.

S160 on the row of INS-18 supports only the comparison with an ordinary payment in the public examples.

These are choices of this lab:

- A result after nine and up to ten seconds is handled like one in time. The scheme describes a result within nine seconds and no result within ten, but none in between.
- A result at exactly ten seconds comes before the timer.
- The payer's bank asks for the proof that the payee can use the money, where the positive answer is enough in the scheme. [[Instant-Payment-Basics]] gives the reason.
- After ten seconds the payer hears that it is not confirmed whether the money arrived. The law asks whether the money was made available, and this is a reading of it for a bank that does not know.
- A legal restriction or a holder event can take the place of the debit, although the scheme names no such case.
- Each missed target is recorded.
- After a late success nothing is debited by itself. The scheme leaves this open, and Article 5a does not say either whether the bank may collect the money.
- The proven settlement of a restored payment is booked once as an exposure of the bank.

UNF-06 builds on INS-19 and not the other way round. A bank can follow INS-19 without having chosen how it asks for the money.

## How this fits the full rules

- The split settles nothing. [[Knowledge-Gaps]] keeps G002 for INS-07, INS-08, LIM-01, LIM-03 and REC-02, and [[Instant-Transfers]] keeps its text word for word, because the independent model in [[Verification-Model]] keeps a fingerprint of it.
- INS-06 and INS-14 share one row here. They differ only in the target of nine seconds, which INS-17 records.
- With the full rules every result is the same as before the split. If the two texts seem to differ, that is a mistake. The case goes to REVIEW and the texts are corrected.
- A rule that names only the three rules here does not wait for G002. It still waits if it has to know what a payment without a result does to a limit.
