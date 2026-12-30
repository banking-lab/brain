# Money owed to former holders

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

An account can close while the bank still owes its holder money. The holder may not have said where it should go, or a payment may fail after the closing. This note says how the bank asks, how it looks for the person, how it pays and when the debt ends. Sources and limits are in [[Former-Holder-Evidence]]. Public cases are in [[Former-Holder-Cases]].

**Words.** A *former holder* is every person or company that held the account when it closed. *Money owed* is any amount that ACC-11, ACC-13, ACC-19 or another rule records as a named obligation or named open item of a former holder. It is *free* while no outstanding payment, hold, contested part, restriction, stop, suspicion, claim by somebody else or dispute between former holders stands against it. A *sign* is any contact in which the bank knows that it deals with the former holder or a verified representative, about any matter. An order on another account at the same bank is one too. A sign of one former joint holder counts for all of them.

**Which rule comes first.** [[Account-Lifecycle]] decides whether money is owed, whether it is restricted and whether a payment must go back instead. If a former holder has died, lost control or become insolvent, [[Account-Holder-Events]] and [[Joint-Account-Events]] decide who can receive the money. The laws on unused accounts speak of accounts, so [[Dormant-Accounts]] does not send this money to a fund. That matters most at BE, where a holder of €250 or less would lose every right by that way. If the last step of [[Dormant-Accounts]] stopped before the money was sent, it follows this note from then on.

Periods are counted as in **Counting** in [[Dormant-Accounts]].

| Rule | Condition | Proposed decision |
|---|---|---|
| FHM-01 | A holder asks to close an account, or the bank ends one | Ask where money that is left or arrives later should go, see **Before the closing**. No answer does not delay the closing. |
| FHM-02 | Money is owed to a former holder after the closing | Record it under **The record**. It stays the former holder's until one of the four ends in **How the debt ends**. |
| FHM-03 | Money owed is free and no valid payment instruction exists | Look for the former holder with the steps in **Finding the person**. |
| FHM-04 | A former holder, or somebody for them, says where to pay | Check and pay as **Paying** says. |
| FHM-05 | The years in **When nobody answers** have passed without a sign | Compliance decides whether the money goes to the public fund. Without that decision it stays at the bank. |
| FHM-06 | Money owed went to the fund | Tell a person who asks where the money is and how to claim it. If the bank should not have sent it, DRM-06 decides in the same way. If the fund sends it back, the debt under FHM-02 exists again. |

## Before the closing

1. *Ask.* With the request to close, or in the notice that the bank ends the account, ask for an account in the holder's own name and for an address that stays valid. Say that money can still arrive or come back later.
2. *Record.* Keep the answer with its date and who gave it. On a joint account all holders answer together, also if each could order alone. The closing ends that agreement, so it no longer lets one holder take the whole. This is a local choice.
3. *Use.* An instruction from the closing covers later amounts too, if it says so. It is checked again under **Paying** before each payment. After twelve months without a sign the bank asks once more before it uses it. That period is a proposal.

## The record

- Each amount has its own entry: former holders, amount, currency, cause, day it was owed, day it became free, restrictions, last sign, known addresses and every message. BKS-05 lists it with its age.
- The bank charges no fee on it and pays no interest unless the agreement or the law gives some. It never offsets it, books it as income or reopens the account. That holds for small amounts too.
- As a local choice the bank never relies on the time after which a claim can no longer be enforced. Those times are ten years at BE, five at FR and fifteen or five at MA. Whether and from when they run for this money is open. Such a time ends no entry.
- The record and the addresses are kept as long as the debt exists and until any claim against the fund has ended.

## Finding the person

| Step | When | What |
|---|---|---|
| 1 | By the end of the next business day after the money becomes free | The notice of INF-09, by letter to the last known address and by every electronic way that is known to be the person's |
| 2 | One month after step 1 without a sign | A registered letter to the last valid address, and every other contact that the bank holds, including the address given at the closing |
| 3 | One month after step 2 without a sign, or at once if a letter comes back | Search the public registers that are open to the bank, such as the company register for a company. A population or death register that the law opens for unused accounts is used only if compliance confirms that it may be used here |
| 4 | Every year on the day of step 1 | Repeat step 1 to every address that still works, and the search of step 3. If no address works, the search alone |

- All periods are proposals. The law read sets none for this money.
- Several amounts of one person share one search. A new amount does not start it again, but the next message names it.
- A message says how much is owed, from which account, how to answer and what will happen after the years below. It never asks for a password and does not show the full account number.
- A former joint holder gets their own message. One who answers does not end the search for the others.
- A new address counts only after the person has been identified by a way that the bank knew before.
- If the bank learns of a death, a loss of control or an insolvency, the search goes on with the people whom the other notes name. If a company no longer exists, REVIEW looks for the person who can receive its money. In both cases no money goes to the fund under this note until REVIEW has decided who that is.

## Paying

1. *Who.* The bank identifies the former holder again with a valid document and compares it with the record. An old login or password is not enough. A mandate from the time of the account ended with it. Somebody else needs a power that is verified under MND-01 for this payment, or must be a representative, office holder or heir under the other notes.
2. *Several former holders.* All of them say together who gets what. A single answer is recorded and the others are told. If they do not agree, or one cannot be found, the money stays until they do, a court decides or it goes to the fund for all of them. At MA the model agreement gives equal parts when a joint account closes, so REVIEW may pay a former holder that part unless somebody disputes it.
3. *Where.* An account in the name of the person who is owed. The payee check of the product must give a match. If it does not, ask the person before anything is sent. Another account, or another way to pay, goes to REVIEW.
4. *Fresh check.* In one durable step with the payment check restrictions, opposition, suspicion and the lists of names. If something is found, nothing is sent and the money is no longer free.
5. *Send.* Two operators approve. Send the whole free amount once, without a fee, by the end of the next business day after the last thing that was needed. The period is a proposal. Reserve the entry while the payment is out. Debit it once on proven settlement.
6. *It fails.* A proven failure or a return makes the entry payable again once and brings the person back to step 3 of this list. If the result is unknown, follow [[Payment-Recovery]] and send nothing else.
7. *Across a border.* At MA the money is paid in MAD inside the country. Any other payment needs [[Moroccan-Exchange-Controls]] first. Money that waits in suspense at MA is not free until the decision that it waits for.

An answer without everything needed is a sign. It gives no right to be paid. The bank says at once what is missing.

## When nobody answers

| Bank | Years without a sign | Way to the fund |
|---|---|---|
| BE | Five | A formal registered notice asks the former holder to accept the money. If a reasonable time passes, here three months, the bank may deposit it and must tell the former holder. It is freed from that message on |
| FR | Ten | The same, but the law sets two months after the notice |
| MA | Ten | The bank asks a court to name the place of deposit. A simple invitation may replace a formal offer. If the person is unknown no offer is needed. The bank tells the former holder of the deposit at once, unless that is impossible |

- *Why these years.* They are the ones after which money on an unused account goes to a fund. A former holder should not be treated worse than somebody who still has an account. No law read sets them here.
- *From when.* The later of the last sign and the day on which the money last became free. If money becomes free again after a restriction, all years count again.
- *A reading.* At MA the law says that silence or absence counts as a refusal if the payment needs the person's help. At BE and FR the articles name a creditor who does not take the money or prevents the payment. Whether silence is enough there, and what counts as telling somebody who cannot be reached, is open. So compliance decides each case and may ask counsel. If the message about the deposit did not reach the person, the bank does not count itself as freed. It then helps with the claim, and compliance decides whether the bank pays what the fund no longer pays.
- *Before the deposit.* The search of the last two years is complete, no open item exists and no sign has come. Then follow steps 2 to 4 of **Handing over the money** in [[Dormant-Accounts]], with the entry in place of the money for the fund. If step 2 finds something, nothing is sent and compliance decides anew. The identity of the former holders and the amount always go with the money, also below the Belgian limit.
- *If compliance says no.* The money stays, and step 4 of the search goes on. Compliance looks again after a year.

## How the debt ends

1. The former holder has the money, proven by settlement.
2. Somebody who can receive it for them has it: a representative, an office holder, the heirs, or a creditor under a court or enforcement decision.
3. The fund has proven that it received the money. The record of the deposit and of the message about it is kept, see **When nobody answers**.
4. A court decides that nothing is owed.

A mistake in the entry is corrected under [[Book-Controls]] and is no end of a debt. Nothing else ends it, neither time nor a small amount nor silence.

## Until when the fund can be asked

| Bank | Period |
|---|---|
| BE | Thirty years from the receipt by the fund. Ten if the holder cannot be found. The person is told the shorter one unless the fund says otherwise |
| FR | Thirty years without a payment in or out or a formal request |
| MA | Not found. The bank asks the fund before the deposit and tells the person what it answered |

The fund at BE may charge costs. At FR and MA the law puts the costs of a deposit on the creditor. The lab charges none itself.

## Choices for the owner

| Choice | Suggestion | Alternative |
|---|---|---|
| Whether the money may go to a fund at all | Yes, after the years above and with a decision each time | Keep it at the bank without an end. Then no claim is ever lost, but the entry never closes |
| Time limits for claims | Never rely on them | Rely on them after counsel has confirmed them, although ACC-11 forbids keeping the money as income |
| Letters for very small amounts | The same steps for every amount | One message for amounts below a limit, because the letters can cost more than the money |
| Former joint holders | All together | Pay one of them the whole, if the old agreement let each act alone |

## When to look again

Look again if a law or a ruling names money left after a closing, if the Moroccan fund publishes its rules for such deposits, or if business accounts get rules of their own.
