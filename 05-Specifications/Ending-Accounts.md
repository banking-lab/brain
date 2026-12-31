# Ending accounts

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

ACC-31 and ACC-32 say what happens to open payments and to the balance when an account ends. This note says who may end it, for which reason, with how much notice and in which form. Sources and limits are in [[Ending-Account-Evidence]]. Public cases are in [[Ending-Account-Cases]].

**Which rule comes first.** The death, incapacity or insolvency of a holder follows [[Account-Holder-Events]] and [[Joint-Account-Events]]. A restriction and open payments follow [[Account-Lifecycle]], the money of an account without a sign of life [[Dormant-Accounts]], and a doubt about who the holder is OPN-11 in [[Account-Opening]]. If a private person wants an account in another country, [[Moving-Abroad]] adds a list, a day and a check of the new account to END-01.

**Words.** A *basic account* at BE is one opened as a basic banking service. At FR it is one opened because the Banque de France named the bank. MA has no such account, so the rules for other accounts apply there. The *body for complaints* is the one that S371 names for basic accounts. For this lab that is Ombudsfin. Months are counted as [[Dormant-Accounts]] says under **Counting**. Periods are counted as in [[Counting-Periods]] unless a rule here says otherwise. For a step that the bank at MA must take within a month, *Months at MA* there applies too.

| Rule | Condition | Decision |
|---|---|---|
| END-01 | A holder asks to end the account | The holder needs no reason and pays nothing. Follow **The holder ends the account**. |
| END-02 | The bank wants to end an account that is no basic account | It needs one of the reasons in **The bank ends another account** and gives notice under ACC-31. |
| END-03 | The bank wants to end a basic account at BE or FR | It needs one of the grounds in **The bank ends a basic account**. No contract can add one. |
| END-04 | The bank has decided to end an account | Send the letter in **What the letter says**. Without a valid letter the notice does not start. |
| END-05 | A complaint, a mediation or a decision of an outside body concerns an ending by the bank | Follow **If the ending is disputed**. |

## The holder ends the account

1. *Who.* A sole holder, or for a company whoever its recorded signing rule names. On a joint account every holder, also if each may order alone, unless the agreement lets one holder close it. An agent needs a recorded power in force that names the closing of the account. If only one holder of a joint account asks, the request already works as an objection under **Objection** in [[Joint-Account-Events]]. From its receipt nobody can order alone any more. At FR a holder who may still order alone after a death or a loss of capacity of another holder would lose that too. As a local choice this request alone is no objection there. The bank explains the effect and asks for a confirmation, and only the confirmed request counts as received. Until then the request has no effect. Without an answer within ten business days it lapses, and the bank says so. The ten days are a proposal. The bank tells the other holders on the same day. The account goes on until all have agreed. For MA see **Closing by one holder** there.
2. *How.* In writing with a signature, at a branch or by the login with strong authentication. Point 5 of **Who is at the counter** in [[Branch-Orders]] helps a person who cannot sign. The bank confirms the identity and sends a receipt at once. A copy goes by a safe way as [[Lost-Logins]] defines it and names the account that the money goes to, because a thief could ask for the closing. If the login was lost or misused, LGN-08 decides about the request. S442 asks for a signed request and the receipt at MA. At BE and FR both are local choices. The holder gives back cards and cheques if there are any, which the lab does not offer yet. The bank shows every unsent order first, as **Unsent when the holder closes** in [[Account-Lifecycle]] asks.
3. *When it ends.*

   | Bank | The law allows | The draft |
   |---|---|---|
   | BE | At once, unless a notice of at most one month was agreed (S371 VII.25) | The account ends on the day that the holder names, or on the day of the request if none is named. If an open item has no result then, it ends with that result, but at the latest one month after the request or on the named day if that is later |
   | FR | At any time, unless the agreement has a notice of at most 30 days (S335 L. 312‑1‑1 V) | The same with 30 days in place of one month |
   | MA | Without notice (S250 Art 503, S442 directive 2/W/2022 Art 8) | On the day that the holder names, or at once if none is named. Before it confirms, the bank says that unsent orders end with the account. The liquidation of ACC-32 follows. The bank says within one month what became of the request. It gives a certificate of the closing, or the reasons if it could not close (S442 directive 2/W/2022 Art 4) |

   The contract at BE and FR therefore names this notice. It only gives open payments time to finish. The bank never uses it to keep a customer whose account has no open item.
4. *Change of mind.* Until the account has ended the holder can take the request back in the same way. On a joint account the end of separate signing stays. It returns only under **End of an objection** in [[Joint-Account-Events]]. If the bank learns, even by an unverified report, that the holder has died or lost control, the request and any payout not yet sent stop. If the report proves false, they go on. A payout already sent follows ACC-29, and an account that closed before the bank knew stays closed. [[Account-Holder-Events]] or [[Joint-Account-Events]] says who controls the account, and only that person can ask for the closing again. If the power of an agent or a director who asked ends before the account has ended, the request and a payout not yet sent wait until the holder confirms them. For the payout this is an exception to CFG-06, because the money would leave with the end of the account. Both are local choices.
   A company that is dissolved is another case. A request to close that a director made and that is not completed, a payout to a director, a shareholder or a person close to them, and an unsent order for one of them wait for the liquidator. If there is none, point 3 or 6 of BUS-10 in [[Business-Account-Opening]] decides.
5. *Balance.* The request says where the money goes. The holder can name an own account or somebody else's. The payout is an order of the holder. It needs the same payee check, limits and, at MA, the same exchange rules as any other payment, and it goes out before the account ends or as a payment of what is owed after it. If the check shows no match, the bank asks and pays nothing before the holder has decided. Without a valid answer the money stays owed under ACC-26. OPN-12 comes first for an account at MA opened at a distance.

6. *Register.* Whoever ended the account, BE reports the end to its register by business day 5 and FR within one month, counted as **Reports to the registers** in [[Account-Mandates]] says. A late or failed report opens a case and does not delay the end.

## The bank ends another account

The law of the three countries asks for notice but does not list reasons for an ordinary account. A bank could therefore end one without a reason. The draft does not allow that. A customer without an account cannot receive a wage or pay the rent, and the reason lets a customer correct a mistake. The bank may end the account only for one of these reasons.

1. The law forbids the bank to continue. OPN-11 and compliance decide.
2. The holder used the account on purpose for something illegal, as far as recorded facts show.
3. The holder gave false information that mattered for the opening.
4. The holder threatened or insulted staff again after a written warning.
5. The holder rejected new terms, and the bank cannot keep the old ones. Silence counts only if a second message said that the account can end for this reason and the holder did not answer it within two months.
6. At MA only, no money has arrived for six months since the opening, and the bank refused no credit in that time, see **First state** in [[Account-Opening]].

**A joint account.** No holder can be taken off it, so an ending always reaches everybody. As a local choice the reasons work as follows.

- Reasons 1 and 5 are enough if they are met for one holder. So is reason 2, if this account was used. Reason 6 looks at the account as a whole.
- Reasons 3 and 4 must be met for every holder. What one of them said or did is not the fault of the others.
- A ground for a basic account below must be met for every holder, except illegal use of this account and, at FR, the duties against money laundering. One holder is enough for these two.
- Each holder gets a letter of their own. The notice of all runs from the last delivery, and an ending without notice takes effect with it. The letter to a holder who did nothing names the ground without a name or details. It may say that the ground concerns another holder only where that does not show who it is, so not on an account of two. **Reasons that must stay secret** comes first. For a basic account the law asks for the specific reasons, and whether such a letter is enough is open. So compliance approves the text of every such letter.
- The bank offers an account of their own to every holder for whom no reason exists, as OPN-11 does.

Otherwise an unused account ends only under [[Dormant-Accounts]]. A low balance, debts, a complaint, a mediation or a lost login is never a reason.

**Notice.** At least two months at BE and FR, at least 60 days at MA. BE also needs a contract that lets the bank end it. A shorter notice is possible only for reason 1, or at MA for a serious fault that S250 Article 525 describes. ACC-31 asks for the recorded decision.

**Orders during the notice.** The holder pays and receives as before until the last day, unless a block or a legal restriction says otherwise. A running notice does not make the check in **Before sending** of [[Ordinary-Transfers]] fail, see ACC-31.

**Something happens during the notice.** The holder can die, lose control or be frozen. These are local choices.

- *The bank learns it before the end.* A report that is not verified yet pauses the notice. If it proves false, the notice runs on. The bank writes the new last day to every holder. From the last delivery of this message at least the days that were left must remain, and the day is never earlier than the one in the first letter. If it is verified, the first letter no longer counts. The account follows [[Account-Holder-Events]] or [[Joint-Account-Events]].
- *A new letter.* The bank decides anew under ACC-31 and only if a reason still stands without the holder's own conduct. The letter goes to the verified representative, office holder or heirs and, on a joint account, to every other holder. The full notice runs from the last delivery. The new letter does not tell the heirs what the dead holder did.
- *The bank learns it after the end.* The ending stands, and ACC-29 and ACC-30 decide about the money that is owed. On a joint account ACC-33 applies as well.
- *A freeze or a check of a name.* The notice pauses while it blocks the account. If it ends as a mistake or the match is disproved, the bank writes the new last day to every holder, as after a false report. This does not apply if the check ends on the day on which it began. While a freeze lasts, also if nobody contests it, ACC-32 decides whether the account may end. If it is lifted for another reason than a mistake and the account has not ended, the first letter no longer counts and the bank decides anew, as *A new letter* says.
- *Exceptions.* Reason 1 goes on without a new period, because the law then forbids the bank to go on. A death that closes an account at MA needs no notice.

## The bank ends a basic account

| Ground | BE (S371 VII.59 §2) | FR (S335 L. 312‑1 IV) | Notice |
|---|---|---|---|
| Illegal use | The holder used the account on purpose for illegal ends | The holder used it on purpose for operations that the bank has reasons to suspect of illegal ends | None needed |
| Conviction | For fraud, breach of trust, fraudulent bankruptcy or forgery in the last five years. The bank does not use one that it knew at the opening, see [[Account-Opening]] | No ground | None. The ending takes effect at once at BE |
| Wrong information | Only if right information would have shown that there was no right to the account | Any inaccurate information. The draft uses it only if it mattered for the right, as at BE | None needed |
| No longer resident | The holder no longer meets the condition on residence in **Who has a right to an account** of [[Account-Opening]]. A move inside the European Union is not enough | The holder no longer meets the condition on domicile or residence there. A French national who moves abroad still does. DAT-05 in [[Customer-Data]] asks for an offer first at both banks | Two months |
| Another account | An account in Belgium with the same services, or one with an average yearly balance above the limit that the law adjusts each year. An account that the holder declares will be closed does not count | A second account opened later in France that gives the same basic services | Two months |
| Not used | No payment for more than 24 months in a row. The draft does not use this ground unless the owner chooses it in [[Dormant-Accounts]] | No ground | Two months |
| Abuse of staff | No ground | Repeated incivility toward staff | Two months |
| Duties against money laundering | Not in the list. See below | The bank is in a case of S335 L. 561‑8 | Two months, during which the bank carries out no operation that L. 561‑8 forbids |

1. *Facts first.* Two operators record the fact and its proof. Except for illegal use and where the text of SUS-09 applies, the bank asks the holder first and gives 10 business days to answer or to put things right. This step is a local choice.
2. *Never a ground.* At BE a debt settlement or a credit agreement (S371 VII.59 §3). At FR an entry in the payment incident files.
3. *BE and money laundering.* S520 orders the bank to end a relationship if it cannot do its checks, unless a rule of the supervisor allows other limits. The list for basic accounts does not name this case. The block of OPN-11 stays, and REVIEW decides which text prevails. The bank does not present it as one of the listed grounds.

## What the letter says

| Bank | Content and form |
|---|---|
| BE, basic account | In writing and free. The specific reason and its explanation, the routes to complain and appeal, and the name, address, telephone number and e-mail of the body for complaints and of the supervising ministry (S371 VII.59/1). The decision also goes to that body without delay, and to a debt mediator if there is one (VII.59/2) |
| FR, basic account | On paper and free. The reason, the bank's customer service and the mediator. The Banque de France gets the decision for information (S335 L. 312‑1 IV) |
| BE and FR, other accounts | On paper or in another form that lasts, as the law asks for the notice. The reason and where to complain are local choices |
| MA | By letter to the last known address. The reason and where to complain are local choices |

Every letter names the last day on which the account can be used. If a notice is needed, that day leaves enough time for the delivery, as a local choice 10 business days more than the notice needs. An ending without notice takes effect when the letter reaches the holder. The letter also says what happens to open payments and how to say where the money goes. At BE it adds that every bank, also this one, must offer a basic account to a person who has the right to it. At FR it adds that the Banque de France can name a bank.

**Reasons that must stay secret.** No letter says or hints that a suspicion was or may be reported. **Reasons that must stay secret** in [[Account-Opening]] says what the letter contains then. At FR the law lets a letter leave out the reason only for national security or public order. Compliance therefore approves a true but general text.

**Delivery.** The notice runs from the day after the letter reaches the holder. If less than the full notice is left then, the bank sends a new letter with a later day. If a letter comes back, the bank uses another channel under INF-09 on the next business day, and the notice runs from that delivery. If that fails too, REVIEW decides by the end of the fifth business day after the last failure. It can order one more search for an address, or drop the ending. The account stays open meanwhile. If the law forbids the bank to continue, the block of OPN-11 holds in that time. If recorded facts show illegal use, two operators can put a bank's own debit block under ACC-08 on the account until REVIEW has decided. For wrong information or a conviction the account works as before until then.

## If the ending is disputed

1. A complaint is answered under [[Customer-Complaints]]. It does not stop the ending, as that note says. If the bank sees before the end that its ground was wrong, it withdraws the letter on the same day and the account goes on.
2. At BE the body for complaints can cancel the ending of a basic account or name another bank, and its decision binds the bank. If the decision comes before the end, the account goes on. If it comes later, OPN-07 and OPN-08 apply. The bank asks for nothing that it already has. If no point of **When another body names the bank** stands against it, the bank offers the agreement by the end of the next business day. The account opens as soon as the holder accepts. With the offer the bank asks whether the balance that it still owes should go there, and pays it under ACC-26.
3. If the bank finds after the end that its ground was wrong, it offers the holder an account of the same kind. If the holder accepts, OPN-08 applies in the same way. *Compensation* in [[Customer-Information]] covers proven harm.
4. If the bank finds after the end that the notice had not run, for example because only a thief could read the letter, the account stays closed. The bank offers an account of the same kind by the end of the next business day, and OPN-08 applies as in point 3. If the ground still stands, a new letter with the full notice can end that account. Point 6 does not forbid it, because the first ending never took effect in the right way. Compensation is as in point 3.
5. If another outside body decides in a way that binds the bank, or the bank accepts its proposal, that the ending was wrong, the account goes on if it has not ended. If it has, the bank makes the offer of point 3 by the end of the next business day. Points 3 to 5 lead to no offer while reason 1 stands or OPN-04 would refuse the account. The bank then says so, as far as secrecy allows.
6. A second ending for the same facts is not allowed.

## Choices for the owner

| Choice | Suggestion | Alternative |
|---|---|---|
| Notice of the holder at BE and FR | At most one month and 30 days, shorter if nothing is open | None, which leaves open payments as items owed after the end |
| Reasons for an ordinary account | Only the six above | Any reason with notice, as the law allows |
| Time to answer before a decision | 10 business days | None, or another time |
| Ending while a complaint is open | End on the day in the letter | Wait for the first answer. A holder then keeps the account longer, and so does one who misuses it |
