# Correspondent payments

Research checked 2026-12-28. Compared public Swift materials, correspondent banking guidance, EPC scheme coverage and Moroccan foreign exchange instructions. No real banking relationship, access entitlement, production message, price, exchange rate or settlement deadline was verified.

## Swift and the account relationship

[Swift's description of its role, undated](https://www.swift.com/about-us/who-we-are) covers financial messaging. To discharge an obligation, banks also need an account relationship or settlement system. In the [CPMI correspondent banking report, July 2016](https://www.bis.org/publications/correspondent-banking-final-report) model, a correspondent provides account and payment services to another bank. The same deposit is a **nostro** asset to the bank that owns it and a **vostro** liability to the bank that serves it. Reconcile these mirrored books without counting them as two pools of funds.

[Swift Standards Release 2025 migration guidance](https://www.swift.com/standards/iso-20022/iso-20022-financial-institutions-focus-payments-instructions?tl=en) ends normal MT/MX coexistence for the covered cross-border interbank payment instructions in November 2025. Legacy MT103 and MT202 COV terminology remains useful for reading old flows. The change did not retire every MT service. Model ISO 20022 under Cross-Border Payments and Reporting Plus (CBPR+) over FINplus. [Swift implementation FAQ](https://www.swift.com/standards/iso-20022/iso-20022-faqs/implementation) describes usage validation. The public materials do not establish every field rule in the release-specific MyStandards guides.

| Stage | Evidence and limit |
|---|---|
| Access | A bank identifier locates a party. Messaging authorization, account mandate, available balance and currency support are separate checks. |
| Network | Acceptance or rejection of a submitted message, then delivery evidence. A positive technical acknowledgment cannot tell a customer the money arrived. |
| Processing | Each agent can accept, hold for investigation, reject or forward according to its role. Preserve the reason, responsible bank and time. |
| Funding | A booked correspondent entry or settlement-system record proves the corresponding leg. Record amount, currency, value date and fees. |
| Beneficiary | A beneficiary-bank result and booked, available customer credit support completion. Reconcile the entire chain independently. |

The [Swift UETR explainer, undated](https://www.swift.com/payments/what-unique-end-end-transaction-reference-uetr) describes a 36-character tracking reference passed along the chain. A tracker can collect reported events. It cannot book the underlying accounts. Preserve the UETR across forwarding and link local message IDs to it. A retry key exists before the network reference and serves a different purpose.

## Three ways to carry one customer order

Compare [ISO pacs.008 V08](https://www.iso20022.org/standardsrepository/type/FIToFICustomerCreditTransferV08), [Swift workshop, 2020, p. 30](https://www.swift.com/sites/default/files/documents/swift_iso20022_payments_deep_dive_2020_slides_en02.pdf) and [PMPG cover guidance v4.1.1](https://www.swift.com/sites/default/files/files/pmpg-cover-payments-market-practice-guidance-v4.1.1.pdf). These establish flow semantics, not the complete current wire profile.

- **Direct.** France services Morocco's EUR account. France can credit that account for a payment to Morocco or debit it on a valid Moroccan instruction to pay a French customer. Send customer information in pacs.008. The two banks reconcile the entry.
- **Serial.** Belgium sends a pacs.008 to France, which processes its account leg and forwards a pacs.008 to Morocco. The ordering and beneficiary customers remain the same. The instructing and instructed agents change. Fees, holds and cut-offs can differ by hop.
- **Cover.** Belgium sends customer details directly to Morocco in pacs.008. A separate pacs.009 COV carrying underlying customer details moves the funding instruction through France. Match both paths using the linked reference, parties, currency and amount. In this lab hold credit until cover is booked. A plain pacs.009 CORE is a financial institution transfer. A cover message never creates a second customer payment.

Serial and cover are alternatives for one order. Sending both as independent payment paths risks duplicate funding. [[Payment-Mesh]] proposes serial first.

## Morocco and the euro area

[Office des Changes IGOC 2026, service imports, Articles 69–85](https://www.oc.gov.ma/sites/default/files/reglementation/pdf/2026-01/IGOC%202026.pdf) and the [official service import guidance, Article 85](https://www.oc.gov.ma/fr/personnes-morales/importations-de-services) show why the direction and purpose matter. For a resident business paying a non-resident service provider, establish eligibility, contract and performance conditions, invoice and/or contract evidence and any category-specific documents. Advance payments have separate conditions. Do not generalize this example to a family remittance, an export receipt or unrestricted EUR account access.

Proposed outbound example uses an already performed service, a fictional eligible company and synthetic document flags. A missing required document blocks dispatch. Unknown eligibility goes to review. Inbound use is a separate scenario with explicit simulated permission for the account and purpose. A test flag never represents legal authorization. Actual eligibility, reporting, account type, repatriation obligations, taxes and later circulars still require case-specific review.

The [2025 EPC One-Leg Out Instant Credit Transfer rulebook v1.2, September 2026](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC158-22%202025%20OCT%20Inst%20Scheme%20Rulebook%20v1.2.pdf) offers a separate design for a euro leg connected via an entry or exit PSP to a non-euro leg under an agreement. This deserves a later experiment. It supplies no evidence of a live Moroccan connection or an end-to-end ten-second guarantee. With just one Moroccan bank, credit its own customer internally. A transfer to a second Moroccan bank would require separate domestic clearing research.

For the revised address and case-management timeline see [[Message-Evidence]]. Cover is a comparison only. The active lab proposal uses direct or serial routing. A new return, repair, repeat delivery and fresh customer payment are distinct operations.

## Corridor update on 29 December 2026

S026 (Swift, Who we are, financial messaging) and S027 (CPMI July 2016 report overview, arrangements and payment messages) rechecked for their roles only. Neither proves a particular ledger movement, credit mandate or service level. Replace the earlier permission flags with [[Moroccan-Corridor]], [[Moroccan-Vigilance]] and [[European-Corridor]] for the commercial fixture. Apply [[Moroccan-Exchange-Controls]] to both directions.
