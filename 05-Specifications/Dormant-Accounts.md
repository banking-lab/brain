# Dormant accounts

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note covers a private person's payment account that nobody uses, from the last sign of its holder until the money belongs to the state. In each country the bank first hands the money to a public fund. That fund is the Caisse des Dépôts et Consignations at BE, the Caisse des dépôts et consignations at FR and the Caisse de Dépôt et de Gestion at MA. All three are simulated. Sources and limits are in [[Dormant-Account-Evidence]]. Public cases are in [[Dormant-Account-Cases]]. Savings, securities and safes are not covered. For the account of a company BUS-12 in [[Business-Account-Opening]] says which parts of this note apply.

**Which rule comes first.** A dormant account is still an ordinary account. Money can come in and the holder can use it at any time until step 1 under **Handing over the money**. Until then [[Account-Lifecycle]], [[Account-Holder-Events]] and [[Joint-Account-Events]] apply unchanged. After it this note is an exception to ACC-30 to ACC-33 and to the full drafts behind them. The fund does not receive the money for itself. It keeps it for the holder or the heirs, so their agreement is not needed. If this note and another rule still give two results, **When the rules leave a doubt** in [[Account-Lifecycle]] applies, and the money stays at the bank.

**Counting.** A period of months or years ends when the same calendar day of its last month ends. If that month has no such day, it ends on its last day. Counting back works the same way. A step due on a day may be taken until that day ends. Days are days of the bank's own time zone.

| Rule | Condition | Proposed decision |
|---|---|---|
| DRM-01 | Something happens on an account, or its holder contacts the bank | Decide with the table **What counts as a sign of use**. Record the kind, date and evidence of each sign. A sign restarts every period below, except the French period after a death, and stops every step before the money is sent. |
| DRM-02 | A period in the table **When an account is dormant** ends without a sign | Mark the account dormant from that day. The mark changes no balance and no permission. Remove it at the next sign. |
| DRM-03 | An account is dormant at BE or FR, or gets close to the end of ten years at FR or MA | Look for the holder with the table **Finding the holder**. Keep the text, address, way and date of every message. A missing or late message opens a case and stops DRM-04 for this account until compliance decides. |
| DRM-04 | The time for the transfer in the table **When the money goes** has come | Follow the four steps under **Handing over the money**. |
| DRM-05 | The money is with the fund | The bank pays nobody. It tells a person who asks where the money is, whether and until when it can still be claimed and how, and gives proof of the transfer. It keeps the records until the claim period ends. |
| DRM-06 | The bank finds that it handed over money although a sign, an open item or a missing message should have stopped it | On the same day record a named obligation to the holder for the full amount from the bank's own money, and ask the fund what it still holds and whether it paid anyone. Pay the holder once the fund answers, or once the holder declares in writing what they received and passes any claim against the fund to the bank, whichever comes first. Take off what the holder already received from the fund. What the fund later pays to the bank clears the bank's exposure and never goes to the holder again. No closed account is reopened (ACC-26). |

## What counts as a sign of use

| Event | BE | FR | MA |
|---|---|---|---|
| Order, card payment or cash withdrawal by the holder | Yes | Yes | Yes |
| The same by a legal representative or, after a death, by an heir | Yes | Yes | Yes |
| The same by a person with a mandate | Yes, as a reading | Yes | Yes, as a reading |
| An act on another account of the holder at the same bank | Yes | Yes. For the ten years this is a reading | REVIEW, because the law speaks of the account itself |
| Any contact in which the bank knows that it deals with the holder, such as a login that nobody denies, a call or a signed receipt for a letter | Yes | Yes | Yes, if it concerns this account. Otherwise REVIEW |
| Money from someone else, or a payment collected under an old mandate or standing order | No for money that comes in. REVIEW for a payment out | Yes while the holder lives, because every operation counts except those in the next row | No for money that comes in. REVIEW for a payment out |
| Interest and the bank's own fees | No | No | No |
| A letter that comes back, or that nobody answers | No | No | No |

On a joint account a sign from one holder counts for the account. This is a reading for all three countries. A sign that waits for REVIEW stops the transfer until it is decided.

The laws name cards, cash and standing orders, so the table does too. [[Payment-Rules]] offers none of them yet. Their rows matter only once the lab adds one.

## When an account is dormant

| Bank | Dormant from |
|---|---|
| BE | Five years after the last sign |
| FR, living holder | Twelve months after the last sign |
| FR, after the death of the only or last living holder | Twelve months from the death if no heir told the bank that they claim the money. Only such a claim ends this period. Money from someone else does not |
| MA | The law has no such state before the end of ten years. The bank uses the mark from the day on which the notice in DRM-03 is due |

**Death.** At BE the periods run on from the last sign of the holder or an heir. At MA ACC-30 applies from the death on, and it stays open whether the account is closed. As a local choice nothing goes to the fund after a death at MA before compliance has decided, whether or not the account is closed. The law also names those who claim under the holder, so compliance must decide before the ten years end. At FR the period after a death replaces the ten years, also if they would have ended earlier. That is a reading. If the bank at BE learns of the death less than six months before the end of the sixth year, or after it, REVIEW sets the day. This is a local choice with a legal risk, because the law may already have fixed the last day. An act of an agent before the bank knew of the death counts as a sign, as a reading. On a joint account with a living holder there is no period after a death, and the signs of the living holder count.

**One of several heirs at FR.** These are readings of S335, L. 312‑19 and L. 312‑20.

- *A claim within the twelve months after the death.* The account does not become dormant by the death, because the law asks that no heir claimed. That holds for the whole account and not only for the share of the one who claimed. If this heir is paid under [[Account-Holder-Events]], the rest stays at the bank. The bank looks for the others with the steps of **Finding the person** in [[Former-Holder-Money]]. The rest may still fall under the ordinary period of ten years, although the law names there only the holder and those who act for the holder. So ten years after the last payment or the last sign of an heir who has not been paid, compliance decides whether the money goes to the fund by this law or under FHM-05. If the last holder of a joint account has died, ACC-33 applies as well, so nobody is paid a share alone. If the ten years of a silent heir have ended and another heir still asks, *One of several is silent* in [[Former-Holder-Money]] applies in the same way.
- *A claim after them.* The account is dormant already, and the law counts three years from the death. A late claim is paid as [[Account-Holder-Events]] says, or [[Joint-Account-Events]] if the account was joint, as long as the money is at the bank. As a reading, the rest goes to the fund after the three years. REVIEW confirms the day, because the law does not name this case.
- *Heirs who are known* are told of both days as soon as the bank learns of the death.

**Money that cannot be used.** An account that law, a court or a contract makes unavailable, for example because of an attachment, an asset freeze or an insolvency, does not become dormant for that reason. At BE the whole procedure stops while this lasts. The draft applies the same at FR and MA. A stop under [[Stopped-Payments]] is not such a case. It only delays steps 1 and 2 and restarts no period and no search. A confirmed freeze, a seizure or a sequestration that follows it is one. When the money becomes available again:

- BE, if the five years have ended by then, looks for the holder again from the first letter, also if the sixth year has ended. REVIEW explains the delay.
- FR, if the holder lives, always counts ten new years from that day unless a later sign starts them later. The law says this for money that was blocked by law, by contract or as security. Using it for a payment account after an attachment or a freeze is a reading that protects the holder. For a dead holder the law names no such day, so the bank tells the known heirs at once and REVIEW sets the date.
- MA still counts from the last sign. If the day of the notice has passed by then, it sends the notice again and waits six months from it.

## Finding the holder

| Bank | Steps |
|---|---|
| BE, more than €250 | 1. Send a letter. The suggestion is within one month after the account became dormant. 2. If the letter comes back, or a month passes without a sign, look up the address in the national register and send a registered letter with proof of receipt. A signed receipt is a sign. 3. If a month passes after the registered letter without a sign, or it comes back unsigned, the search has failed |
| BE, €250 or less | The law requires no search. The suggestion is one letter that says that the money will be lost, because the holder cannot claim it after the transfer. Wait one month after it. If it comes back, use every other contact that the bank has. If compliance confirms that the law allows it below this limit, look up the address once and send the letter again. The month starts again with the last of these messages, but never moves the last day of the law |
| FR | 1. Tell the holder, a known representative or known heirs when the account becomes dormant, and again every year. 2. Tell them again six months before the ten years end. If the postal address is no longer valid, use every other contact that the bank has. 3. Search the register of deaths once a year. When the bank learns of a death, tell the known heirs at once |
| MA, MAD 200 or more | Send a registered notice to the holder or the heirs on the day six months before the ten years end |
| MA, less than MAD 200 | The law requires no notice. The suggestion is to send a plain one |

Each message says which account it concerns, what will happen, by when and how to prevent it. At BE the bank may charge for its search up to a tenth of the balance and at most €200, and FR has a yearly limit on all fees. The lab charges nothing.

**The Belgian limit of €250.** Add up all accounts of the holder at the bank. Do this when the account becomes dormant and again in step 1 below. If the total has moved from one side of the limit to the other, or the limit itself has changed, send the letters that fit the new side and begin their waiting time again. The bank never sends the money on the strength of a letter that told the holder the opposite. If this lasts beyond the sixth year, REVIEW decides. The law adds up the accounts of “one holder” and says nothing about joint ones (S527, Article 49/2, which still names the old amount of €60). As a cautious local choice the whole balance of a joint account counts for each of its holders. The way without a search is used only if every holder stays at or below €250 in total. Otherwise every holder is looked for. The fund might still treat a holder whose own total is at or below €250 as one without a claim. REVIEW asks the fund before a letter to that holder speaks of a claim.

**The Moroccan limit of MAD 200.** Test it on the day when the notice is due and again in step 1. If the balance has reached MAD 200 since then, send the registered notice at once and let compliance decide when to close.

## Handing over the money

### When the money goes

| Bank | From | At the latest | What ends |
|---|---|---|---|
| BE, more than €250 | The search failed | The end of the sixth year after the last sign. The suggestion is one month after the search failed | The holder's claim against the bank. The claim against the fund begins |
| BE, €250 or less | One month after the suggested letter | The end of the sixth year after the last sign | Every right of the holder, at once |
| FR, living holder | Ten years after the last sign, or after the money became available if that is later | Three months later | The account closes by law |
| FR, after a death | Three years after the death | Three months later. If the bank learned of the death less than six months before that day, or after it, REVIEW sets the day and records why | The account closes by law |
| MA | Ten years after the last sign. Step 1 runs then, because the bank must close the account | No time was found for step 2. The suggestion is one month | The account closes |

### The four steps

1. **Close.** In one recorded step repeat the tests of the Belgian and Moroccan limits, and check that no sign has arrived, that every message was sent on time and that nothing in the list below is open. Then debit the whole balance, credit a named obligation called money for the fund and close the account. If a check fails, nothing changes.
2. **Send.** In one recorded step check again for a sign and for every open item in the list below, store the reference of the transfer, release it for sending and send the whole obligation once. If something is found, send nothing. The obligation then stays at the bank under ACC-26 with any restriction that reaches it. When the open item ends without a payout, step 2 may run again before the last day in the table. After that day compliance decides. If the open item was an attachment, a freeze, also one by mistake, or anything else that made the money unavailable, step 2 does not run again. The obligation stays at the bank and compliance decides under [[Former-Holder-Money]]. It takes account of the longer periods under **Money that cannot be used**. A restart repeats the stored transfer and never creates another. The same check comes before every new attempt. FR, MA and BE above €250 give the identity of the holder, the account and the amount. BE at €250 or less gives nothing about the holder. Sending posts nothing.
3. **Receipt.** When the fund proves that it has the money, debit the obligation once. The other side is simulated funding, because the fund is outside the lab and no service moves the money, see **Start and end of money in the lab** in [[Bank-Own-Accounts]].
4. **No receipt.** If the fund rejects the money, the obligation stays and the bank corrects the reason before it sends again. If the result is unknown, follow [[Payment-Recovery]] and send nothing until the first attempt has a proven result.

A payment to the account after step 1 is refused or returned as one to a closed account under ACC-07. If the holder or an heir comes forward between step 1 and step 2, the bank does not send the money. It pays the obligation under ACC-26, and to heirs only as [[Account-Holder-Events]] says, or [[Joint-Account-Events]] if the account was joint. Until one of them or a decision names who is paid, ACC-30 keeps the money apart. If they come after step 2, they are told how to claim from the fund. At BE at €250 or less they are told that no claim is left once the fund has the money. If the fund then rejects the money, they are paid by the bank in the same way.

**Open items.** Each of these stops steps 1 and 2, but not the search.

- An outstanding payment, hold, contested amount or return that is still expected.
- An attachment, asset freeze, insolvency, other restriction or open suspicion, and any stop under [[Stopped-Payments]] that has not ended.
- A claim by an heir, a representative or a creditor, or a dispute between joint holders.
- A sign that waits for REVIEW, or a case about a missing or late message.

If an open item lasts beyond the last day in the table, the bank keeps the money and compliance decides. An account that has not passed step 1 stays open. A deadline never overrides an open item.

## Until when the money can be claimed

| Bank | Claim | From |
|---|---|---|
| BE, more than €250 | Five years, then it belongs to the state. A payment into or out of the fund for this money, or a formal act that interrupts a period under civil law, starts the period again. The texts do not show that an ordinary request does | The day the fund received the money |
| BE, €250 or less | None | - |
| FR | Twenty years. Twenty-seven years if the transfer followed a death | The deposit date on the fund's receipt |
| MA | Five years | The transfer to the fund. The text does not name the first day |

The Belgian rules changed in 2026. The limit rose from €60 to €250 on 1 September. The period fell from 30 to five years on 11 June. Money of €250 or less that the fund had received before 1 September became the state's on that day.

## Not covered

Money that the bank already owes to a former holder after another kind of closing, for example under ACC-26 or ACC-32, stays where those rules put it. The texts read here speak of accounts, and it is open whether they reach such money. Compliance decides before any of it goes to a fund, see [[Former-Holder-Money]]. A Belgian account whose holder cannot be identified also goes to REVIEW. The law would send its money on without data and end all rights, whatever the amount.

## Choices for the owner

| Choice | Suggestion | Alternative |
|---|---|---|
| Message below the Belgian and Moroccan limits | Send one | Send none, as the law allows. The holder then loses the money without a warning |
| MA time from closing to transfer | One month | Another period |
| End of a basic account at BE after 24 months without a payment, which S371 VII.59 allows and S330 leaves as it was | Do not use it | End it with two months' notice under ACC-31 |
| When BE sends the first letter and the money | One month each | Other times within the sixth year |
| Login without an order | Counts as a sign | Do not count it. More people lose access although they were in contact |

## When to look again

Look again if the Belgian limit or period changes, if Morocco sets a time for the transfer, or if the owner allows savings accounts.
