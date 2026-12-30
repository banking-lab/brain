# Product scope

The agreed constraints are in [[Decision-Log]]. The following behaviors are proposed for the first prototype.

- A customer identifies the bank and account currently in use before authorizing a transfer.
- An operator can look up a transfer after losing its confirmation.
- A customer signed into one bank cannot use that session to inspect another bank’s accounts.
- An auditor can relate the sender’s debit and receiver’s credit to the same payment.

Use [[Product-Coverage]] to check the product from installation through daily service and recovery. See [[Roadmap]] for proposed milestones.

Start with [[Business-Specifications]] for the draft operating rules and public review scenarios. See [[Payment-Mesh]] for the proposed customer journey, six routes, account movements and observable failure outcomes.

Open questions include who may initiate a payment, which interfaces ship first and how long an unresolved payment remains pending. See [[System-Boundaries]] and [[Delayed-Confirmation]].
