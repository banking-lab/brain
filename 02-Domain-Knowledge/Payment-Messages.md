# Payment messages

Research checked 2026-12-28 by comparing ISO definitions with EPC usage guidelines and Swift guidance. The example is a proposed data mapping, with no XML validation or network execution.

## Read a message in context

ISO 20022 supplies a shared financial vocabulary, model and message definitions. A market practice narrows them. For example, in pacs.008.001.08, pacs denotes payments clearing and settlement, 008 the message definition, 001 the variant and 08 the version. The [ISO catalogue](https://www.iso20022.org/iso-20022-message-definitions?search=pacs.008) and [archive](https://www.iso20022.org/catalogue-messages/iso-20022-messages-archive?search=pacs.008) contain multiple releases. Pin a scheme, usage guide, effective date and message version together. The latest ISO release may be unusable on a particular route.

The [ISO FIToFICustomerCreditTransfer V08 definition](https://www.iso20022.org/standardsrepository/type/FIToFICustomerCreditTransferV08) permits more than one instruction. In XML the group header describes the message and each credit transfer block describes a transaction. A profile may restrict that multiplicity. One file, message, transfer and posting are four different units. The proposed lab starts with a single transaction per message.

### What to send and what to infer

The versions below are EPC examples from 2025 v1.0 [SCT customer guidelines](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2024-11/EPC132-08%20SCT%20C2PSP%20IG%202025%20V1.0.pdf), [SCT Inst customer guidelines](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2024-11/EPC121-16%20SCT%20Inst%20C2PSP%20IG%202025%20V1.0.pdf), [EPC115-06 inter-PSP](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2024-11/EPC115-06%20SCT%20Inter-PSP%20IG%202025%20V1.0.pdf) and [EPC122-16 inter-PSP](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2024-11/EPC122-16%20SCT%20Inst%20Inter-PSP%20IG%202025%20V1.0.pdf), section 2 in each. Apply the address updates in [[European-Credit-Transfers]]. Do not transpose these versions to a Swift interface.

| Business exchange | Message | Interpretation |
|---|---|---|
| Customer to bank | pain.001.001.09 | Initiate a credit transfer. A local UI can capture the same intent without producing XML. |
| Bank to customer | pain.002.001.10 | Report instruction status where supported. Distinguish group, payment information and transaction results. |
| Bank to bank | pacs.008.001.08 | Instruct a customer credit transfer. It can still fail. |
| Bank or CSM to previous party, or toward beneficiary for a profiled instant negative | pacs.002.001.10 | SCT reject or SCT Inst confirmation according to profile, sender and processing stage. RJCT needs its reason and original reference. Do not wait for a universal positive SCT acknowledgment. |
| Investigation | pacs.028.001.03 | Ask for original SCT Inst status or follow up a recall under the relevant dataset. Never express a new payment. |
| Recovery request | camt.056.001.08 | Seek cancellation or recall. Receipt does not authorize a refund. |
| Resolution | camt.029.001.09 | Can carry a negative recall answer. Interpret the specific investigation type. |
| Funds sent back | pacs.004.001.09 | Ordinary SCT return or successful recall response where allowed. Look for a separate settlement. Do not import ordinary SCT returns into instant timeout handling. |
| Account servicer to account owner | camt.053 and camt.054 | Statement and debit/credit notification respectively. Identify whose account and whether the entry is booked. A correspondent entry alone cannot prove recipient credit. |

Reporting families are illustrative, see [ISO cash management catalogue](https://www.iso20022.org/iso-20022-message-definitions?search=camt.053). Delivery channel, entitlement and version require agreement. Swift interbank funding uses additional messages in [[Correspondent-Payments]].

## Proposed public mapping for one €50 order

| Data | Public example and rule |
|---|---|
| Order identity | BE order 42 with customer retry key K42. The key belongs to the bank and customer. Account and authorized terms are compared. Identical requests return the same order. Changed terms with K42 produce a conflict. |
| Message identity | GrpHdr/MsgId BE-M7, creation time, transaction count 1. Record sender, receiver, service, schema and delivery attempt separately. |
| Payment identity | PmtId/InstrId BE-I7 is point-to-point. EndToEndId INV-42 carries the customer's reference. TxId BE-T7 identifies the interbank transaction in this example. Customer references may recur or be NOTPROVIDED. |
| Participants | Fictional debtor and creditor names, their account identifiers, debtor and creditor agents, instructing and instructed agents where applicable. Preserve the ultimate parties through intermediaries. No real identifiers in examples. |
| Value | Instructed amount EUR 50.00, interbank settlement amount EUR 50.00, no fees or conversion. Record value date and scheme service separately. If currencies differ, retain both amounts, agreed rate and charges. |
| Response | FR-M9 references BE-M7, its message type and original payment identifiers as required. Store result, reason, issuer and time. In a Swift chain preserve the UETR as well. |

Validate in order. Check the sender and permitted service, namespace and schema, then scheme field constraints, cross-field totals, identifiers, route, currency, timestamp and duplicate history. A valid XML document can still point to an unreachable bank. A second delivery has its own evidence, never a second financial effect. Quarantine conflicting payloads or uncorrelated replies. [[Message-Contracts]] owns the exact order of checks and how an isolated message ends. If original references are unavailable, show an unresolved correlation and mark the trial inconclusive.

**Profile dates rechecked 29 December 2026.** The former 14 November 2026 CBPR+ cutoff is obsolete. The [Swift address FAQ](https://www.swift.com/standards/iso-20022/iso-20022-faqs/iso-20022-removal-unstructured-address) now describes a November 2027 textual rule for structured or hybrid data without technical enforcement at that stage. Separately, EPC withdrew the November 2026 deadline and plans a decision by February 2027. Do not treat that meeting as a cutoff. Preserve structured data. Never invent a town from an account prefix. Apply current legal information duties independently. See [[Message-Evidence]].

### Instant profile check · 2026-12-28

For immediate single euro orders, S061, EPC121-16 2025 v1.0 §2.1.1, identifies pain.001.001.09. S063 and S068, EPC122-16 2025 v1.0, effective 5 October 2025, distinguish the original instruction (§2.1), negative and positive pacs.002 confirmations (pp. 39–53, RJCT and ACCP) and status investigation (§2.8.1). Both publication paths support the status distinction. Use the October copy for the amount constraint. EPC reissued these guides on 30 September 2026 with the same message and code rules. The November 2026 address cutoff on page 1 of the October copy is withdrawn. These checks exclude address changes, schema validation and other products. Neither the customer retry key nor the simulated evidence of usable credit is an additional wire field. See [[Instant-Transfers]].

For shared contract boundaries, checked 2026-12-28, S060 EPC132-08 and S062 EPC115-06, 2025 v1.0 §2.1.1, cover ordinary pain.001 and pacs.008 respectively. S062 §§2.3.1 and 2.7.1 distinguish rejection and recall follow-up. The earlier S065 exception list is historical. Verify the exact live profile before serializing. S030, the Swift UETR explainer’s intermediary instructions, calls for passing on the existing reference. Neither Swift provision governs an R2 order. These are profile boundaries for the shared simulation contract, not a full validation of other products.
For ordinary SCT see PRF-02 in [[Message-Contracts]] and S067 pp. 6–7 in [[Ordinary-Evidence]]. A local queue lookup is separate from an interbank claim or a reminder.

S064 checked 29 December 2026 lists camt.053.001.14 as BankToCustomerStatementV14. This catalogue entry establishes neither the fields required by MSG-08 nor the agreed wire edition.
