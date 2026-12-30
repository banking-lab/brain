# Unfinished payments

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note gives an end to four situations that other rules leave open. The payer wants to withdraw an international order. An international payment has no result. An international payment has arrived but cannot be credited. A payment succeeds after the payer already has the money back. Sources and limits are in [[Unfinished-Payment-Evidence]]. Public cases are in [[Unfinished-Payment-Cases]].

**Which rule comes first.** [[Correspondent-Operations]], [[Foreign-Exchange]] and [[Moroccan-Exchange-Controls]] say how an international payment is booked. A restriction or a closed account follows [[Account-Lifecycle]], a dead holder or one who lost control [[Account-Holder-Events]], a stop [[Stopped-Payments]] and a payment that the payer denies [[Payment-Exceptions]]. Money that names no payment or payer follows EXC-01 to EXC-03, and so does money whose instruction stays invalid or unsupported after the second check in [[Message-Contracts]]. A valid instruction with an account number that does not exist stays under UNF-05. These rules never shorten a time that a law or one of these notes sets. Two exceptions put this note first. COR-02 lets the payer's bank release a hold only on a definitive failure, and UNF-03 adds the end of the agreed time as a second reason. Silence before that end still releases nothing. ACC-13 makes a named open item payable only on a failure, and UNF-03 adds the same end. Both exceptions belong to the first choice at the end of this note.

**Words.** An *international payment* uses R3 or R4 in [[Payment-Rules]]. The payee's bank *has the money* from the moment at which FR credits its deposit. If FR is the payee's bank, that is the moment of the booking at FR. A *common business day* is a day on which the payer's bank, FR and the payee's bank are all open. An order counts as received when it reaches the payer's bank on a business day of that bank before its cut-off time, and otherwise on the next one. The proposed cut-off is 16:00 in local time, as in SCT-01. Day 1 is the first common business day after that day. The agreed time ends when day 4 ends at the payer's bank. Any other step due on a day may be taken until that day ends at the bank that must act. Periods are counted as in [[Counting-Periods]] unless a rule here says otherwise.

| Rule | Condition | Proposed decision |
|---|---|---|
| UNF-01 | A customer is about to order an international payment | The bank and the payer agree that the payee's bank has the money by the end of common business day 4. This is the *agreed time* wherever another note uses that word. The order shows the day and says that crediting the payee can take longer, above all at MA. |
| UNF-02 | An accepted international order has not been sent when its **Time limit** in [[Stopped-Payments]] passes | Never send it any more. Refuse it in one durable step with the sending, lift its hold once and give the notice of the refusal. While an opposition runs, the refusal, its notice and the end of the hold wait, and **How a stop ends** in [[Stopped-Payments]] says when they follow. Under a restriction ACC-09 decides about the order, its hold and the notice, with the original clocks. In neither case is the order sent after the time limit. |
| UNF-03 | An international payment was sent, its hold is still in place, and when the agreed time ends nothing proves whether FR booked it | Follow **No proof of the booking**. |
| UNF-04 | The payee's bank has the money, but the payer's bank has no proof that the payee was credited | A debit that the payer already had stands. Follow **Booked but not credited**. |
| UNF-05 | The payee's bank has the money of an international payment and cannot credit it | Follow **Money that cannot be credited**. |
| UNF-06 | A payment settled and the payee was credited, but the payer had already got the money back under INS-07, SCT-18, UNF-03 or the line of WAP-08 on a bank between that passed on less | Follow **Success after the money was given back**. |
| UNF-07 | The payer wants to withdraw an international order that has not been sent or, at MA, not yet debited | Follow **Withdrawal before sending**. |

## Withdrawal before sending

| Payer's bank | Until when |
|---|---|
| BE and FR | Until the order counts as received. An order placed after the cut-off or on a closed day counts as received on the next business day, so it can be withdrawn until 09:00 on that day, when SCT-02 deems an order received. That such a withdrawal always counts is a reading of this lab. SCT-02 still sends one for an ordinary transfer to review. After that the law gives the payer no right to withdraw it, also if the payee's bank is outside the Union (S077, Articles 2(4) and 80, S335, L133-1 IV and L133-8, and S371, VII.2 §1 and VII.50). The bank says so at once, and the order follows its own rules, also a stop. The payer can ask for the money back after the settlement, see [[Wrong-Account-Payments]] |
| MA | Until the debit or until the hold ends under UNF-03, whichever is first, also after sending. A later wish is a request for the money back and stops no question under UNF-06. That the end of the hold ends the right too is a reading of this lab. See step 1 of **No proof of the booking** and [[Moroccan-Exchange-Controls]] |

The law lets the bank and the payer agree on a withdrawal after the receipt. The draft does not use that, as in SCT-01, so that no employee can undo a received order. The owner can choose otherwise below. A withdrawal in time is recorded in one durable order with the sending. It ends the order, lifts the hold once, unless an opposition under [[Stopped-Payments]] keeps it, and is confirmed at once. A payer who says that they never gave the order denies it, and EXC-09 comes first. A payer who fears a fraud follows [[Stopped-Payments]].

## No proof of the booking

This concerns BE and MA as the payer's bank. FR decides from its own book, where the booking is also the payer's debit (COR-03). If FR cannot read the book, it restores it first, with an owner and a review on every business day. It lifts no hold and opens no exposure before that, because the payer may already have been debited. If the restored book shows no booking and the time limit has passed, UNF-02 applies.

1. *Before the agreed time ends.* REC-03 opens the investigation as before. If the payer asks, the bank says that the result is open and on which day the hold ends at the latest. At MA the bank accepts a withdrawal until the debit, and [[Moroccan-Exchange-Controls]] says what follows. This follows Article 521 of S250 as a local choice. Article 330 can be read the other way for an order given with a login, see **Orders already given** in [[Lost-Logins]]. On day 4 the bank also tells FR not to book the payment after the end of that day. FR records this limit with the instruction and tests it in the same step as the booking under COR-03. A booking before the limit stands. After it FR books nothing and sends a rejection. Until FR proves one of the two, the result stays open.
2. *When it ends.* Use every answer that is there at the end of day 4. If the booking is proven, debit the payer once. If a rejection is proven, lift the hold under REC-04. If neither is proven, lift the hold once, directly after the end of day 4 and not before. Nothing is credited, because nothing was debited. Alert operations and keep asking FR.
3. *What the payer learns.* On day 4 the notice that INF-04 asks for says that the result is open and that the hold ends after that day unless a result comes. The next text goes out with the release, at the latest on the next business day. It says that the money can be used again, as far as nothing else restricts it. The payment may still arrive. At MA the invoice or other basis of the payment stays used while the result is open, so MAD-07 sends a second order for it to REVIEW. If the payer orders it a second time, the payee may be paid twice.
4. *A rejection comes later.* It closes the case and moves no money.
5. *The booking is proven later.* Record it once as a bank exposure and credit the deposit asset at FR. Do not debit the customer. At MA use the unresolved outflow in EUR and make no exchange. Then UNF-04 applies until the credit of the payee is proven, and UNF-06 after that.

**Restrictions and holder events.** They do not prolong the hold. The released amount returns to the balance under ACC-11 or ACC-18 and falls under whatever restricts that balance, so it can be frozen or attached and need not become free to spend. ACC-10 and ACC-17 contest a held amount when the settlement is proven while the hold still exists. In that case the result is known and these steps do not apply. An amount that another rule contested before, such as **Dead holder's login or card** in [[Account-Holder-Events]], stays under that rule. A stop on the payer's money covers the released amount for as long as the stop lasts.

**Closing.** A notice period does not prolong the hold either. If the account ends before the agreed time, ACC-13 makes the held money a named open item. When the agreed time then ends without a result, the item becomes payable under ACC-11, unless a restriction covers it. As long as it is not paid out, a booking that is proven later settles against it, as ACC-13 says and as far as no restriction keeps it contested. The bank decides the payout and the settlement in one durable order. The item counts as paid out once the payout is sent. The bank tells the former holder so together with the news that the money can be collected. A booking that is proven after the payout is a bank exposure and follows step 5. If the payout then fails, the money that comes back settles it first, see step 6 of **Paying** in [[Former-Holder-Money]].

Without this rule the payer's money stays blocked until somebody finds a result, which can be never. With it the bank carries the risk of a late booking. FR answers to a bank and not to the customer, so the bank can shorten the doubt and the customer cannot. That is why the draft puts the risk there.

## Booked but not credited

1. On the day on which the agreed time ends, or on the day on which the booking is proven if that is later, the payer's bank tells the payer when the payee's bank got the money, as far as this is proven. It asks the payee's bank through FR whether the payee was credited.
2. The payee's bank credits the payee as its own rules require. If it cannot, UNF-05 gives the last day for the decision.
3. All days here count from the day on which the payer's bank has proof of the booking. It repeats the question on every fifth common business day and tells the payer the state. The interval follows a guideline for banks (S470).
4. The payer gets money back only from a return or from a rule that makes a bank refund. Such rules are WAP-05 and WAP-07 for another account than the ordered one and EXC-07 to EXC-11 for a payment that was not ordered. Silence alone gives no refund, because the payee may have been paid.
5. After common business day 15 without an answer, the case goes to the last decision maker. That person writes to the management of the payee's bank and tells the payer which legal steps are open. At MA the payer's bank answers for the mistakes of the banks it uses (S250, Article 523). REVIEW decides within five business days whether such a mistake is proven. If it is, *Compensation* in [[Customer-Information]] says what the payer gets. If the answer still does not come, the question is repeated every fifth common business day and the same person reviews the case once a month. The case ends with a proven credit, a return or a refund. The fifteen days are a proposed value.
6. If the payer was never debited because UNF-03 lifted the hold, the bank carries the amount. The payer is not asked to pay while the credit is unproven. If day 15 passes, the last decision maker, as **When the rules leave a doubt** in [[Account-Lifecycle]] names that person, decides within five business days whether to claim the money from the payee's bank or to book it as a loss. At MA the claim against the payee's bank is possible, but the amount stays an exposure in EUR with a monthly review until G004 is decided. If the credit is proven afterwards, UNF-06 starts then.

## Money that cannot be credited

This covers an account number that does not exist, a closed account, and an account at MA that was opened at a distance from abroad and still waits for its first credit from the holder's own account. It also covers money at MA whose purpose or documents are not cleared.

1. *First tests.* A freeze, another restriction or a suspicion that could reach the money keeps it, as [[Account-Lifecycle]] and [[Stopped-Payments]] say. For a closed account **Settled before closing, credited after** in [[Account-Lifecycle]] decides whether the money belongs to the former holder. Only money that passes both tests goes on here.
2. *Book it.* Record it once in suspense in EUR.
3. *BE and FR.* The days count from the day on which this bank has proof that it has the money. A proof that comes later than the booking is recorded as an incident. The time of the booking still decides whether the account was closed. Send the money back by the end of the third business day after the day of the proof. If the only fault is a missing or doubtful detail that the sending bank can correct, ask on day 1. The payment goes on only if an authenticated answer comes before the return is sent and says that the payer's order already held the right detail or that the payer has agreed to the new one. Otherwise the return goes out on day 3.
4. *MA.* The days count in the same way. Money that names an eligible payee is credited as soon as MAD-06 and the rule for its purpose allow it. The immediate access that Moroccan rules ask for is never delayed until the days named here. If something is missing, ask on day 1. On day 3 compliance decides whether to credit, to send back or to wait for a named document. It can wait until day 10 at most. On that day the bank credits the money or sends it back if MAD-06 and MAD-09 allow it. If they allow neither, the bank asks the competent Moroccan authority on the next business day for permission to do one of the two and names an owner. It tells the sending bank that the money is held and is not credited. The question is repeated every fifth business day until an answer comes.
5. *How to send it back.* Two operators approve. Check restrictions and suspicion again in the step that sends it. Send the whole amount once, in EUR and without a fee, on the path by which it came, as a new linked payment that names the original and a true and permitted reason. While its result is unknown, send nothing else. After the agreed time of UNF-01, counted from the return, ask FR on every fifth business day. After day 15 the last decision maker reviews it once a month until the result is proven. A proven failure puts the money back in suspense, and the bank tries again on the next business day once the cause is removed.
6. *At the payer's bank.* The money follows **Returned payments** in [[Account-Lifecycle]]. At MA a difference in dirhams stays open under G004.

The three days copy SCT-12, which binds only the euro schemes. The ten days copy the holding period that the owner chose for unmatched money. No source sets a day for an international return.

## Success after the money was given back

The payee has the money, the payer has it too, and the bank carries the amount as an exposure. These steps give the decision that INS-08 and SCT-18 leave open. They do not say when a refund was due (G014) or how the daily limit counts the payment (G002).

1. *Tell the payer* at once that the payment arrived after all and that the bank has not debited it.
2. *Check.* For an instant or ordinary payment whose credit is not proven, the bank asks as in steps 3 and 6 of **Booked but not credited**, and counts from the proven settlement. By the end of business day 5 after both the settlement and the credit of the payee were proven, two operators record four points. The payment settled. The payee was credited. The payer got the money back and nothing of it has returned to the bank. No denial, wrong account case, mistake by a bank or effective withdrawal by the payer explains the payment. If one does, its own rule applies and these steps end. Two exceptions hold. If the payer's bank sent the right amount and debited either that amount or nothing, and a bank between passed on less, the steps go on for the part that the payee received. If the payer's bank itself debited or sent a wrong amount, WAP-08 alone decides. If the payer denies the payment before the debit under step 4 or the decision under step 5, the steps end. The denial can still be taken back until the decision under EXC-13, as long as the payer was never debited or already has the money back. A company can accept the order in the same time under **A company and its director** in [[Payment-Exceptions]]. The steps then start again with a new question. A debit in such a case always needs the agreement of step 4. A denial after a debit follows EXC-09. A denial after the decision under step 5 stops a claim, and EXC-09 decides. For a withdrawal at MA that is **Independent checks** in [[Moroccan-Exchange-Controls]], and the payer is not asked to pay.
3. *Ask.* On the same day the bank asks the payer to agree to one debit. The text names the payment, the amount and the last day for the answer. It says that the payee was paid, that the bank debits nothing without agreement, and that it may otherwise claim the amount. The payer has 14 calendar days. Silence means no.
4. *With agreement* debit once, at most the open exposure or the loss booked for it, and only from free money, with the value date of that day. If the free money is less, debit nothing and ask whether the payer wants to pay in parts. Each part then needs its own agreed amount and day. If no agreement on parts exists 14 calendar days later, or a part is not paid, step 5 applies to what is open and counts from that day. If the amount was already booked as a loss, the debit reverses that loss. On a joint account everyone whose signature the account needs must agree. This is no debit under ACC-24, because the money went back to this same account and a holder or agent of it ordered the payment. A restriction, death or loss of control follows its own rule, and agreement alone is then not enough. Nothing is debited from money owed to a former holder, who can only pay separately. At MA this step stays closed until the owner has decided G004, because the exposure is in EUR and the payer's money in MAD. Steps 3 and 5 wait for the same reason, because no rule says in which currency the bank could claim. Two operators record the exposure in EUR with an owner and review it once a month.
5. *Without agreement* debit nothing. By the end of business day 10 after the last day for the answer, the last decision maker decides with legal advice either to claim the amount outside the account or to book it as a loss. The claim changes nothing on the account. If a court or the payer later settles it, the money clears the exposure.
6. *Money that comes back later* first covers the open exposure or the booked loss. The payer gets only what was debited under step 4 and is still missing.

**Outside bodies.** If a mediator has the complete request about this payment, CPL-07 comes first. The bank then neither asks nor collects until the case has a result or is refused. The days that were left run on after that.

An operator who took part in the payment does not decide steps 2 and 5 alone. Until the decision the exposure stays open with an owner and its age.

## Choices for the owner

**When does the hold end?** No law that was read sets a time for a payment between BE or FR and MA.

| Choice | For the payer | For the bank |
|---|---|---|
| A. No end, as today | The money stays blocked until a result is found | No risk |
| B. Agreed time of four days, then the hold ends. Suggested | The money is blocked for four days at most. If the payment arrives later, the payer is asked to pay it. At MA that waits for G004. After a closing the bank uses the money that it still owes to the former holder | It carries the amount if the booking comes later and the payer does not agree |
| C. Agreed time of four days, then REVIEW decides within five more business days | Nine days at most, and only if REVIEW is on time | It can wait for an answer from FR, so the risk is smaller |
| D. Agreed time of one day, then the hold ends | One day | More payments run late, and the risk is higher |

Four days is the usual time that the Banque de France names for the public (S541). It is also the longest time that EU law allows by agreement inside the Union.

**Can the payer still withdraw a received order at BE or FR?**

| Choice | For the payer | For the bank |
|---|---|---|
| A. No, as for ordinary transfers. Suggested | A mistake can be repaired only by asking for the money back | One rule for every product, and no employee undoes a received order |
| B. Yes, until the order is sent | A mistake noticed at once costs nothing | It must agree to this in the contract and test it in the same step as the sending. At FR it could even charge for it |

**Other values**

| Value or choice | Suggestion | Alternative |
|---|---|---|
| Return of money that BE or FR cannot credit | Three business days | The next business day, which leaves no time to ask |
| Decision at MA | Day 3, at the latest day 10 | Another period |
| Payment that succeeds after the money was given back | Ask the payer, then claim or bear the loss | Debit without agreement if the contract allows it. No text was found that says whether that is fair |
| Time for the payer to answer | 14 days | Another period |
| Debit with agreement at MA | None until G004 is decided | The dirhams of the original order, never more, and the bank bears the difference in the rate |
