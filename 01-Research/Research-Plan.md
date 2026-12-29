# Research plan

Status — open. Start with the smallest transfer that requires coordination between two banks. No platform or framework has been selected.

| Investigation | Evidence to collect | Decision it informs |
|---|---|---|
| Banking simulators and ledgers | Compare at least two candidates on license, local startup, isolated deployments, reset and read-only history. Reproduce one transfer where possible. | Reuse an existing ledger or build a small one. |
| Payment schemes and messages | Check current EPC rulebooks, ISO 20022 definitions and Swift guidance. Trace one instruction, status and settlement event. | Choose the first supported flow and list deliberate simplifications. |
| Blockchain interoperability | Compare [[Blockchain-Interoperability]] and [[Bank-Infrastructure-Reuse]] with the proposed [[Ledger-Trials]]. | Determine whether coordination adds useful evidence or recovery capability. |
| Authentication | Identify three distinct local sign-in mechanisms. Test account separation across UI, CLI and SDK. | Select the smallest reproducible identity setup. |
| Evaluation tools | Try a public synthetic case with an independent expected result. Compare repeatability, isolation and evidence export. | Choose one initial adapter. |

Payment research as of 2026-12-28 covers [[European-Credit-Transfers]], [[Payment-Messages]] and [[Correspondent-Payments]]. The proposed flows are in [[Payment-Mesh]]. Local execution remains untested.

For each finding, record the source URL, version, date checked, method, result, limitations and recommendation. Separate documented capabilities from behavior observed locally. Link the resulting decision in [[Decision-Log]].
