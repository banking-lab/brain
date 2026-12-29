# Moroccan exchange controls

Draft for owner review · 2026-12-28 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Research boundary checked 2026-12-28. [Office des Changes IGOC 2026, Articles 69–74](https://www.oc.gov.ma/sites/default/files/2026-01/IGOC%202026.pdf#page=57) addresses eligible service imports, contracts and payment after the service, with exceptions. [Official service import guidance, Article 85](https://www.oc.gov.ma/fr/personnes-morales/importations-de-services) addresses invoice and/or contract and category-specific evidence. See [[Correspondent-Payments]]. These sources do not determine a general customer allowance or validate the inbound scenario.

**Proposed simulation only.** MA evaluates the case before authorization. Use fictional eligibility and document flags. No personal records. The outbound example deliberately requires both invoice and contract. Its stricter rule is a lab choice. Evaluate the first applicable row.

| Rule | Condition | Decision |
|---|---|---|
| MAD-01 | Explicit prohibition, invalid mandate or disallowed account | FORBIDDEN regardless of amount. |
| MAD-02 | MA → BE or FR, resident company, completed service from a non-resident provider, explicit eligibility, matched contract and invoice, required category evidence present | Allow the exact unpaid EUR invoice balance subject to other checks. |
| MAD-03 | Service import with incomplete evidence, advance, disputed performance, mismatched supplier or different amount | REVIEW. Do not assume an exception. |
| MAD-04 | BE or FR → MA, synthetic inward receipt, permitted MAD account, purpose and parties match a dated simulation permission | Allow only the specified amount and direction. This is a synthetic test of incoming processing. |
| MAD-05 | Other purpose, unknown eligibility or missing permission | REVIEW. No generic exemption for small values. |

Bind permission to case, direction, counterparties, currency, amount and policy version. Reserve the invoice identity once at authorization. Release on definite pre-booking failure, keep blocked during uncertainty and mark used on successful funding. No second order may pay an already committed invoice. Review may resume only after recorded resolution and revalidation of eligibility, quote and consent.

**Examples.** A documented €100 invoice outstanding in full permits €100. Requests for €99.99 or €100.01 go to review in this slice. A missing invoice blocks even €0.01. An inbound authorization cannot pay an outbound invoice. Capture decision and evidence categories without storing documents. A blocked case has no payment dispatch, FX trade or balance change.

Further evidence is needed for real inbound categories, exceptions, reporting, taxes, later circulars, foreign-currency accounts and any purpose-specific ceilings. No regulatory compliance claim is made.
