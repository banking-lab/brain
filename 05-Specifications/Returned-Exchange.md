# When a payment comes back at another exchange rate

Draft for owner review · 2026-12-31 · These five rules say what the bank at MA does when money that it exchanged comes back or goes back and the rate has changed. The first four hold whatever the answer to the open question of G004 is. That question is whether a customer who gets less, without anybody's mistake, can ask the bank for the rest. The law gives no clear answer. RTX-05 holds what the owner chose for the lab on 31 December 2026, see [[Decision-Log]]. It is a careful result under [[Careful-Results]] and no statement about the law, and a lawyer checks it before any real use. The law and the practice are in [[Returned-Exchange-Law]]. The shared evidence and failure rules are in [[Business-Specifications]], the public examples in [[Returned-Exchange-Cases]]. Only the sentences between “ and ” are the owner's words. Everything else here is a local proposal for the fictional banks.

**What they rest on.** These rules set amounts. Two drafts beside them rest on careful results that are not legally confirmed, and these rules do not make them any surer. UNF-10 sets the day of a credit at MA. UNF-09 decides when MA pays from its own money. A bank without UNF-09 never meets the first case of RTX-03, so the matrix names no link.

**Where they apply.** Only MA exchanges money. BE and FR keep euro accounts, so a return brings them euros and no rate. A hold that is released brings no difference either, because nothing was exchanged. A bank that does not use RTX-05 sends its question to REVIEW, as **Open part** in [[Corridor-Basics]] says.

**What comes first.** A freeze, another restriction, a suspicion and the rules on a closed account, a death or an insolvency decide who may use the money. The rules here only say how much it is.

| Rule | Condition | Result |
|---|---|---|
| RTX-01 | A payment out of MA was debited in dirhams, and its euros come back | Follow **The euros are sold and the customer gets the result**. |
| RTX-02 | The same, and a mistake of MA or of a bank that it used caused the return, a delay or a loss | Follow **The bank's own mistake**. |
| RTX-03 | Euros come back for a payment that MA had already made good to its customer, or never debited | Follow **The difference on the bank's own money**. |
| RTX-04 | A payee at MA was credited in dirhams, and the euros are to go back to BE or FR | Follow **Money that goes back abroad**. |
| RTX-05 | The case of RTX-01, and neither MA nor a bank that it used made a mistake that caused the loss | “This covers a payment from a customer of MA to BE or FR that was debited in dirhams and comes back in euros, when neither the bank nor a bank that it used made a mistake that caused the loss. It does not cover a payment that the bank has already given back to the customer, or one that the customer did not order. The bank sells the euros at the rate of the day and credits what the sale brings. Charges of other banks that the bank can show may be missing. If euros are missing without an explanation, the bank adds what they had cost at the first rate. A gain on the rate always goes to the customer. A loss on the rate goes to the customer only if the bank said before the customer confirmed the order that this can happen. Without that warning the bank makes good the loss. A freeze, another restriction, a suspicion and the rules on death and insolvency come first.” See **When nobody made a mistake**. **Not legally confirmed (LR011).** |

## The euros are sold and the customer gets the result

1. *Book.* MAD-17 books the euros once. If the customer was debited and no exposure stands for the payment, they stand in suspense for this customer.
2. *Sell.* When MAD-16 allows the credit, the bank sells them on the same day at its rate of that day. The sale must not be later than the third working day after the arrival (S066, Articles 13 and 22). While papers are missing, MAD-16 allows no exchange, so the sale can come too late. **Too late** under **Dirhams on the day of the sale** in [[Morocco-Lab-Choices]] then applies. If the rate fell after the third day through a mistake of the bank, RTX-02 applies. Otherwise RTX-05 covers that part like the rest. The first exchange stays in the books as it was. Nobody undoes it at its old rate.
3. *Credit.* The customer gets the whole result of the sale, also if it is more than the first debit. For this **Returned payments** in [[Account-Lifecycle]] gives way, because it stops at the amount of the debit. The credit follows on the day that UNF-10 sets, or without UNF-10 at the latest when the sale is settled. MA takes no fee for the return.
4. *Missing euros.* If fewer euros come back than went out, MA credits what the sale brings. It names each charge that another bank shows. For a gap that nobody has shown it asks the bank that sent the money, on the same day. After 15 business days without an explanation the gap counts as a mistake of a bank that MA used. MA then adds what the missing euros had cost at the first rate, and nothing for the euros that came back. The 15 days are a proposal.
5. *Tell.* The notice of the same day names both payments, the euros, both rates, both amounts in dirhams, each charge and the reason for the return. If the customer gets less, it names the difference, says that REVIEW looks for the cause and by which day, and that the customer can complain. It does not say yet who bears it.
6. *Keep the difference visible.* The bank records it with its cause and an owner. It does not book it as income, as a loss or as a debt of the customer. REVIEW decides on the cause within five business days. If there was a mistake, RTX-02 applies, and if there was none, RTX-05. The customer learns the result, the reason and who bears the difference.
7. *Before the order.* The bank says on the page where the customer confirms the order, or at the counter before the signature, that a payment that comes back is exchanged again at the rate of that day, that the amount can be higher or lower, and that the customer bears a loss on the rate if no bank made a mistake.

## The bank's own mistake

1. *What counts.* A mistake of MA or of a bank that it used for the payment (S250 Article 523), when it caused the return, or when it made the return late and the rate fell in that time. As in step 7 of **Booked but not credited** in [[Unfinished-Payments]], FR and the payee's bank count as banks that it used. What MA cannot show about its own part counts as its mistake, as in UNF-09.
2. *What the bank adds.* It credits the difference between the first debit and the result of the sale, and every charge of the return. If only a delay was its mistake, it adds the difference between the rate of the day on which the money should have been sold and the rate of the real sale, if that is lower.
3. *A gain stays with the customer.* If the sale brought more than the first debit, the bank adds nothing and takes nothing.
4. *When.* On the next business day after the decision, with the value date of the first sale. The bank does not wait for the bank that made the mistake. It claims from that bank under REC-07.
5. *Another loss*, such as a late fee, is decided with the complaint and not here.

## When nobody made a mistake

RTX-05 in the owner's words comes first. These steps say how the bank carries it out.

1. *After the cause.* The rule decides only once REVIEW has recorded that no mistake caused the loss. What MA cannot show about its own part counts as its mistake (RTX-02). If a mistake caused only a part of the loss, RTX-02 decides that part and RTX-05 the rest. If another bank has not yet told the cause when the five business days of REVIEW end, REVIEW decides on what it has, and an unknown cause at another bank counts as no proven mistake. A later answer opens the decision again. These sentences are proposals.
2. *The warning.* It is the text of step 7 under **The euros are sold and the customer gets the result**. It counts if the person who confirmed this order saw or heard it before. The bank keeps the text, its version and the time with the order. If it cannot show them, the order counts as given without a warning. On a joint account the warning to the person who gave the order is enough. The last three sentences are proposals.
3. *With a warning* the customer bears the loss on the rate. The bank adds nothing and debits nothing. It books no loss.
4. *Without a warning* the bank adds the euros that came back, times the fall of its own rate between the two exchanges, less what RTX-02 already adds for the rate. This also holds if the customer gave a wrong account number or asked for the money back. The credit follows on the next business day after the decision, with the value date of the sale. It stands as an exposure in dirhams until the last decision maker has decided that the bank bears it, and OWN-05 then books the loss.
5. *Charges.* A charge that another bank shows is no loss on the rate. The customer bears it in both cases. Missing euros without an explanation follow step 4 under **The euros are sold and the customer gets the result**.
6. *A late sale.* If papers were missing and the bank made no mistake, the rate of the real sale counts, also for the time after the third working day. The breach of the time for the sale (S066, Article 22) is recorded all the same.
7. *A gain* goes to the customer with or without a warning.
8. *Not covered.* A payment that the bank had already made good (RTX-03) and an order that the customer did not give (EXC-11). If the customer admits after a refund that the order was valid, the words do not reach the case either, because the bank had already paid. REVIEW then decides, and G004 stays open for it.

## The difference on the bank's own money

1. *The bank had paid.* This is a payment under UNF-09, or a refund for an order without consent under EXC-11. The returned euros are sold in the same way. The dirhams first clear the exposure, which stands in dirhams. If the customer admits after the refund that the order was valid, the refund falls away under **After the refund** in [[Payment-Exceptions]], and this part does not apply. RTX-05 does not cover it, and REVIEW decides who bears the rate.
2. *Less than the bank had paid.* The rest stays an exposure until the last decision maker, as **When the rules leave a doubt** in [[Account-Lifecycle]] names that person, has decided that the bank bears it. OWN-05 then books the loss in dirhams. No operator can decide it (CFG-05). The customer is not asked for it, because the customer never had this money twice.
3. *More than the bank had paid.* After UNF-09 the surplus goes to the customer, because the owner's words let the bank keep the money only up to the amount that it paid. After EXC-11 it goes to the customer too, so that the bank earns nothing from an order that nobody gave. No law and no choice of the owner says so. That part is a proposal, and **After the refund** in [[Payment-Exceptions]] names it.
4. *Never debited.* This is a hold that ended under UNF-03 or an order that was withdrawn under UNF-07 or UNF-10. The customer has the dirhams and never exchanged them. The euros clear the unresolved outflow in EUR, and no rate is used for the customer.
5. *The payment succeeds instead.* Then nothing comes back, and UNF-06 or step 8 of UNF-09 applies. In which currency MA may ask the payer after UNF-06 is question 9 in [[Owner-Choices]].

## Money that goes back abroad

1. *A ground first.* MAD-17, Article 14 of the exchange rules and UNF-05 say whether the euros may leave. An applied payment also needs the agreement of the payee. The rate gives no right to a debit.
2. *A price that the payee can see.* The bank shows the euros, the rate of the day and the dirhams, and how long that price holds. The payee agrees to this one debit or not. Silence means no.
3. *Never more euros than came in.* All returns for one payment together never exceed that amount.
4. *The rate has gone up.* The dirhams that the payee got no longer buy all the euros. The payee can agree to pay more, or to give back only the dirhams received. In the second case fewer euros go back, and the bank tells the sending bank why. MA adds nothing from its own money unless its own mistake is the reason.
5. *The rate has gone down.* The payee pays only what the euros cost. What is left stays with the payee, unless the payee agrees to something else. The bank tells the sending bank so. Whether the sender can claim it is a matter between the two.
6. *A wrong credit by MA itself* is a wrong posting under REC-07, on a restricted or closed account under ACC-28. The bank then bears the difference in the rate.
7. *Money that was never credited* stands in EUR and goes back in EUR. No rate is used.

## Books

Each sale books both currency pairs in one step, as FX-05 does, with its own ticket, rate and time. The position in dirhams and the one in euros change only by the amounts of that sale. A difference between two sales is never moved to a customer by a correcting entry.

## Drafts that name G004

Other drafts keep an item open “until G004 is decided”. For dirhams that were debited or credited once and whose euros move back, these rules replace that wait. That includes the differences that [[Moroccan-Exchange-Controls]] and [[Corridor-Cases]] stop under G004. Two things still wait there. The first is an exposure in euros for a payer who was never debited, which is question 9 in [[Owner-Choices]]. The second is a loss in euros on the books of MA, see [[Bank-Own-Accounts]].

## What stays open

- *G004, the core.* No law or ruling says who bears the MAD 10 if a customer paid MAD 1,080 and gets MAD 1,070 without anybody's mistake. RTX-05 gives the lab a result, and the question of law stays open. The words of the owner set no highest amount and no longest time for the return.
- *A refund that falls away.* The customer admits a valid order after the bank has paid. Nobody has decided who bears a changed rate then.
- *At which rate a payee owes money received by mistake.* Articles 75 and 76 of the code on obligations point to the dirhams that the payee got, if they reach money at all. A sender can say that euros are owed. The bank decides nothing about it and debits nobody.
- *A second payment with the same euros.* No text read allows it, and by the general rule of the exchange rules it probably needs a permission. The draft sells at once.
