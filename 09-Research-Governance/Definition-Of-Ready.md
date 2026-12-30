# Definition of ready

Assess a named rule with its full declared dependency set. A module needs every in-scope rule checked, plus a review of its boundaries and omitted use cases. No module automatically qualifies through an individual rule.

For scoped legal questions compare [[Legal-Opinions]] and [[Opinion-Challenges]] using [[Legal-Interpretation]]. Check the contract, alternative reading and qualified referral before relying on a research position. Required public case tags do not measure legal sufficiency or execution.

For modeled scopes check [[Specification-Verification]]. The release revision also covers the shared expectations, traces, review inventory and selected bindings. A missing path can block release despite complete aggregate tags.

## Before approval

An experimental comparison in [[Simulation-Review]] permits specification work within its recorded scope. It never satisfies an open gap, independent review, execution authorization or release approval.

For discretionary choices inspect the dated comparison required by [[Decision-Research]]. A documented choice leaves its gap open until resolved. A binding rule must be reflected in the specification rather than put to a preference vote.

- Identify the precise business scope, affected owners, disabled alternatives and source editions. Check evidence validity for that scope, including jurisdiction and effective date.
- Verify the coverage row, stated dependencies and any rules still in prose. Resolve mixed evidence and open gaps. Check exact ordering, accounting conservation, retries, failures, notices and missing-evidence behavior.
- Run `python3 -B scripts/research.py --controls SCT-20` with the proposed scope. Check operational coverage under [[Draft-Review]].
- Run the scoped check in [[Draft-Review]]. Inspect the prose it identifies and resolve missing prerequisites and case evidence.
- Trace the public examples and their asserted outcomes to each rule in the set. Record objections and resolution evidence. Only observed execution may be reported as a test result.
- Run the workflow in [[Research-Methodology]]. For example, `python3 scripts/research.py --ready INS-07` prints the included IDs, revision and blockers. Record independent review only when it occurred. Owner approval must be explicit and cover that exact set.
- Ask the owner only after every reader has returned a written result for the exact revisions that the question covers. List each reader with the commit, the revision and what that reader examined, also for parts that somebody else wrote. A pass of an earlier text does not count until its reader confirms the final one. If the text changes after the question, tell the owner what is new and ask again.

## Record an actual decision

In the dated [[Decision-Log]] entry identify the reviewer, owner decision, rationale, evidence and exact scope. After independent review or approval respectively, record the applicable line with the placeholders replaced. For a review follow **Record a review** in [[Blocker-Resolution]]. These lines illustrate the format only.

```text
- Independent review passed RULE_ID REVISION
- Owner approved RULE_ID REVISION
```

The revision printed by the command covers the rule and prerequisite rows, owning and public example notes and mapped source rows with their citing domain notes. A change to those inputs requires a new review and decision. Remove an active attestation on withdrawal by marking the historical line withdrawn and record the reason. Re-evaluate indirect changes to prose, business decisions and external evidence manually. The digest detects edits, not reviewer identity. The checker cannot authorize a handoff.

## Move on with a careful result

Where finished research found no clear legal answer, the owner may pick a careful lab result. [[Careful-Results]] holds the method, the table and the conditions. Run `python3 -B scripts/research.py --design RULE` with the actual ID. Exit 0 means that the set is reviewed, approved and complete apart from legal questions that such a result covers. It is good for design only. --ready still names the open question and the mark, and stays blocked. A design must show the mark wherever it uses the rule.

## Separate assessments

Run `python3 -B scripts/research.py --status RULE` for the dependency set before --ready. Follow [[Readiness-Dimensions]] to distinguish incomplete behavior, a conditional specification, a comparison design and unresolved legal application. Record controlled inputs, protected outcomes and evidence gaps separately. Keep release attestations independent.

## Release boundary

A blocked check produces a list of missing evidence and decisions. If records pass, independently confirm actual approval, exact content and outstanding gaps. Supply only the approved scope and public examples through an already authorized isolated workspace. A note may contain other drafts. Never export whole notes by default. No harness command publishes, changes permissions, copies builder material or creates private tests.
