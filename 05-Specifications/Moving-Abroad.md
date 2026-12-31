# Moving an account abroad

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

A person may want an account in another country, because of a move, a job or a partner. The laws of Belgium and France then ask the old bank to help. This note says what BE, FR and MA give, by when, how the balance follows and how the old account ends. Nothing here is approved. Sources and limits are in [[Moving-Evidence]]. Public cases are in [[Moving-Cases]].

**Who.** A private person with a payment account that is not a business account. A company, an association and the business account of a trader use END-01 in [[Ending-Accounts]] alone. A person who wants another bank in the same country is outside the simulation, because the lab has one bank in each country.

**Which rule comes first.** END-01 says who can end an account, how the bank makes sure who asks and how open payments end. This note adds the list, the day and what the bank explains. A payout from MA always needs [[Moroccan-Exchange-Controls]]. What a move means for the address, for exchange control and for the tax residence stays in [[Customer-Data]]. The new bank opens its account only under [[Account-Opening]].

**Words.** The *old bank* holds the account that the person has now. The *new bank* is the one abroad. *Help* means the three parts of **Three separate wishes**. Business days are those of the old bank and are counted as in [[Counting-Periods]], so the day of the request is not counted.

| Rule | Condition | Proposed decision |
|---|---|---|
| MOV-01 | A private person tells the bank that they want an account in another country | Follow **Three separate wishes**. A wish to open an account abroad is no request to end the old one. |
| MOV-02 | The person wants the list | Give it free of charge under **The list**. |
| MOV-03 | The person wants the balance sent on a named day, the account ended with help, or both | Follow **The day**. |
| MOV-04 | The balance is to go to the new account | Follow **The balance**. |
| MOV-05 | Something stands against the closing on the day | Follow **What can stand in the way**. Tell the person without delay. |
| MOV-06 | A person moves to or from Morocco | Follow **To and from Morocco**. |
| MOV-07 | The old bank did not do in time what this note asks | Follow **If the bank fails**. |

## Three separate wishes

1. The bank asks which of these the person wants, together or alone, and records each answer with its day: the list, the transfer of the balance, the end of the account.
2. It explains the days below. It also says that a payer who still uses the old number after the end gets the money back, so employers and others must know the new number first. It suggests ending the account only when the first wage has arrived on the new one.
3. A question about an account abroad, a new address abroad or a login from abroad starts nothing of this. The bank may point to the help. A wish to open an account abroad alone does not make the tax residence doubtful either.
4. All three parts are free. For the list the law says so (S701 §1, S335 L. 312‑1‑7 V, S521 Art 11). For the end it does too (S371 VII.25, S335 L. 312‑1‑7 I). A free payout is a local choice, because the lab has no fees.
5. The Belgian law also names the end of cards and other means of payment (S701 §1). The lab has none. The login loses its view with the end of the account.
6. The person can keep both accounts. Neither bank asks for the end of the other account.

## The list

1. *What it holds.* Every payer who sent money to the account at least twice in the 13 months before the request, with the name, the reference, the dates and the amounts. A payment that the bank has returned is left out. “At least twice” is the French definition for a move inside France (S335 R. 312‑4‑4 I). Its use here is a reading, and at BE and MA a local choice.
2. *What the lab does not have.* Standing orders, dated orders and direct debits are not in the lab. The list says so in one line for each. If nothing is left, the person still gets a list that says so.
3. *Where it comes from.* The list is made from the booked entries that the view or a statement of the account shows, whether or not the money can be used. So nobody can find a secret hold by comparing them. Money that neither shows, such as money in suspense, is not on the list, and the bank makes no remark about it. The list names no account number of a payer.
4. *By when.* At the latest at the end of business day 6 after the request, and in any case before the account ends. French law gives six business days after the request to close (S335 L. 312‑1‑7 V). Belgian law ties the list to the day that the person names (S701 §2). One earlier limit for all is a local choice. It holds also if the person did not ask to end the account.
5. *How.* By a safe way under INF-09, on paper if the person wants it. The bank sends it to the person and never to the new bank.
6. *A joint account.* Each holder who may see the account can ask for the list alone. The bank tells the other holders nothing about it. This request is no objection under [[Joint-Account-Events]] and changes nothing for signing. At BE and FR the texts speak only of “the consumer”, so this is a reading.
7. *An agent.* Only if the recorded power covers seeing the entries of the account for that time. The list is a service of the account and shows no more than those entries. A power that names personal data is not needed for it.
8. *Its place beside personal data.* A request for the list alone is no request under [[Personal-Data]]. If the person wants more than the list, for example everything that the bank holds, that note applies too, with its own times. Neither answer waits for the other.
9. *Danger.* The list tells a thief who pays the person. Point 5 of **A request arrives** in [[Personal-Data]] therefore applies to it: a notice to a known contact, and a confirmation first after a new login, device, address or number. Until then the list waits, also beyond business day 6 or the end of the account, and the notice says why. The bank asks for the confirmation on the day of the request, so that the wait stays short. This is a local choice with a legal risk at BE and FR, because their texts name a last day and no such exception (S701 §2, S335 L. 312‑1‑7 V).

## The day

1. *With help.* The person names the day for the transfer, for the end or for both. If both are wanted, it is one day. It is business day 6 after the request or later (S701 §2, S335 L. 312‑1‑7 V). If none is named, the bank asks. Until there is an answer, it only gives the list.
2. *Sooner.* The person can still use END-01 alone and end the account earlier, because the laws let a holder leave at once or with the short notice there. The bank says what is lost, which is only the time to prepare. It gives the list all the same, before the account ends. This is a reading. The directive lets both sides agree on an earlier day, and the two national texts do not mention it.
3. *A transfer without the end.* The Belgian text lists the transfer and the end as separate steps on the named day (S701 §1 and §2). So a person can name a day for the transfer alone, and the account stays open. What is free when the bank carries it out on that day goes to the new account under the conditions of point 3 of **The balance**. This is the one exception to the rule that the lab has no dated orders. It is good for one transfer of the whole free balance to an account abroad in the name of the person. The French text starts from a request to close (S335 L. 312‑1‑7 V), so at FR and MA this is a local choice.
4. *Money before the named day.* A person who wants to send something earlier gives an ordinary order on the day on which it shall go. What is left then goes on the named day.
5. *Change of mind.* Point 4 of **The holder ends the account** in [[Ending-Accounts]] applies, also to a transfer with or without the end as long as it is not sent. At BE and FR this is more than **Withdrawal before sending** in [[Unfinished-Payments]] gives for an ordinary order, and a local choice. From MA the person can also take back a transfer that was sent, as long as UNF-07 there still allows it. The person can move the day. A new day needs no new six days if it is later than the old one.
6. *A joint account.* The end, and the transfer that goes with it, need every holder as END-01 says. When the bank asks one holder which parts they want, it explains that a request to end the account by one holder stops separate signing from its receipt. The exception at FR after a death or a loss of capacity is in END-01. A transfer without the end follows the signing rule of the account at the request and again on the day.

## The balance

1. *What the person gives.* The name of the new bank and the number of the new account. Without both, the laws ask for no transfer. The account can belong to the person alone or with others. If it belongs only to somebody else, it is no move but an ordinary payout under END-01.
2. *An early check.* On the day on which it gets these data the bank checks the name with the number, if the new bank takes part in that check. It looks at the limits of the account too. If the name does not fit or a limit is too low, it says so on the same day, so that the person can correct it before the day. The check before the payout is made again.
3. *On the day.* The bank pays out the balance as an order of the person, as point 5 of **The holder ends the account** in [[Ending-Accounts]] says. The bank neither guesses the account nor splits the amount. Between BE and FR the person need not come back on the day, because the laws ask the bank to act on it (S701 §2). To and from Morocco the next point *Exchange rate* applies. An order in [[Payment-Entry]] works differently. There the payer sees the amount and the result of the check before they authorise. This payout and a transfer without the end are therefore no orders under that note, which leaves scheduled orders out. The draft proposes these conditions in place of its gates for the amount, the check and the authorisation:
   - *Authorisation.* The person authorises on the request, with strong authentication or a signature, the whole free balance, the day, the name, the number and the service. Without a choice the service is the ordinary one. A change of one of these needs a new authorisation.
   - *Check.* The result of the early check was shown, and the person chose to continue. The bank asks again on the day. It pays only if the result is the same as the one that the person accepted, also if that was “not verified”. For any other result it follows point 4. No such check exists for a payment to or from Morocco. The bank says so before the authorisation, and that it does not compare the name with the number. It then pays without this condition.
   - *Amount.* It is the free balance at the moment of the payout. It must be above zero and within the range of the service. The bank tells the person the amount on the same day.
   - *Exchange rate.* A payout to or from Morocco needs a rate, and FX-03 and FX-04 in [[Foreign-Exchange]] let a quote live for one minute only. The bank records the purpose on the request. On the day it asks the person to come to the login or a branch, shows the quote, and the person confirms it. That confirmation authorises both amounts. Without it by the end of the day the bank follows point 4. The bank says all this on the request and reminds the person one business day before. From MA the order is for the largest amount in EUR whose value in MAD is not above the free balance. The few centimes that are left stay on the account, or are owed under ACC-26 if it ends. All this is a local choice. For a payout from BE it has a legal risk, because S701 asks for no second step.
   - *One payout.* The request gets one key, and the payout uses it. After a crash or a missing answer MSG-02 decides about every retry, so the money goes once. An instant payout without a result is not sent again on that day. [[Instant-Result-Basics]] and [[Open-Payment-Limit]] say what then happens to the money, and END-01 says when the account ends.
   - *The rest.* The right to the account, the state of the account, the route, the limits, the test of the funds and the check for listed names apply as for any other payment.
4. *No data, a name that does not fit, a limit that is too low or no confirmed rate.* The bank asks at the latest two business days before the day, a proposed value. If it learns of the point only on the day, it asks at once. It says that the account ends on the day also if this stays open, unless something in **What can stand in the way** keeps it open. It also says that the money then stays owed under ACC-26 until the person has settled the point, and that the person can move the day or take the request back. Without an answer it does just that. The laws tie the transfer to these data and not the end (S701 §1 and §2), and END-01 and FHM-01 say the same. If only the transfer was asked for, it lapses at the end of the day, the money stays on the account, and the bank says so.
5. *The payout comes back.* If the account is still open, the money is credited again. If it has ended, the bank owes it under ACC-26 and asks for another account by the end of the next business day. The old account is not opened again.
6. *Order.* The account ends only after the payout has been sent, except under points 4 and 7. A payout that is sent and has no result on the day does not keep the account open longer than END-01 allows.
7. *The route is closed on the day.* The old or the new bank is stopped as [[Stopped-For-A-Time]] says, or the new one is silent or has failed as [[Failed-Banks]] says. Between BE and MA the same holds if FR, the bank between, is stopped, is silent or has failed. It also holds once the last day for orders of an account at FR that the way needs has passed ([[Account-At-FR-Ends]]). That is the account of MA for every move to or from Morocco, and the account of BE too for a move between BE and MA. A link or a product that does not work on the day counts too. The bank tells the person as soon as it knows, also before the day, and says that the day can still be moved or the request taken back.
   - *Only the transfer was asked for.* It lapses at the end of the day, and the money stays on the account. It does not leave later by itself, because the authorisation was for this day.
   - *The end was asked for too.* The account ends on the day, unless something in **What can stand in the way** keeps it open, and the bank owes the money under ACC-26. If the account stays open for such a reason, the money stays on it, and what is free is paid on the day on which the account ends. After a stop or a silence the owed money goes to the named account at the next possible time, as **Starting again** in [[Stopped-For-A-Time]] and **If the bank comes back** in [[Failed-Banks]] allow. The authorisation given with the end covers this one payment of what is owed. The bank checks the name again first where such a check exists, and a payout to or from Morocco needs a new quote and its confirmation. Until it has left, the person can name another account, on a joint account all holders together. If the new bank has failed, the bank asks for another account at once. If FR has failed as the bank between, or the last day for orders of the account there has passed, another account in the same country does not help. The bank says so, and the money stays owed until a route exists or the person names an account that can be reached.

## What can stand in the way

| On the named day | What happens |
|---|---|
| An unsent order of the person | The bank showed it at the request. It is sent before the end or ends with the account, as the person chose |
| A sent payment without a result, BE and FR | The bank says that this keeps the account open. What is free goes to the new account on the day if the person wants it. The account ends with the result, but at the latest when END-01 says |
| A sent payment without a result, MA | The account ends on the day. The payment is then an open item of the liquidation, as ACC-32 says. The bank tells the person and pays what is free as far as **To and from Morocco** allows |
| Money that the person owes the bank on this account | The same as for such a payment at this bank. The bank names the amount. It takes nothing from another account |
| An attachment, a freeze or another legal restriction | What it covers stays. What is free can go. **Closed under a restriction** in [[Account-Lifecycle]] and ACC-32 say whether the account can end |
| A stop whose reason is secret | A true but general text that compliance approved. No word about the stop. What is free can go. The account ends or stays as **Unsent when the holder closes** in [[Account-Lifecycle]] says, and the money that is stopped stays held also after the end |
| Death or loss of control, also as an unverified report | The request and a payout that is not sent stop, as END-01 says |

1. *When the bank says it.* At once if the obstacle exists at the request, and otherwise by the end of the business day on which it learns of it. The Belgian law says “without delay” (S701 §2). For FR the cross-border text is silent, and the bank does the same as a local choice. So does MA.
2. *What it says.* What stands in the way, what the person can do, and what happens to the money that is free.
3. *No excuse.* A complaint, a low balance, an open question about data or the wish to keep a customer never stands in the way.

## To and from Morocco

1. *From BE to MA.* The Belgian text speaks of a bank “in another country” and not of another member state (S701 §1). By its words BE owes the full help here too. The balance goes as an international payment, and the bank says before the day what the route costs in time and that Morocco decides under its own rules how the money can be used.
2. *From FR to MA.* The French text names only another member state. The suggestion is the same help as at BE. Question 108 in [[Owner-Choices]] asks.
3. *From MA.* No Moroccan text asks for help with a move abroad. The directive on moving accounts begins with a request at the new bank and names no bank abroad. That it covers only banks under Moroccan supervision is a reading (S442 directive 5/W/2019). The suggestion is that MA also gives the list for 13 months within six business days. The six months and 30 business days of the directive are not used, because they are made for two Moroccan banks. The request to end the account follows END-01 with its times for MA.
4. *Money from MA.* The move usually changes the status for exchange control, and **When a holder leaves Morocco** in [[Customer-Data]] applies from the moment at which the bank knows of it. Before the bank confirms an end, it says that the balance can go abroad only with a basis under MAD-11, and that without one it stays owed after the end. It suggests ending the account only after REVIEW has named the basis or found none. The person can still end it at once. An account that was opened at a distance also needs OPN-12 first.
5. *To MA as the new bank.* It opens the account under [[Account-Opening]]. Opened at a distance, it takes only credits until the visit. The bank tells the person this before the old account ends, if it knows of the move.

## The new bank

BE or FR as the new bank gives the person the number and the exact name of the account as soon as it is open, so that the old bank can check them. It uses the list only if the person hands it over. It need not offer a service that it does not have (S701 §1, S521 Art 11). It asks the old bank for nothing, because the service in which two banks work together exists only inside one country.

## If the bank fails

1. If the list or the transfer is late or wrong because of the bank, it corrects this on the day on which it learns of it. If the bank cannot work on the named day, for example after the loss of its site, it does so on the first day on which it works again. The account then ends after the payout and not before. A stopped bank is not closed, so point 7 of **The balance** applies to it and not this point. No price or interest that follows from the mistake falls on the person.
2. *Compensation* in [[Customer-Information]] covers proven harm. At FR the law on moving an account orders this without delay, unless something abnormal and unforeseeable happened or another legal duty bound the bank (S335 L. 312‑1‑7 VI). That it covers a move abroad is a reading, because it speaks of the whole article. The Belgian article on this names only the service inside the country (S702). There REVIEW decides under the general rules.
3. After the end French law asks an old bank for 13 months to tell the person of payments that came to the closed account. This is only for a person who used the service inside France (S335 L. 312‑1‑7 IV). The lab does not copy it.

## Choices for the owner

[[Owner-Choices]] holds two questions with a suggestion each. Question 108 asks whether FR and MA give the same help where no law asks for it. That includes a transfer on a named day without the end of the account, which goes beyond the French text also for a move from FR to BE. Question 109 asks whether the bank may pay on the day without a new confirmation of the amount between BE and FR.

## When to look again

Look again when a second bank joins the lab in one of the countries, when standing orders or direct debits come in, and when the lab gets fees.
