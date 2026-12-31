# Settlement money evidence

Checked 30 December 2026. Question: how do banks keep money ready at payment services, when can they add some, and what do they owe a customer when they have too little? See [[Settlement-Money]] for the proposals and [[Settlement-Money-Cases]] for the public cases. S045, S051, S053, S069, S077, S161, S250 and S371 stand here without their address, because a link could change the record on which the review or approval of another rule rests.

## Adding money

| Source | Finding | Limit |
|---|---|---|
| S722 [Information guide for TARGET participants, part 3, TIPS, release of June 2025](https://www.ecb.europa.eu/paym/target/consolidation/profuse/shared/pdf/Infoguide-R2025.JUN-Part-3-TIPS.pdf), PDF pp. 14 to 18 | Money can move between TIPS and the other accounts of a bank at the central bank only while those are open. From 02:30 on Saturday to 02:30 on Monday, and over other closing days, it cannot. The guide names Easter as an example. Instant payments go on in that time | Later editions exist for other parts. TIPS is one real instant service, and the lab's service copies none |
| S053, sections 1.5.3.6 and 1.6.1, PDF pp. 60 to 62 and 75 to 76 | A bank can set a lowest amount for its TIPS account. If the balance falls below it, TIPS asks for money by itself up to a set target. This is off while the other system is closed, and the balance is compared again when it opens. A refused request is not repeated by itself | Edition for November 2026. The bank sets this up in its settings |
| S723 [Industry perspective on emerging liquidity risks in instant payments](https://www.ecb.europa.eu/paym/groups/html/documents.en.html), PDF pp. 6 and 7 | Without enough money put there before, instant payments can fail although the bank has money elsewhere. Today a bank must work out on Friday what it needs for the whole weekend | Slides of an industry group for a round table with the ECB, 24 November 2025. The link leads to the list of documents, where they are item 3.2 of the AMI-Pay meeting of 2 December 2025. They argue for a change and set no rule |
| S161 | On its settlement service a payment that lacks cover is queued until there is money, and cancelled at the end of the business day. Each bank provides the money for its own payments from its account at the central bank | Page without a date. The approved lab service has its own rules, see [[Clearing-Settlement]] |

## What the bank owes the customer

| Source | Finding | Limit |
|---|---|---|
| S051, definition of an instant credit transfer in Article 2 and Article 5a(1) | An instant transfer is executed at once, 24 hours a day and on any calendar day. A bank that offers transfers offers instant ones too | The text names no exception for a bank at BE or FR that lacks money at the service. That there is none is a reading. The nearest text is Article 5a(2). It lets a bank in a country without the euro set a limit for some payments at certain times, for reasons of access to euros |
| S069, question 23, PDF p. 12 | Instant payments day and night “will require proactive management and forecasting of liquidity needs”, also from banks in the euro area | Not binding. The question was about banks outside the euro area |
| S077 Article 79(2), S371 Article VII.49 § 2 | A bank may not refuse an authorised order that meets all conditions of the contract, unless other law forbids it | Whether a warning before the order is enough care was not found in any text. No equal sentence was found in the French code, as [[Stopped-Payments]] notes for refusals |
| S077 Articles 83(1), 89(1) and 93 | The money reaches the payee's bank by the end of the next business day. For a payment that was not executed, the payer's bank gives the money back without undue delay and is liable. It is free of this only in abnormal and unforeseeable circumstances beyond its control, or if another law binds it | That a bank's own lack of money is no such circumstance is a reading. No court decision was looked for |
| Reason codes for ordinary transfers, EPC135-18 v6.1, pp. 6 and 10 (S176) | ED05 stands for a payment that did not settle because the money of the payer's bank was not enough. AM04 speaks of the account of the payee in the answer to a recall | No code was found for an agreed answer that fails because the payee's bank lacks money. The codes of instant transfers were not compared |

## What the rules before this draft left open

An independent reader, who knew no draft, found 31 situations without one clear result. They fall into five groups.

| Group | Situations | Now decided by |
|---|---|---|
| Nobody watches the money or may ask for more, before closed days, at night or with one person alone | 8 | LIQ-01 to LIQ-04 |
| Money comes late, twice, in a wrong amount, to a wrong place or during an outage | 5 | LIQ-05 |
| Customers' orders and what they hear | 5 | LIQ-06, LIQ-07 |
| Returns, recalls and what goes first | 5 | LIQ-08 |
| A closed or restored bank, a restored service, blocked deposits, mistakes of FR and the end of a product | 8 | LIQ-09 in part, and COR-09 to COR-12 in [[Money-Blocked-At-FR]] for blocked deposits. The rest stands under **What stays open** in [[Settlement-Money]] |

## Limits

- The rules of a real bank for its money during the day, and the rules of supervisors on it, were not read for this note. [[Bank-Books-Evidence]] reads some of them for BE and FR. Slides of S723 name Article 86 of the European directive on the supervision of banks. The lab models no supervision of money.
- Moroccan rules on the euros that a bank may hold for itself were not read. The page of the central bank on the currency market was found, but not its circulars.
- The low mark, the target, the factor for closed days, the limit of three targets and all hours are proposals of the lab. No source gives a number.
