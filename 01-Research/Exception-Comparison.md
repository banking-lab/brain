# Payment exceptions across settlement models

Documentary review · 2026-12-29. Start with the economic event. Identify the original instruction, individual leg, controlling institution, instrument, authority, timestamp, proof of commitment and any separate claim. Ask which account changed, whether an instruction is still executable and who owes the next action. A refund duty can exist before a recovery response. A technical failure can coexist with final payment.

## Same failure, different procedures

S175 [EPC SCT R-transactions September 2026](https://www.europeanpaymentscouncil.eu/document-library/guidance-documents/guidance-reason-codes-sepa-credit-transfer-r-transactions). The four SCT exceptions are Reject, Return, Recall and Request for Recall by the Originator (RFRO). The separate inquiry seeks evidence or correction. Version 6.1 changes only RR02 and RR03 address timing from S048.

S176 [EPC135-18 v6.1 §3 pp. 5–7 and 10](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-09/EPC135-18%20v6.1%20Guidance%20on%20Reason%20Codes%20for%20SCT%20R-transactions.pdf). ED05 covers a settlement failure from inadequate originator interbank funding. The SLA determines action. AM04 concerns insufficient beneficiary funds for recovery. AM05 may be Reject or Return for suspected duplication. Investigate before assuming a duplicate. AC04 may indicate closed account for Return or negative recovery. MS03 is a possible privacy alternative in a Return only (p. 14). S067 index 4.19 does not list it for a negative recovery answer. AM04 is also barred in some countries, with CUST as the alternative (pp. 6–7). AM09 concerns wrong amount RFRO.

S177 [EPC instant reason guidance v7.1 September 2026](https://www.europeanpaymentscouncil.eu/document-library/guidance-documents/guidance-reason-codes-sepa-instant-credit-transfer-r). SCT Inst lists Reject, Recall and RFRO. S092 pp. 39–42 and S068 §§2.6–2.12 distinguish a positive recovery using pacs.004 from an ordinary automatic Return. Compare ten banking days or 13 months by Recall reason and the 15 banking day response with the separate ten-second availability clock. Restoration on silence does not settle any of these claims.

S178 [EPC direct debit overview, rolling](https://www.europeanpaymentscouncil.eu/what-we-do/sepa-direct-debit). Core versus B2B refund section. Core has an eight-week no-justification refund after debit. B2B lacks that right for authorized collections. Neither creates a payer option for push transfers. No direct debit product is proposed.

S179 [PMPG Return of Funds and Rejects May 2025](https://www.swift.com/sites/default/files/files/return-of-funds-best-pratice-white-paper_may-2025.pdf). Settlement methods pp. 5–6. In correspondent messaging, INGA already settled at instructing agent implies pacs.004 for funds back. INDA at instructed agent can use pacs.002 before settlement and pacs.004 afterwards. Determine this per leg. CLRG follows the infrastructure. Cover would require separate funding proof. Market guidance, no universal SWIFT refund rule.

S180 [Swift Case Management, rolling](https://www.swift.com/products/case-management). Payment cancellations section distinguishes bilateral exchange and Stop and Recall, including camt.056 and camt.029. The revised Swift timetable checked 29 December 2026 schedules mandatory Tracker cancellation exchange for November 2029. See [[Message-Evidence]] for scope. A request can race forwarding. Check each agent’s actual response and journal. No inferred right to reverse an intermediary booking.

S181 [FedNow procedures v3.5 February 2026](https://www.frbservices.org/binaries/content/assets/crsocms/resources/rules-regulations/021326-fednow-service-operating-procedures.pdf). Payment return and request exceptions around pp. 90–93. Receipt and camt.029 indicating intention, rejection or pending differ from the pacs.004 movement. A liquidity management transfer uses another pacs.009 for funds back. US analogy only, edition-specific.

S182 [Circle post-mint actions, rolling](https://developers.circle.com/crosschain-transfers/post-mint-actions). CCTP failed destination execution. A reverting destination action also reverts mint there but may leave an attested unminted claim without automatic refund. Do not generalize atomicity across systems. USDC is outside the deposit model.

S183 [OpenZeppelin Community Contracts token API, rolling](https://docs.openzeppelin.com/community-contracts/api/token). ERC20Restricted and ERC‑7943 tooling distinguish freezing from forced transfer. Read forcedTransfer and permission checks in the fungible extension. Technical capability alone supplies no mandate, access right or bank settlement. No privileged transfer enabled in the lab.
## What could be reused in a blockchain study?

See S005 in [[Bank-Infrastructure-Reuse]] for the Bundesbank Trigger Solution. A failed lock, locked money before credit, and a failed credit instruction have different exits. The basic path and conditional path differ even on the same infrastructure. Keep the interim account, operator action and actual reverse settlement visible. This is evidence of one design only.

| Same €50 fault | Authority and proposed observation | Counterexample to a common undo |
|---|---|---|
| Before dispatch | Origin proves no outstanding executable intent, cancels once and releases only its own lock | An expired coordinator with a committed outbox can still deliver |
| After dispatch with no receipt | Ask the committing service, keep one case per original, leg and purpose and record evidence by stage | A lost receipt after FR booking makes a second debit unsafe |
| After final posting | Retain the original. Any authorized compensation needs a separate linked movement, fresh entitlement and funds checks, finality and both journals | A mirrored cancellation event cannot move a correspondent deposit |
| Token retirement with missing core credit | Resume only the owed conventional posting using finalized retirement and issuer register | Re-minting plus a delayed deposit credit creates two claims |
| Recipient spent the tokens | Prove current ownership and authority before any new transfer. Escalate shortage | A freeze restricts access without paying anyone. An administrative transfer is a new effect |

For an isolated study use the existing dispatch guard, durable identity and case records in [[Ledger-Coordination]], [[Tokenised-Deposits]] and [[Message-Contracts]]. Record the linked case and original finality reference in the audit history. Keep customer details and reasons private to the responsible bank. Require local journal evidence even with a finalized network event. Race cancellation and dispatch, replay a compensation after restart, and lose each receipt in turn. Fail duplicate value or rewritten history. Without commitment, authority or spendability evidence the verdict is inconclusive. No chain, token, recovery mandate or additional R1 route is selected. G004 and G007 remain independent blockers.
