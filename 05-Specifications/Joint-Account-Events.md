# Joint accounts when one holder is affected

Draft for owner review · 2026-12-29 · Apply the shared evidence and failure rules in [[Business-Specifications]] and the rules of [[Account-Holder-Events]]. Sources and limits are in [[Joint-Account-Evidence]]. Public examples are in [[Joint-Account-Cases]].

These rules cover an account with two or more holders when one of them dies, loses capacity or becomes insolvent while a payment is outstanding. Here A is the affected holder and B is any other holder. If there are several other holders, each may order as B, and every one of them must agree wherever B's agreement is needed. Where this note is silent, A follows ACC-15 to ACC-18 as if A were a sole holder. Where the two notes differ for a joint account, this note prevails. If the event reaches every holder, or if two events reach the account, use the stricter result. Closure by the bank follows ACC-19 for all holders together. An attachment or freeze of A's money follows [[Account-Lifecycle]] first. Everything below is a local proposal for the fictional banks and grants no legal clearance.

Keep three questions apart. Who may give orders comes from the account agreement. Who owns the money comes from its origin and from family or property law. Who may claim A's part comes from inheritance, protection or insolvency law. An answer to one never answers another. In particular, no rule here splits a balance automatically. That is a cautious local choice, see **Shares** below.

## Rules

| Rule | Condition | Result |
|---|---|---|
| ACC-20 | An event of ACC-15 is reported for one holder of a joint account | Record every holder, the agreement that sets who may sign, who gave and who approved each outstanding order, and any earlier or later notice from a holder, heir or representative that objects or ends separate signing. Use “each alone” only if the agreement on record lets one holder dispose of the whole balance. Otherwise treat the account as “all together”. The word “joint” in a title proves nothing. Stop A's new orders and those of anyone acting for A under ACC-15. B's own signing power as a holder does not end because of A's event. A mandate that A gave alone or together with B stops, and B may give a new one where B may still sign alone. For B's orders and access, an unverified report counts as the event it names, and as insolvency if it names none, until it is verified or disproved. A's own orders keep the treatment of unverified reports in ACC-15. If A is an insolvent person, record which assets the procedure covers. If the record proves that the joint account lies outside them, the procedure changes nothing here. If that is unclear, use the tables. Tell B at once that the signing conditions have changed, but not why. A holder event never turns the account into B's sole account. |
| ACC-21 | An order from the joint account is outstanding when A's event is recorded | Give the event, each objection and the sending one durable order, also when they look simultaneous. A restart or retry never sends an order twice. An inquiry about a sent order continues whatever happens to A. First settle whose order it is. An order that A gave, or that needed A's signature, follows ACC-16 and ACC-17 for A's event. An order that B gave alone, on an account recorded as “each alone”, follows the table below. An order that B gave alone where all had to sign is not a valid order. Do not send it. If it was sent, contest it and escalate as a possible unauthorised payment. An order that still lacks A's signature is not sent on B's signature alone. Record exposure once for the whole account. Never debit another account of B for it, and never book it as B's debt without a recorded decision. |
| ACC-22 | A new order, objection, return or credit reaches the joint account after A's event | Use the access table below. When access stops, keep the whole balance unusable, go to REVIEW at once and ask B for proof of any money that is B's alone. Credit a return, released hold or new payment once to the joint account on time. It does not become the property of whoever gave the order or is named as payee. It follows the access table, and a return first clears exposure as in ACC-18. Pay out or divide money only on a recorded decision that names its ground, the shares and their proof, and with the agreement of every other holder and of all verified heirs or the authorised representative or office holder, or on a court decision. Asking all heirs is the cautious local choice explained in [[Account-Holder-Events]], and a request for one heir's share goes to REVIEW. At BE the tax list comes first after a death. At MA one holder's event does not close the joint account in this draft, so new credits are accepted and kept apart. |

## B's own order

This table applies to an order that B gave alone on an account recorded as “each alone”, once the banks settle. “Complete”, “contest” and “before” mean the same as in [[Account-Holder-Events]], including the need for an intact hold. An objection recorded before B's order was received makes the order invalid under “all together”.

| A's event | Unsent order | BE, sent order settles | FR, sent order settles | MA, sent order settles |
|---|---|---|---|---|
| Death or loss of capacity | FR continues. BE and MA stop and go to REVIEW | Complete if it was sent before the bank first heard of the event | Complete | Complete if before and unaware |
| Liquidation or bankruptcy | Stop and go to REVIEW | Contest | Complete if before | Contest |
| Reorganisation that leaves payments with A | BE and FR continue. MA stops and goes to REVIEW | Complete | Complete | Contest |
| Any other insolvency or debt settlement procedure, including an unknown one | Stop and go to REVIEW | Contest | Contest | Contest |

## Who may give new orders

| A's event | BE | FR | MA |
|---|---|---|---|
| Death | Nobody, once the bank knows. A surviving spouse or legal cohabitant may receive one recorded advance within the legal limits of half the available credit and €5,000 across all banks | B, if the account is “each alone” and no objection is recorded | Nobody until REVIEW decides |
| Loss of capacity | Nobody until REVIEW decides | B, if the account is “each alone” and no objection is recorded | Nobody until REVIEW decides |
| Reorganisation that leaves payments with A | Both as before | Both as before | Nobody until REVIEW decides |
| Any other insolvency procedure | Nobody until REVIEW decides | Nobody until REVIEW decides | Nobody until REVIEW decides |

On an account that needs all signatures, nothing new is sent without every other holder and the verified representative of A. After a death this means all verified heirs together, or a document that gives one person that power. The Belgian advance is possible on both kinds of account.

## Objection

**Effect.** A notice from B, from A's verified representative or from a verified heir that objects to separate signing changes the account to “all together” from the moment the bank receives it. This includes a request to block or close the account. It stops new orders before acceptance. A valid order received before the notice but still unsent stays held and goes to REVIEW under ACC-16 with its original clocks and the risk of late execution. Stopping it is a local choice, because the ban on withdrawal at BE and FR runs from receipt and could require sending it. An order received before the notice and already sent keeps its result in the table at BE and FR. At MA an order can be withdrawn until the debit, so contest it. An unverified objection stops new and unsent orders and goes to REVIEW. Tell every other holder. The notice does not close the account and divides nothing.

**One heir.** The Dutch terms in S415 let only all heirs together end separate signing, and the French ministry speaks of “the heirs”. This draft lets one verified heir stop new orders because the money can still be released later, while a payment cannot easily be recovered. S414 goes against this choice. There a sole heir could not demand a block without signs of abuse or a clear conflict. One heir never gains a right to the whole balance.

## Why the results differ

**France.** Each solidary creditor may demand the whole, and payment to one frees the bank toward all (S378). The ministry says that a joint account normally stays open for the survivor (S379). A's death or guardianship ends the mandates A gave, and B does not act under one. S378 also bars a guardian from closing an existing account without permission. The agreement must be proved, because S408 refused to presume it for a transfer made the day after a death. S407 and S409 let one holder end separate signing by notice. In S407 the bank had to answer for later cheques. That holder was alive, so its use for an heir or guardian is a local choice, and a guardian may need permission.

**Belgium.** Solidarity between creditors is not presumed there either, and one creditor cannot give up the whole claim alone (S405). After a death the bank may not pay out money that passes to heirs before it has given the tax authority a list, except for the capped advance (S373, S406). Bank terms conflict. S390 and S412 block the accounts of both spouses, while S411 calls continued use the main advantage of a joint account and also says that “the account” is blocked at death. S390 accepts no blame for orders that it carries out before notice, so it does not decide an order pending at notice. The draft uses the time the bank first heard as a local choice. The contrary reading is that the block and the tax list also stop the debit. No Belgian text was found on B's order after A loses capacity, so stopping new orders there is only caution.

**Morocco.** The bank may open collective accounts with or without solidarity (S250, Article 490). People who stipulate one performance together in one deed are deemed solidary (S380, Article 153). Yet Article 801 of S380 applies the rule for several heirs to a joint deposit unless it was expressly agreed that one person may receive it. Article 503 of S250 closes the account on the death of the client, in the singular. S416 reports that some bank forms end or freeze the account and others let the survivor continue. None of these readings is established. As a provisional choice the draft keeps the joint account open, stops new orders and asks for a decision.

**Shares.** Between solidary creditors the default at BE and FR is equal parts, unless law, contract or, at BE, the circumstances give another division (S405, Article 5.172, and S378, Article 1309). With two holders that would be half each. The same French article divides the dead holder's claim among the heirs. These texts concern a claim, and S410 presumes the money of spouses to be undivided and lets one prove sole ownership. How they fit together for a bank balance is open under G017. The draft therefore pays no half automatically, and REVIEW must state this contrary reading to a holder or heir who asks for one.

**Insolvency.** No ruling was found on a transfer that B ordered while A's bankruptcy or liquidation opened. In S410 the money on a joint account was presumed undivided between spouses, and the spouse had to prove sole ownership against the liquidator. That speaks against treating B's order as harmless to the estate, and against giving the liquidator everything. For a person the procedure may not reach a private account at all (S377, L641-9, and S371, XX.110). A's own French order from the day before can complete, so B's completes under the same test.

## Limits

- At BE the accounts that a surviving spouse holds alone can also be caught (S373, Article 96, applied by Article 97). This note does not cover them. Send them to REVIEW and do not treat them as unaffected.
- The effect of matrimonial property, of A's debts for a joint overdraft and of consumer debt settlement on B is not researched here.
- B's hardship while access is stopped is a reason for a fast decision, never for an automatic release.
- G017 owns the open legal questions. If the record cannot show who gave an order, which signatures were needed or when the bank first heard, the affected verdict is inconclusive.
