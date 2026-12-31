# Banking Lab

**For any agent** — read the [shared instructions](AGENTS.md) and [session handoff](START.md). The handoff includes a prompt for tools without automatic instruction discovery.

A fictional banking system for studying how coding agents build and operate software, and how independent checks catch mistakes. This repository holds research and specifications. The first implementation has yet to start.

Open this folder as a vault in Obsidian. Start with the [research plan](01-Research/Research-Plan.md) and the [decision log](07-Decisions/Decision-Log.md). The first worked example is a transfer whose confirmation arrives late.

| Question | Note |
|---|---|
| How do I run the research harness? | [Research methodology](09-Research-Governance/Research-Methodology.md) and [readiness checks](09-Research-Governance/Definition-Of-Ready.md) |
| What can continue when evidence is inconclusive? | [Blocker resolution](09-Research-Governance/Blocker-Resolution.md) and [current classifications](09-Research-Governance/Blocker-Register.md) |
| When should a question go to the owner? | [Decision research](09-Research-Governance/Decision-Research.md) and [search records](09-Research-Governance/Evidence-Search.md) |
| Who reviews a design, and against what? | [Design review](09-Research-Governance/Design-Review.md) with its seven roles, and the [design principles](04-Architecture/Design-Principles.md) |
| What needs review? | [Source registry](09-Research-Governance/Source-Registry.md), [rule coverage](09-Research-Governance/Coverage-Matrix.md) and [open gaps](09-Research-Governance/Knowledge-Gaps.md) |
| What does the vendor deliver and which journeys are missing? | [Product coverage](03-Product-Requirements/Product-Coverage.md) and [milestones](08-Roadmap/Roadmap.md) |
| What are we trying to learn? | [Vision](00-Vision/Vision.md) |
| What should we investigate before building? | [Research plan](01-Research/Research-Plan.md) |
| Where are the technical controls? | [[Observability-Research]], [[Operational-Evidence]] and [[Agent-Evaluation]] |
| Where are the business specifications? | [Business specifications and review scenarios](05-Specifications/Business-Specifications.md) |
| How are routes and thresholds evaluated? | [Payment entry](05-Specifications/Payment-Entry.md) and [payment rules](05-Specifications/Payment-Rules.md) |
| How did banks reuse existing infrastructure? | [Research findings](01-Research/Bank-Infrastructure-Reuse.md) and [adapter contract](04-Architecture/Bank-Adapter-Contract.md) |
| How would we test blockchain coordination? | [Coordination](05-Specifications/Ledger-Coordination.md), [tokenised deposits](05-Specifications/Tokenised-Deposits.md) and [public trials](05-Specifications/Ledger-Trials.md) |
| Where do blockchains fit into bank payments? | [Published bank experiments](01-Research/Blockchain-Interoperability.md) and [proposed backend integration](04-Architecture/Ledger-Integration.md) |
| How can the three banks exchange money? | [Payment mesh](05-Specifications/Payment-Mesh.md) |
| How do ordinary and instant euro payments differ? | [European credit transfers](01-Research/European-Credit-Transfers.md) |
| What do ISO 20022 messages prove? | [Payment messages](02-Domain-Knowledge/Payment-Messages.md) |
| How does France connect Belgium and Morocco? | [Correspondent payments](01-Research/Correspondent-Payments.md) |
| What do the payment terms mean? | [Payment concepts](02-Domain-Knowledge/Payment-Concepts.md) |
| What must the product do? | [Product scope](03-Product-Requirements/Product-Scope.md) |
| What do banks share? | [System boundaries](04-Architecture/System-Boundaries.md) |
| How is the first release built, and how is it judged? | [Design choices](04-Architecture/First-Release-Design-Choices.md) with the notes that they name at the end, and the [judge](06-Evaluation-Strategy/First-Release-Judge.md) with its proposed [list of checks](06-Evaluation-Strategy/First-Release-Checks.md). [Start of building](08-Roadmap/First-Build.md) says what may be built and [Trial package](08-Roadmap/Trial-Package.md) is the work order of the small trial |
| What is the new version of the design, with Rust, an SDK and a command line? | [Platform architecture](04-Architecture/Platform-Architecture.md), the [API contract](04-Architecture/API-Contract.md) with its files, and [what changes for the owner](04-Architecture/Platform-Changes.md). A proposal |
| What happens when a payment times out? | [Delayed confirmation](05-Specifications/Delayed-Confirmation.md) |
| How can we verify a result? | [Independent judge](06-Evaluation-Strategy/Independent-Judge.md) |
| What has been decided? | [Decision log](07-Decisions/Decision-Log.md) |
| What is left for the owner to choose? | [Owner choices](07-Decisions/Owner-Choices.md) |
| Which legal questions are open? | [Open legal questions](07-Decisions/Open-Legal-Questions.md) |
| What does each person see and do in the first release, and what must the software do? | [Behaviour of the first release](03-Product-Requirements/First-Release-Behaviour.md), with its [screens](03-Product-Requirements/First-Release-Screens.md), [parts](03-Product-Requirements/First-Release-Parts.md) and [supplement](03-Product-Requirements/First-Release-Supplement.md) |
| What exactly do the contracts, notices, letters and screens of the first release say? | [Contracts](03-Product-Requirements/First-Release-Contracts.md), [notices](03-Product-Requirements/First-Release-Notices.md) and [agreements between the banks and the service](03-Product-Requirements/First-Release-Agreements.md) |
| What does the first release need? | [First release](08-Roadmap/First-Release.md), [first run values](08-Roadmap/First-Run-Values.md), the [plan of the first runs](08-Roadmap/First-Run-Plan.md) and the [list of case runs](08-Roadmap/First-Case-Runs.md). [Second release](08-Roadmap/Second-Release.md) proposes what could come next |
| What comes next? | [Roadmap](08-Roadmap/Roadmap.md) |
| What is done, moving or waiting? | [Milestones](https://github.com/banking-lab/brain/milestones), [open issues](https://github.com/banking-lab/brain/issues) and [pull requests](https://github.com/banking-lab/brain/pulls) on GitHub. Only an issue with the label `work queue` is a task |

## Research workflow

Use [harness improvement](09-Research-Governance/Harness-Improvement.md) to challenge the method before a new audit. Run `python3 -B scripts/shift_left.py next` for the next eligible task. For repeated rule lookups use `python3 -B scripts/shift_left.py assess ACC-01`. The release checks always use the underlying notes.
