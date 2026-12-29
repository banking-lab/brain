# Payment concepts

Working vocabulary for [[Delayed-Confirmation]]. Verify the precise scheme rules and versions before approving a specification.

- **Instruction** — a request to move funds.
- **Posting** — a recorded change in one bank’s ledger.
- **Confirmation** — a message reporting an outcome. The sender may be waiting even after the receiver has posted a credit.
- **Settlement** — the discharge of the obligation between the banks. The simulation needs an explicit rule for when this occurs.
- **Reconciliation** — comparing records across systems to explain differences.

For the researched routes see [[European-Credit-Transfers]], [[Payment-Messages]] and [[Correspondent-Payments]].

Start with the [European Payments Council’s SEPA Credit Transfer overview](https://www.europeanpaymentscouncil.eu/what-we-do/sepa-credit-transfer), [ISO 20022 message catalogue](https://www.iso20022.org/iso-20022-message-definitions) and [Swift’s description of its role](https://www.swift.com/de/node/310155). A payment scheme, a message format and a messaging network answer different questions.
## R-transactions

Use [[Exception-Comparison]] for scheme-specific exceptions. Separate refusal, money sent back, a request to recover, an inquiry, a customer remedy and a correction of a bank’s own posting. Compare the original and corrective legs separately.
