# Dormant accounts

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note covers a private person's payment account that nobody uses, from the last sign of its holder until the money belongs to the state. In each country the bank first hands the money to a public fund. That fund is the Caisse des Dépôts et Consignations at BE, the Caisse des dépôts et consignations at FR and the Caisse de Dépôt et de Gestion at MA. All three are simulated. Sources and limits are in [[Dormant-Account-Evidence]]. Public cases are in [[Dormant-Account-Cases]]. Savings, securities, safes and business accounts are not covered.

**Which rule comes first.** A dormant account is still an ordinary account. Money can come in and the holder can use it at any time. [[Account-Lifecycle]], [[Account-Holder-Events]] and [[Joint-Account-Events]] apply unchanged. Nothing here lets the bank refuse a payment because the account is dormant.

**Counting.** A period of years starts on the day of the last holder act and ends when the same calendar day of the last year ends. 29 February without a match becomes 28 February. A step due on a day may be taken until that day ends. Days are days of the bank's own time zone.

| Rule | Condition | Proposed decision |
|---|---|---|
| DRM-01 | Something happens on an account, or its holder contacts the bank | Decide with the table **What counts as a sign of the holder** whether it is a *holder act*. Record its kind, date and evidence. A later holder act always restarts every period below and stops every step that has not finished. |
| DRM-02 | A period in the table **When an account is dormant** ends without a holder act | Mark the account dormant from that day. The mark changes no balance and no permission. Remove it at the next holder act. |
| DRM-03 | An account is dormant at BE or FR, or gets close to the end of ten years at BE, FR or MA | Look for the holder with the table **Finding the holder**. Keep the text, address, way and date of every message. A missing or late message opens a case and stops DRM-04 for this account until compliance decides. |
| DRM-04 | The period for the transfer in the table **Handing over the money** has ended, or at BE the search has failed | Hand the money to the fund in one recorded step after the check **Before the transfer**. |
| DRM-05 | The money is with the fund | The bank pays nobody. It tells a person who asks where the money is, until when it can be claimed and how, and gives proof of the transfer. It keeps the records until the claim period ends. |
| DRM-06 | The bank finds that it handed over money by mistake | Restore the holder's money at once from its own funds in an open account of the holder, and open a case to get the money back from the fund. The case never delays the holder. |

## What counts as a sign of the holder

| Event | BE | FR | MA |
|---|---|---|---|
| Order, card payment or cash withdrawal by the holder | Yes | Yes | Yes |
| The same by a legal representative or, after a death, by an heir | Yes | Yes | Yes |
| The same by a person with a mandate | Yes, as a reading | Yes | Yes, as a reading |
| An act on another account of the holder at the same bank | Yes | Yes | REVIEW, because the law speaks of the account itself |
| Any contact in which the bank knows that it deals with the holder, such as a login, a call or a signed receipt for a letter | Yes | Yes | Yes, if it concerns this account. Otherwise REVIEW |
| Money from someone else, or a payment collected under an old mandate or standing order | No for money that comes in. REVIEW for a payment out | Yes, because every operation counts except those in the next row | No for money that comes in. REVIEW for a payment out |
| Interest and the bank's own fees | No | No | No |
| A letter that comes back, or that nobody answers | No | No | No |

An act counts only for the account's holder. On a joint account the act of one holder counts for the account. This is a reading for all three countries.

## When an account is dormant

| Bank | Dormant from |
|---|---|
| BE | Five years after the last holder act |
| FR | Twelve months without an operation and without a sign of the holder. After a death, twelve months from the death if no heir told the bank that they claim the money |
| MA | The law has no such state before the end of ten years. The bank uses the mark from the day on which the notice in DRM-03 is due |

**Money that cannot be used.** An account that law, a court or a contract makes unavailable, for example because of an attachment or an asset freeze, does not become dormant for that reason. At BE the whole procedure stops while this lasts. The draft applies the same at FR and MA. When it ends, the bank does not send the money on at once, even if the years have passed. It looks for the holder again from the first step.

## Finding the holder

| Bank | Steps |
|---|---|
| BE, more than €250 on all dormant accounts of the holder together | 1. Send a letter within one month after the account became dormant. 2. If the letter comes back, or a month passes without a holder act, look up the address in the national register and send a registered letter with proof of receipt. A signed receipt is a holder act. 3. If a month passes after the registered letter without a holder act, the search has failed |
| BE, €250 or less | The law requires no search. The suggestion is one letter that says that the money will be lost, because the holder cannot claim it after the transfer |
| FR | 1. Tell the holder, a known representative or known heirs when the account becomes dormant, and again every year. 2. Tell them again six months before the ten years end. If the postal address is no longer valid, use every other contact that the bank has. 3. Search the register of deaths once a year |
| MA, MAD 200 or more | Send a registered notice to the holder or the heirs on the day six months before the ten years end |
| MA, less than MAD 200 | The law requires no notice. The suggestion is to send a plain one |

Each message says which account it concerns, what will happen, by when and how to prevent it. At BE the bank may charge for its search up to a tenth of the balance and at most €200, and FR has a yearly limit on all fees. The lab charges nothing.

## Handing over the money

| Bank | When | What the fund learns | What ends |
|---|---|---|---|
| BE, more than €250 | After the search failed and before the end of the sixth year after the last holder act | Name, first name, date of birth, national number and account number | The holder's claim against the bank. The claim against the fund begins |
| BE, €250 or less | From the day the account is dormant, after the suggested letter and one month, and before the end of the sixth year | Nothing about the holder | Every right of the holder, at once |
| FR | Within three months after ten years without an operation or sign. After a death, within three months after three years from the death | Identity, last address, account, balance and the date that started the period | The account closes by law |
| MA | The bank closes the account when ten years have ended. No time for the transfer was found. The suggestion is one month | Identity, account and balance | The account closes |

At FR the later of the last operation and the last sign of the holder starts the ten years. A death that the bank learns of late still counts from the date of death, but no transfer happens before the bank has told the known heirs and given them six months. This last part is a local choice.

**Before the transfer.** In the same recorded step check that no holder act has arrived, that every message was sent on time and that nothing below is open. If a check fails, nothing moves.

- An outstanding payment, hold, contested amount or return that is still expected.
- An attachment, asset freeze, other restriction or recorded suspicion.
- A claim by an heir, a representative or a creditor.
- A dispute between joint holders.

An open item stops the transfer, not the search. If it lasts beyond the last day for the transfer, the bank keeps the money and compliance decides in REVIEW. The bank never lets the deadline override a restriction.

**Postings.** Debit the full balance of the account and credit the bank's settlement asset once, with the reference of the fund's receipt. Fees are zero. The account then closes, and a later payment to it is refused or returned as one to a closed account. If the fund rejects the transfer, or its answer is missing, follow [[Payment-Recovery]]. Never send it a second time without proof that the first one failed. Until the receipt arrives the money is a recorded debt of the bank to the holder and the account takes no new order.

## Until when the money can be claimed

| Bank | Claim | From |
|---|---|---|
| BE, more than €250 | Five years, then it belongs to the state. A claim or a payment from the fund starts the period again | The day the fund received the money |
| BE, €250 or less | None | - |
| FR | Twenty years. Twenty-seven years if the transfer followed a death | The deposit date on the fund's receipt |
| MA | Five years | The transfer to the fund. The text says until a new period of five years ends and does not name its first day |

The Belgian rules changed in 2026. The limit rose from €60 to €250 on 1 September. The period fell from 30 to five years on 11 June. Money of €250 or less that the fund had received before 1 September became the state's on that day.

## Choices for the owner

| Choice | Suggestion | Alternative |
|---|---|---|
| Message below the Belgian and Moroccan limits | Send one | Send none, as the law allows. The holder then loses the money without a warning |
| MA time from closing to transfer | One month | Another period |
| End of a basic account at BE after 24 months without a payment | Do not use it | End it with two months' notice under ACC-19 |
| Login without an order | Counts as a sign | Do not count it. More people lose access although they were in contact |

## When to look again

Look again if the Belgian limit or period changes, if Morocco sets a time for the transfer, or if the owner allows savings or business accounts.
