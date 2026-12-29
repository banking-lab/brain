# Bank infrastructure reuse

Documentary research checked 2026-12-28. Compared technical diagrams, operator procedures, experiments with simulated and real value, and published bank interfaces. No bank was contacted and no software was run. See [[Blockchain-Interoperability]] for the initial project comparison. [[Bank-Adapter-Contract]] is a separate local proposal.

## Where did they connect?

| Evidence | Existing infrastructure retained | Added or changed | Limit of the evidence |
|---|---|---|---|
| [BIS Helvetia Phase II, January 2022, pp. 20, 24–26](https://www.bis.org/publications/project-helvetia-phase-ii-settling-tokenised-assets-wholesale-cbdc.pdf#page=20) | Banks booked and reconciled in existing core systems using ISO messages or manual import. | New wholesale central bank digital currency positions and mirror accounts, day-end comparisons with external records. | A direct node-to-core API was discussed as a deeper option. Continuous processing through a value-day change was outside the experiment. |
| [Swift and Chainlink results, August 2023, pp. 12–13, 20](https://www.swift.com/sites/default/files/files/results_report_swift_interoperability_experiments_final_310823.pdf#page=12) | Simulated back office generated familiar MT securities instructions. | An experimental software development kit at the Swift connection translated instructions, called custody and correlated status. | Simulated asset transfers. The MT 543 example is a securities instruction. It is not a current customer payment format. |
| [ECB Annex II, June 2025, §3.22, pp. 70–71](https://www.ecb.europa.eu/pub/pdf/other/ecb.exploratoryworknewtechnologies202506_annex02.en.pdf#page=70) and [Adhara, November 2024](https://adhara.io/2024/11/20/adhara-facilitates-blockchain-based-cross-border-corporate-payments-experiment/) | Existing accounts, interim entries and central bank settlement logic. | UBS and Deutsche Bank mirrored positions on separate Besu networks. A third network coordinated holds and a trigger linked to T2. | Simulated customers and TARGET test funds. The diagram describes a posting sequence, with no production database contract. |
| [Bundesbank Trigger Solution, process description v2.0, 24 November 2025, pp. 7, 12–16, 26–27](https://www.bundesbank.de/resource/blob/926812/ab59dbbb2a54a72b25bfe774b96bd4f4/472B63F073F071307366337C94F8C870/process-description-data.pdf#page=7) | T2 accounts, ISO 20022 cash instructions and existing reporting. | Portal or application API with status queries, alternatively a participant node with events. The central bridge handled conversion. | Service-specific procedures. The exact procedure version used in the earlier experiment is unverified. |
| [BIS Project Agorá, July 2026 real-value testing, tables 2–3](https://www.bis.org/project/agora) | Institutions carried out compliance, prepared ISO 20022 instructions and used external systems for redemption. | On-platform issuance, locking, settlement and redemption requests. Operator coordination, dual approval, manual FX inputs and statements. | Real value under controlled conditions. BIS expressly reports no direct RTGS or core banking integration in this test. |
| [Swift design, 30 March 2026](https://www.swift.com/insights/news/swifts-blockchain-based-shared-ledger-progresses-mvp-implementation), [launch release](https://www.swift.com/about-us/media-centre/press-releases/swifts-blockchain-ledger-ready-use-17-banks-set-pioneer-tokenised-cross-border-payments-trusted-global-infrastructure) and [early-adopter status, undated](https://www.swift.com/payments/payment-innovation/blockchain-based-ledger) | Existing payment applications, compliance processes and bank-selected settlement arrangements. | A shared record of commitments supporting always-on transfers with tokenised deposits. | Early transactions do not establish a particular bank's API, an underwriting model or availability for BE ↔ MA. |

## What the interfaces actually did

### Move translation to the messaging connection

The 2023 Swift design placed the experimental software within bank connectivity, on premises or in Swift's cloud. It parsed selected fields, prepared typed blockchain data and requested a signature from simulated custody through an API. It returned that signature to the message in field 70E using the SIGN qualifier. Chainlink's cross-chain interoperability protocol (CCIP) and a forwarding contract carried the request to a token contract. Event reports went back to Swift, which linked them to the originating instruction. The report describes Swift Translator as a possible future mapping tool.

This kept custody separate from message creation. It still required a field mapping, custody integration, permitted destinations, event monitoring and exception handling. The 2026 shared ledger descriptions do not confirm use of this experimental SDK, CCIP or the same message format.

### Let a bridge operate the settlement interface

The [Bundesbank v2.0 flow, steps 4–8](https://www.bundesbank.de/resource/blob/926812/ab59dbbb2a54a72b25bfe774b96bd4f4/472B63F073F071307366337C94F8C870/process-description-data.pdf#page=12) distinguishes workflow status from money. A participant could use a browser, an application connection or its own node. In the application interface, READY means submitted. PAYMENTLOCKED follows the successful debit into the interim account. HTLCREADY means the conditional release has advanced to the credit instruction. SUCCESS follows the completed payment. Treating READY as cash settlement would credit too early.

| Trigger case | Documented handling | Integration consequence |
|---|---|---|
| Debit fails | Failed status from the pacs.010 result | No funded receiving credit. |
| Funds locked, release condition fails or expires before credit | Return through pacs.004 | Track return completion separately from failure of the original. |
| Credit gets E076 | The service retries that credit once. | Reuse the existing obligation. A new customer order is unnecessary. |
| Credit still fails, or other rejection | Basic path returns funds. Conditional path stays HTLC-ready and the operator engages the receiving bank. | Separate recovery by phase and settlement mechanism. |
| Credit sent, status missing at cut-off | Excluded from automatic sweep. Operator investigates. | Silence may hide completed settlement. |

The ECB [June 2025 findings on atomicity](https://www.ecb.europa.eu/press/pubbydate/2025/html/ecb.exploratoryworknewtechnologies202506.en.html) stress the common operational arrangements needed for all-or-none settlement across systems. A conditional contract on one network alone cannot roll back an independent bank posting.

### Keep customer channels and treasury reporting

[J.P. Morgan Kinexys product description](https://www.jpmorgan.com/kinexys/blockchain-deposit-accounts) offers API, Swift and user-interface access. Its [BDA balances developer guide](https://developer.payments.jpmorgan.com/docs/liquidity-account-solutions/bda-balances/capabilities/balances) distinguishes interim available and booked amounts and supports historical queries. [HSBC's tokenised deposit service](https://www.business.hsbc.com/en-gb/products/tokenised-deposit-service) describes conversion of designated deposits at par and transfers between participating locations. These undated bank pages show customer-facing interfaces and product boundaries. They do not establish cross-bank fungibility or expose the private implementation of either bank.

Helvetia demonstrates the complementary back-office work. A bank must match external activity with its local mirror, compare closing balances and account for activity during the value-date switch. Agorá used pacs.008 and pacs.009 payment instructions and camt.053 statements. Its 17 real-value scenarios involved 28 institutions and central banks. Predefined windows, manual approvals and a fallback runbook made controlled testing possible without full automation. The test amounts and timing are observations, never customer limits or service guarantees.

## What counts as money?

The [EBA assessment of 12 December 2024](https://www.eba.europa.eu/publications-and-media/press-releases/eba-assesses-potential-benefits-and-challenges-tokenised-deposits) addresses a narrow case where an existing deposit claim is recorded on a distributed ledger. A different recording method alone need not change the claim. [BIS Bulletin 73, April 2023](https://www.bis.org/publications/bulletin-73-stablecoins-versus-tokenised-deposits-implications-singleness-money) distinguishes non-bearer deposit transfers settled in central bank money from bearer instruments. Neither source approves a particular lab token, grants Moroccan eligibility or establishes legal finality of a correspondent entry.

| Representation | Authority | Question for reconciliation |
|---|---|---|
| Read-only mirror | Bank core | Does it reflect the same position exactly once? |
| Commitment | Authorized participants under a coordination agreement | Who is obliged, and has the separate cash leg settled? |
| Restricted tokenised deposit | Issuing bank for its own customer | Which conventional balance was restricted and which claim can be redeemed? |
| Wholesale settlement asset | Relevant settlement system or issuer | Has value moved between the banks, and under whose rules? |

## Infrastructure limits worth reproducing

- [Besu QBFT guide](https://docs.besu-eth.org/private-networks/how-to/configure/consensus/qbft) and [proof-of-authority concepts, main branch](https://github.com/besu-eth/besu-docs/blob/main/docs/private-networks/concepts/poa.md?plain=1), rolling documentation. A four-validator example requires three signatures. Losing two halts progress. Block finality under the consensus assumptions says nothing about a separate FR journal. Four processes controlled by one bank do not supply four independent institutions.
- [Besu high-availability guide](https://docs.besu-eth.org/public-networks/how-to/configure-ha), rolling documentation. Recover missed log notifications from historical logs including the last observed block. Deduplicate the overlap. A new subscription alone cannot repair a gap.
- [CCIP execution guide](https://docs.chain.link/ccip/concepts/manual-execution), rolling documentation. Destination execution can fail and require another execution attempt. Preserve the original payment identity across attempts. No claim that CCIP supports the lab's private networks.
- The [Harmonia evaluation interface](https://github.com/hyperledger-labs/harmonia/blob/c0daddabc47dd991357c160795954b13db4aeec6/src/adhara/interop-service/crosschainInterop/api/app/swagger-output.json) separates settlement instructions from obligations and exposes operation lookup. See [[Blockchain-Interoperability]] for the inspected revision. Reuse the inquiry pattern, without assuming the prototype implements bank accounting.

**Recommendation.** Start with a conventional payment and add a passive mirror. Then compare a shared commitment record and separate-bank coordination using the same approval, FX, correspondent account and statement services. Introduce a spendable deposit representation only in a separate run. Otherwise a difference in funding or credit policy could be misattributed to blockchain.
