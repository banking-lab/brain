# Roadmap

Proposed sequence

1. Check candidate ledger capabilities against [[Bank-Adapter-Contract]] and [[Ledger-Trials]] before finalizing backend boundaries. Review [[Business-Specifications]] against [[Payment-Mesh]] and agree on the ordinary transfer rules, funding limits and evidence before builder access. Complete the banking simulator comparison in [[Research-Plan]]. Decide which components to reuse.
2. Resolve the open questions in [[Delayed-Confirmation]]. Agree on transaction history and settlement evidence before building.
3. Specify a correct execution and two faulty controls. Verify the judge can tell them apart.
4. Build one transfer between BE and FR, then add MA and exercise both directions through FR as approved in [[Decision-Log]]. Repeat it from a clean state.
5. Run one operator task with a real agent. Preserve the evidence needed to reproduce the verdict.
6. Add further interfaces, payment flows and evaluation frameworks as experiments justify them.

## Proposed milestones and exit criteria

Use [[Product-Coverage]] to propose the smallest useful release. Start with two independent installations and the ordinary BE to FR payment, including a lost confirmation and a cross-bank access denial. The owner decided on 30 December 2026 to design this release first. [[First-Release]] lists the rules that it needs and how to count the approved ones. [[First-Payment]] proposes the limits of this release: the confirmation is lost but the service can answer before the end of the next business day. A run without proof by then is recorded and its remedy judged inconclusive while G014 is open. If a restriction under G015 meets the payment, the banks keep every duty and clock, and the open part goes to REVIEW without a verdict. Add daily service, then instant and correspondent routes. This is a proposed order of product releases. The numbered steps above remain the proposed order of the first experiment. The two orders meet in the first release: steps 3 and 5 are its controls and its operator task, see **What it is meant to show** in [[First-Release]], and the first half of step 4 is its payment from BE to FR. Whether daily service comes before the correspondent routes is open. [[Second-Release]] compares them and recommends to start with the first part of daily service, the disputes after a payment, and then to take a short release with instant payments. Include operational prerequisites in the milestone that needs them. Evaluate optional integrations separately.

- **Business scope to technical design.** Name the included actors, installations, journeys and exclusions. Trace each included outcome to requirements, evidence and public cases. Account for every unresolved dependency and owner choice that can change the contract. Obtain independent challenge. If a material choice remains open, explore alternatives but leave the contract provisional.
- **Design to implementation.** Architecture, interface and data contracts, UX and judge design can progress together once the business outcomes are explicit. Reconcile them against the same examples, including configuration errors and recovery. Apply [[Definition-Of-Ready]] and obtain explicit handoff authority for the exact scope before building. A repository merge grants none.
- **Implementation to evaluation.** Future implementation repositories own source, packaging, migrations and executable tests. Brain retains the decisions, design rationale, proposed contracts and acceptance criteria. Plan integration checks and the faulty controls above before coding. Verify from a clean state and preserve independent observations before assessing operator or agent performance. Private evaluation material stays outside public repositories.

## Proposed stages of the first release

The milestones on GitHub show these stages. The owner asked for milestones on 30 December 2026 and has not approved these stages or conditions as a whole. On 31 December 2026 the owner took the first and the second stage as done, see [[Decision-Log]]. Building is not one of them, because the code belongs in another repository. A full progress bar only means that all known tasks are closed. [[Harness-Improvement]] says how tasks become issues.

| Stage | What it holds | Done when |
|---|---|---|
| First release 1: rules approved | The business rules that two banks need for one ordinary euro payment from BE to FR | The owner has approved every rule that the release needs in full, and an approved rule says how it stops safely at the events that it only recognises |
| First release 2: functional specification | What each person sees and does, and what each part of the system must do, traced to the approved rules and their public cases | The owner accepts it, and no open choice could still change it |
| First release 3: technical design | Architecture, interfaces, data and the design of the independent judge, checked against the same cases, including the faulty controls | [[Definition-Of-Ready]] is met and the owner allows building for this exact scope |

Work on a later stage can start before the one before it is done, as long as it stays provisional.
