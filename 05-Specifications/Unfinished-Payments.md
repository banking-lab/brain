# Unfinished payments

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note gives an end to three situations that other rules leave open. An international payment has no result. An international payment has arrived but cannot be credited. A payment succeeds after the payer already has the money back. Sources and limits are in [[Unfinished-Payment-Evidence]]. Public cases are in [[Unfinished-Payment-Cases]].

**Which rule comes first.** [[Correspondent-Operations]], [[Foreign-Exchange]] and [[Moroccan-Exchange-Controls]] say how an international payment is booked. A restriction or a closed account follows [[Account-Lifecycle]], a dead holder or one who lost control [[Account-Holder-Events]], a stop [[Stopped-Payments]] and a payment that the payer denies [[Payment-Exceptions]]. Money that names no payment or payer follows EXC-01 to EXC-03. These rules never shorten a time that a law or one of these notes sets.

**Words.** An *international payment* uses R3 or R4 in [[Payment-Rules]]. The payee's bank *has the money* from the moment at which FR credits its deposit. If FR is the payee's bank, that is the moment of the booking at FR. A *common business day* is a day on which the payer's bank, FR and the payee's bank are all open. Day 1 is the first such day after the order counts as received. A step due on a day may be taken until that day ends at the bank that must act.

| Rule | Condition | Proposed decision |
|---|---|---|
| UNF-01 | A customer is about to order an international payment | The bank and the payer agree that the payee's bank has the money by the end of common business day 4. This is the *agreed time* wherever another note uses that word. The order shows the day and says that crediting the payee can take longer, above all at MA. |
| UNF-02 | An accepted international order has not been sent when the agreed time ends | Refuse it in one durable step with the sending, lift its hold once and give the notice of the refusal. An opposition or a restriction that must keep the money prevails. |
| UNF-03 | An international payment was sent, its hold is still in place, and when the agreed time ends nothing proves whether FR booked it | Follow **No proof of the booking**. |
| UNF-04 | The payee's bank has the money, but the payer's bank has no proof that the payee was credited | The payer's debit stands. Follow **Booked but not credited**. |
| UNF-05 | The payee's bank has the money of an international payment and cannot credit it | Follow **Money that cannot be credited**. |
| UNF-06 | A payment settles after the payer got the money back, under INS-07, SCT-18 or UNF-03 | Follow **Success after the money was given back**. |

## No proof of the booking

This concerns BE and MA as the payer's bank. FR reads its own book. If FR cannot read it, the same steps apply there.

1. *Before the agreed time ends.* REC-03 opens the investigation as before. If the payer asks, the bank says that the result is open and on which day the hold ends at the latest. At MA the payer can still withdraw the order until the debit (S250, Article 521), and [[Moroccan-Exchange-Controls]] says what follows.
2. *When it ends.* Ask FR once more by the original reference and use an answer that is already there. If the booking is proven, debit the payer once. If a rejection is proven, lift the hold under REC-04. If neither is proven, lift the hold once by the end of the same day. Nothing is credited, because nothing was debited. Alert operations and keep asking FR.
3. *What the payer learns.* The money can be used again. The payment may still arrive. If the payer orders it a second time, the payee may be paid twice.
4. *A rejection comes later.* It closes the case and moves no money.
5. *The booking is proven later.* Record it once as a bank exposure and credit the deposit asset at FR. Do not debit the customer. At MA use the unresolved outflow in EUR and make no exchange. Then UNF-06 applies.

If a restriction or a holder event already made the held amount contested, it stays contested. ACC-10 or ACC-17 then decides, and the end of the agreed time frees nothing. Where a restriction leaves the order uncovered, the hold ends as above and ACC-11 says what the restriction then takes.

Without this rule the payer's money stays blocked until somebody finds a result, which can be never. With it the bank carries the risk of a late booking. FR answers to a bank and not to the customer, so the bank can shorten the doubt and the customer cannot. That is why the draft puts the risk there.

## Booked but not credited

1. On the day on which the agreed time ends, or on the day of the booking if that is later, the payer's bank tells the payer when the payee's bank got the money, as far as this is proven. It asks the payee's bank through FR whether the payee was credited.
2. The payee's bank credits the payee as its own rules require. If it cannot, UNF-05 gives the last day for the decision.
3. The payer's bank repeats the question on every fifth common business day and tells the payer the state. The interval follows a guideline for banks (S470).
4. The payer gets money back only from a return or from a rule that makes a bank refund. Such rules are WAP-05 and WAP-07 for another account than the ordered one and EXC-07 to EXC-11 for a payment that was not ordered. Silence alone gives no refund, because the payee may have been paid.
5. After common business day 15 since the booking without an answer, the case goes to the person who decides for the bank last. That person writes to the management of the payee's bank and tells the payer which legal steps are open. At MA the payer's bank answers for the mistakes of the banks it uses (S250, Article 523). REVIEW decides whether such a mistake is proven. The fifteen days are a proposed value.

## Money that cannot be credited

This covers an account number that does not exist, a closed account, and an account at MA that was opened at a distance from abroad and still waits for its first credit from the holder's own account. It also covers money at MA whose purpose or documents are not cleared.

1. *First tests.* A freeze, another restriction or a suspicion that could reach the money keeps it, as [[Account-Lifecycle]] and [[Stopped-Payments]] say. For a closed account **Settled before closing, credited after** in [[Account-Lifecycle]] decides whether the money belongs to the former holder. Only money that passes both tests goes on here.
2. *Book it.* Record it once in suspense in EUR.
3. *BE and FR.* Send it back by the end of the third business day of this bank after the day on which it had the money. If the only fault is a missing or doubtful detail that the sending bank can correct, ask on day 1. A clear authenticated answer before the return is sent lets the payment go on. Otherwise the return goes out on day 3.
4. *MA.* Money that names an eligible payee is credited as soon as MAD-06 and the rule for its purpose allow it. The immediate access that Moroccan rules ask for is never delayed until the days named here. If something is missing, ask on day 1. On day 3 compliance decides whether to credit, to send back or to wait for a named document. It can wait until day 10 at most. On that day the bank credits the money or sends it back if MAD-06 and MAD-09 allow it. If they allow neither, the bank asks the competent Moroccan authority on the next business day for permission to do one of the two and names an owner. It tells the sending bank that the money is held and is not credited. The question is repeated every fifth business day until an answer comes.
5. *How to send it back.* Two operators approve. Check restrictions and suspicion again in the step that sends it. Send the whole amount once, in EUR and without a fee, on the path by which it came, as a new linked payment that names the original and a true and permitted reason. While its result is unknown, send nothing else.
6. *At the payer's bank.* The money follows **Returned payments** in [[Account-Lifecycle]]. At MA a difference in dirhams stays open under G004.

The three days copy SCT-12, which binds only the euro schemes. The ten days copy the holding period that the owner chose for unmatched money. No source sets a day for an international return.

## Success after the money was given back

The payee has the money, the payer has it too, and the bank carries the amount as an exposure. These steps give the decision that INS-08 and SCT-18 leave open. They do not say when a refund was due (G014) or how the daily limit counts the payment (G002).

1. *Tell the payer* at once that the payment arrived after all and that the bank has not debited it.
2. *Check.* By the end of business day 5 after the settlement was proven, two operators record four points. The payment settled. The payee was credited. The payer got the money back and nothing of it has returned to the bank. No denial, wrong account case or mistake by a bank explains the payment. If one does, its own rule applies and these steps end.
3. *Ask.* On the same day the bank asks the payer to agree to one debit. The text names the payment, the amount and the last day for the answer. It says that the payee was paid, that the bank debits nothing without agreement, and that it may otherwise claim the amount. The payer has 14 days. Silence means no.
4. *With agreement* debit once, at most the open exposure and only from free money, with the value date of that day. If the free money is less, debit nothing and ask whether the payer wants to pay in parts. On a joint account everyone whose signature the account needs must agree. A restriction, death or loss of control follows its own rule, and agreement alone is then not enough. Nothing is debited from money owed to a former holder, who can only pay separately.
5. *Without agreement* debit nothing. By the end of business day 10 after the last day for the answer, two operators decide with legal advice either to claim the amount outside the account or to book it as a loss. The claim changes nothing on the account. If a court or the payer later settles it, the money clears the exposure.
6. *Money that comes back later* first covers the open exposure or the booked loss. The payer gets only what was debited under step 4 and is still missing.

An operator who took part in the payment does not decide steps 2 and 5 alone. Until the decision the exposure stays open with an owner and its age.

## Choices for the owner

**When does the hold end?** No law that was read sets a time for a payment between BE or FR and MA.

| Choice | For the payer | For the bank |
|---|---|---|
| A. No end, as today | The money stays blocked until a result is found | No risk |
| B. Agreed time of four days, then the hold ends. Suggested | The money is blocked for four days at most. If the payment arrives later, the payer is asked to pay it | It carries the amount if the booking comes later and the payer does not agree |
| C. Agreed time of four days, then REVIEW decides within five more business days | Nine days at most, and only if REVIEW is on time | It can wait for an answer from FR, so the risk is smaller |
| D. Agreed time of one day, then the hold ends | One day | More payments run late, and the risk is higher |

Four days is the usual time that the Banque de France names for the public (S541). It is also the longest time that EU law allows by agreement inside the Union.

**Other values**

| Value or choice | Suggestion | Alternative |
|---|---|---|
| Return of money that BE or FR cannot credit | Three business days | The next business day, which leaves no time to ask |
| Decision at MA | Day 3, at the latest day 10 | Another period |
| Payment that succeeds after the money was given back | Ask the payer, then claim or bear the loss | Debit without agreement if the contract allows it. No text was found that says whether that is fair |
| Time for the payer to answer | 14 days | Another period |
