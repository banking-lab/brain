# When a payment comes back at another exchange rate

Draft for owner review · 2026-12-31 · These four rules say what the bank at MA does when money that it exchanged comes back or goes back and the rate has changed. They hold whatever the answer to the open question of G004 is. That question is whether a customer who gets less, without anybody's mistake, can ask the bank for the rest. The law and the practice are in [[Returned-Exchange-Law]]. The shared evidence and failure rules are in [[Business-Specifications]], the public examples in [[Returned-Exchange-Cases]]. Everything here is a local proposal for the fictional banks.

**What they rest on.** These rules set amounts. Two drafts beside them rest on careful results that are not legally confirmed, and these rules do not make them any surer. UNF-10 sets the day of a credit at MA. UNF-09 decides when MA pays from its own money. A bank without UNF-09 never meets the first case of RTX-03, so the matrix names no link.

**Where they apply.** Only MA exchanges money. BE and FR keep euro accounts, so a return brings them euros and no rate. A hold that is released brings no difference either, because nothing was exchanged. Until a bank uses the full rules, **Open part** in [[Corridor-Basics]] sends the open question to REVIEW. These rules leave nothing else open there.

**What comes first.** A freeze, another restriction, a suspicion and the rules on a closed account, a death or an insolvency decide who may use the money. The rules here only say how much it is.

| Rule | Condition | Result |
|---|---|---|
| RTX-01 | A payment out of MA was debited in dirhams, and its euros come back | Follow **The euros are sold and the customer gets the result**. |
| RTX-02 | The same, and a mistake of MA or of a bank that it used caused the return, a delay or a loss | Follow **The bank's own mistake**. |
| RTX-03 | Euros come back for a payment that MA had already made good to its customer, or never debited | Follow **The difference on the bank's own money**. |
| RTX-04 | A payee at MA was credited in dirhams, and the euros are to go back to BE or FR | Follow **Money that goes back abroad**. |

## The euros are sold and the customer gets the result

1. *Book.* MAD-17 books the euros once. If the customer was debited and no exposure stands for the payment, they stand in suspense for this customer.
2. *Sell.* When MAD-16 allows the credit, the bank sells them on the same day at its rate of that day. The sale must not be later than the third working day after the arrival (S066, Articles 13 and 22). While papers are missing, MAD-16 allows no exchange, so the sale can come too late. **Too late** under **Dirhams on the day of the sale** in [[Morocco-Lab-Choices]] then applies. If the rate fell after the third day through a mistake of the bank, RTX-02 applies. Otherwise that part is open like the rest. The first exchange stays in the books as it was. Nobody undoes it at its old rate.
3. *Credit.* The customer gets the whole result of the sale, also if it is more than the first debit. For this **Returned payments** in [[Account-Lifecycle]] gives way, because it stops at the amount of the debit. The credit follows on the day that UNF-10 sets, or without UNF-10 at the latest when the sale is settled. MA takes no fee for the return.
4. *Missing euros.* If fewer euros come back than went out, MA credits what the sale brings. It names each charge that another bank shows. For a gap that nobody has shown it asks the bank that sent the money, on the same day. After 15 business days without an explanation the gap counts as a mistake of a bank that MA used. MA then adds what the missing euros had cost at the first rate, and nothing for the euros that came back. The 15 days are a proposal.
5. *Tell.* The notice of the same day names both payments, the euros, both rates, both amounts in dirhams, each charge and the reason for the return. If the customer gets less, it names the difference and says that whether the bank must bear it is open and that the customer can complain.
6. *Keep the difference visible.* The bank records it with its cause and an owner. It does not book it as income, as a loss or as a debt of the customer. REVIEW decides on the cause within five business days, and the customer learns the result.
7. *Before the order.* The bank says on the page where the customer confirms the order, or at the counter before the signature, that a payment that comes back is exchanged again at the rate of that day, and that the amount can be higher or lower.

## The bank's own mistake

1. *What counts.* A mistake of MA or of a bank that it used for the payment (S250 Article 523), when it caused the return, or when it made the return late and the rate fell in that time. As in step 7 of **Booked but not credited** in [[Unfinished-Payments]], FR and the payee's bank count as banks that it used. What MA cannot show about its own part counts as its mistake, as in UNF-09.
2. *What the bank adds.* It credits the difference between the first debit and the result of the sale, and every charge of the return. If only a delay was its mistake, it adds the difference between the rate of the day on which the money should have been sold and the rate of the real sale, if that is lower.
3. *A gain stays with the customer.* If the sale brought more than the first debit, the bank adds nothing and takes nothing.
4. *When.* On the next business day after the decision, with the value date of the first sale. The bank does not wait for the bank that made the mistake. It claims from that bank under REC-07.
5. *Another loss*, such as a late fee, is decided with the complaint and not here.

## The difference on the bank's own money

1. *The bank had paid.* This is a payment under UNF-09, or a refund for an order without consent under EXC-11. The returned euros are sold in the same way. The dirhams first clear the exposure, which stands in dirhams. If the customer admits after the refund that the order was valid, the refund falls away under **After the refund** in [[Payment-Exceptions]], and this part does not apply. The case is then the open one of G004.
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

Other drafts keep an item open “until G004 is decided”. For dirhams that were debited or credited once and whose euros move back, these four rules replace that wait. That includes the differences that [[Moroccan-Exchange-Controls]] and [[Corridor-Cases]] stop under G004. Two things still wait there. The first is an exposure in euros for a payer who was never debited, which is question 9 in [[Owner-Choices]]. The second is a loss in euros on the books of MA, see [[Bank-Own-Accounts]].

## What stays open

- *G004, the core.* A customer paid MAD 1,080 and gets MAD 1,070, and nobody made a mistake. The bank pays the MAD 1,070 and says that the rest is open. Number 159 in [[Owner-Choices]] offers a careful result.
- *At which rate a payee owes money received by mistake.* Articles 75 and 76 of the code on obligations point to the dirhams that the payee got, if they reach money at all. A sender can say that euros are owed. The bank decides nothing about it and debits nobody.
- *A second payment with the same euros.* No text read allows it, and by the general rule of the exchange rules it probably needs a permission. The draft sells at once.
