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
| MOV-03 | The person wants the balance sent or the account ended with help | Follow **The day**. |
| MOV-04 | The balance is to go to the new account | Follow **The balance**. |
| MOV-05 | Something stands against the closing on the day | Follow **What can stand in the way**. Tell the person without delay. |
| MOV-06 | A person moves to or from Morocco | Follow **To and from Morocco**. |
| MOV-07 | The old bank did not do in time what this note asks | Follow **If the bank fails**. |

## Three separate wishes

1. The bank asks which of these the person wants, together or alone, and records each answer with its day: the list, the transfer of the balance, the end of the account.
2. It explains the days below. It also says that a payer who still uses the old number after the end gets the money back, so employers and others must know the new number first. It suggests ending the account only when the first wage has arrived on the new one.
3. A question about an account abroad, a new address abroad or a login from abroad starts nothing of this. The bank may point to the help. A wish to open an account abroad alone does not make the tax residence doubtful either.
4. All three parts are free (S701, S702 and S335 L. 312‑1‑7 I and V). The payout itself has no price, because the lab has no fees.
5. The person can keep both accounts. Neither bank asks for the end of the other account.

## The list

1. *What it holds.* Every payer who sent money to the account at least twice in the 13 months before the request, with the name, the reference, the dates and the amounts. A payment that the bank has returned is left out. “At least twice” is the French definition for a move inside France (S335 R. 312‑4‑4 I). Its use here is a reading, and at BE and MA a local choice.
2. *What the lab does not have.* Standing orders, dated orders and direct debits are not in the lab. The list says so in one line for each. If nothing is left, the person still gets a list that says so.
3. *What stays out.* Whatever the person cannot see under [[Account-View]], for example money that is held for a reason that must stay secret. The bank does not say that something was left out if that would reveal the reason. Compliance then approves the text. The list names no account number of a payer.
4. *By when.* At the latest at the end of business day 6 after the request, and in any case before the account ends. French law gives six business days after the request to close (S335 L. 312‑1‑7 V). Belgian law ties the list to the day that the person names (S701 §2). One earlier limit for all is a local choice. It holds also if the person did not ask to end the account.
5. *How.* By a safe way under INF-09, on paper if the person wants it. The bank sends it to the person and never to the new bank.
6. *A joint account.* Each holder who may see the account can ask for the list alone. The bank tells the other holders nothing about it. This request is no objection under [[Joint-Account-Events]] and changes nothing for signing. At BE and FR the texts speak only of “the consumer”, so this is a reading.
7. *An agent.* Only if the recorded power covers seeing the account for that time.

## The day

1. *With help.* The person names a day for the transfer and for the end. It is business day 6 after the request or later (S701 §2, S335 L. 312‑1‑7 V). If none is named, the bank asks. Until there is an answer, it only gives the list.
2. *Sooner.* The person can still use END-01 alone and end the account earlier, because the laws let a holder leave at once or with the short notice there. The bank says what is lost, which is only the time to prepare. It gives the list all the same, before the account ends. This is a reading. The directive lets both sides agree on an earlier day, and the two national texts do not mention it.
3. *Two different days.* The balance can go before the end. Money that arrives later then goes with a last payout on the day of the end.
4. *Change of mind.* Point 4 of **The holder ends the account** in [[Ending-Accounts]] applies, also to the transfer as long as it is not sent. The person can move the day. A new day needs no new six days if it is later than the old one.
5. *A joint account.* The transfer and the end need every holder, as END-01 says for the end. Before a single request to end it counts, the bank explains that nobody can sign alone any more once it has effect. A transfer of the whole balance without the end is an ordinary order, and the signing rule of the account decides.

## The balance

1. *What the person gives.* The name of the new bank and the number of the new account. Without both, the laws ask for no transfer. The account can belong to the person alone or with others. If it belongs only to somebody else, it is no move but an ordinary payout under END-01.
2. *An early check.* On the day on which it gets these data the bank checks the name with the number, if the new bank takes part in that check. It looks at the limits of the account too. If the name does not fit or a limit is too low, it says so on the same day, so that the person can correct it before the day. The check before the payout is made again.
3. *On the day.* The bank pays out the balance as an order of the person, as point 5 of **The holder ends the account** in [[Ending-Accounts]] says. If the day has come and the name still does not fit, the person decides. The bank neither guesses nor splits the amount.
4. *No data yet, or a wrong number.* If the person asked to end the account and the data are missing, the bank asks before the day whether the account shall end anyway. Without an answer it stays open and works, and the request to end it lapses ten business days after the day. That is a local choice, because a person without any account would be worse off. If the person wants the end anyway, the money stays owed under ACC-26.
5. *The payout comes back.* If the account is still open, the money is credited again. If it has ended, the bank owes it under ACC-26 and asks for another account by the end of the next business day. The old account is not opened again.
6. *Order.* The account ends only after the payout has been sent. A payout that is sent and has no result on the day does not keep the account open longer than END-01 allows.

## What can stand in the way

| On the named day | What happens |
|---|---|
| An unsent order of the person | The bank showed it at the request. It is sent before the end or ends with the account, as the person chose |
| A sent payment without a result | The bank says that this keeps the account open. What is free goes to the new account on the day if the person wants it. The account ends with the result, but at the latest when END-01 says |
| Money that the person owes the bank on this account | The same. The bank names the amount. It takes nothing from another account |
| An attachment, a freeze or another legal restriction | What it covers stays. What is free can go. **Closed under a restriction** in [[Account-Change-Basics]] and ACC-13 say whether the account can end |
| A stop whose reason is secret | A true but general text that compliance approved. No word about the stop |
| Death or loss of control, also as an unverified report | The request and a payout that is not sent stop, as END-01 says |

1. *When the bank says it.* At once if the obstacle exists at the request, and otherwise by the end of the business day on which it learns of it. The Belgian law says “without delay” (S701 §2). For FR the cross-border text is silent, and the bank does the same as a local choice. So does MA.
2. *What it says.* What stands in the way, what the person can do, and what happens to the money that is free.
3. *No excuse.* A complaint, a low balance, an open question about data or the wish to keep a customer never stands in the way.

## To and from Morocco

1. *From BE to MA.* The Belgian text speaks of a bank “in another country” and not of another member state (S701 §1). By its words BE owes the full help here too. The balance goes as an international payment, and the bank says before the day what the route costs in time and that Morocco decides under its own rules how the money can be used.
2. *From FR to MA.* The French text names only another member state. The suggestion is the same help as at BE. Question 102 in [[Owner-Choices]] asks.
3. *From MA.* No Moroccan text asks for help with a move abroad. The directive on moving accounts begins with a request at the new bank and is about banks under Moroccan supervision (S442 directive 5/W/2019). The suggestion is that MA also gives the list for 13 months within six business days. The six months and 30 business days of the directive are not used, because they are made for two Moroccan banks. The request to end the account follows END-01 with its times for MA.
4. *Money from MA.* The move usually changes the status for exchange control, and **When a holder leaves Morocco** in [[Customer-Data]] applies from the moment at which the bank knows of it. Before the bank confirms an end, it says that the balance can go abroad only with a basis under MAD-11, and that without one it stays owed after the end. It suggests ending the account only after REVIEW has named the basis or found none. The person can still end it at once. An account that was opened at a distance also needs OPN-12 first.
5. *To MA as the new bank.* It opens the account under [[Account-Opening]]. Opened at a distance, it takes only credits until the visit. The bank tells the person this before the old account ends, if it knows of the move.

## The new bank

BE or FR as the new bank gives the person the number and the exact name of the account as soon as it is open, so that the old bank can check them. It uses the list only if the person hands it over. It need not offer a service that it does not have (S701 §1, S521 Art 11). It asks the old bank for nothing, because the service in which two banks work together exists only inside one country.

## If the bank fails

1. If the list or the transfer is late or wrong because of the bank, it corrects this on the day on which it learns of it. No price or interest that follows from the mistake falls on the person.
2. *Compensation* in [[Customer-Information]] covers proven harm. At FR the law on moving an account orders this without delay, unless something abnormal and unforeseeable happened or another legal duty bound the bank (S335 L. 312‑1‑7 VI). That it covers a move abroad is a reading, because it speaks of the whole article. The Belgian article on this names only the service inside the country (S702). There REVIEW decides under the general rules.
3. After the end French law asks an old bank for 13 months to tell the person of payments that came to the closed account. This is only for a person who used the service inside France (S335 L. 312‑1‑7 IV). The lab does not copy it.

## Choices for the owner

[[Owner-Choices]] holds question 102 with a suggestion. It asks whether FR and MA give the same help where no law asks for it.

## When to look again

Look again when a second bank joins the lab in one of the countries, when standing orders or direct debits come in, and when the lab gets fees.
