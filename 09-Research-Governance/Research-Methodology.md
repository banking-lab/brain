# Research methodology

Use [[Book-Review]] for financial boundaries and preservation of counterexamples. Use [[Message-Audit]] for evidence scope, issuer authority, release transitions and the updated verification record.

Before drafting, obtain an independent reading of primary evidence without showing the proposed model. Preserve the counterexamples and compare them against the draft using [[Specification-Verification]]. Test changes against prior cases before updating any review fingerprint.

For legal questions, declare [[Legal-Scope]] before synthesis. Match each jurisdiction and shared layer in [[Legal-Authorities]] and record separate conclusions, contrary readings and reopening evidence in [[Legal-Findings]]. Run `python3 -B scripts/research.py --legal G014` with the actual gap. Check the full applicable text, conflicts and contractual fit manually. The questions, sufficiency and work checks surface missing coverage. The legal and decision checks also block qualified conclusions. Independently challenge territory selection and issue completeness. With no Python, cross-check each issue against each jurisdiction and the shared law by hand.

After checking each legal issue apply [[Legal-Interpretation]]. Run `python3 -B scripts/research.py --interpret G014` with the actual gap. Challenge the combined application independently. Separate documentary gaps, legal risk and simulation design from release readiness.

Use this harness to take a banking question from evidence to a reviewable specification. These procedures implement the workflow in [AGENTS.md](../AGENTS.md). The acceptance criteria below are working conventions, not banking regulations. Research and review do not grant access or publication rights.

For technical questions use [research technology](../.agents/skills/research-technology/SKILL.md) and [[Observability-Research]]. Validate the mechanism, version, workload and trust boundary separately from banking authority. Use --controls and [[Draft-Review]] alongside the normal scope checks.

Before selecting public histories run `python3 -B scripts/research.py --interactions RULE` for the proposed scope. Follow [[History-Review]] to compare causal order, crash cuts, knowledge, identity and recovery.

## Start here

Start unresolved questions in [[Blocker-Register]]. Run the stages in [[Blocker-Resolution]] to decide whether to continue searching, compare implementations, design an experiment or seek qualified review. Classify before researching. Never assume missing evidence gives discretion.

Run --configuration for the gap. Compare [[Configuration-Review]] with [[Market-Comparison]] before suggesting a common rule or bank-specific behaviour.

Run `python3 -B scripts/research.py --expand G002` with the actual gap after comparing banks. Follow [[Research-Expansion]] and the expansion procedure in [[Blocker-Resolution]] before treating an unanswered comparison as sufficient.

When evidence remains silent, use [[Simulation-Review]] and run `python3 -B scripts/research.py --simulation G002` with the actual gap. Record which isolated comparisons can proceed and what must remain blocked.

Run --discover for the gap and use [[Discovery-Review]] to trace internal controls, investigate mechanisms and change assumptions. Independent challenge must cover the current framing.

Use [[Resolution-Questions]] and [[Counterexample-Checks]] to separate independently answerable parts and test alternative predictions. Follow the work loop in [[Blocker-Resolution]] for each in-scope question. Record the checks and alternative paths in [[Resolution-Attempts]]. Revisit old limits when the evidence changes.

Before proposing a policy or escalating a question, follow [[Decision-Research]]. Record each investigation in [[Evidence-Search]] and run `python3 -B scripts/research.py --decision G002` with the relevant gap ID. The command checks records offline. The researcher must inspect the primary evidence. Missing or contradictory evidence calls for further research. Document fixed obligations separately from remaining choices.

Use [[Draft-Review]] while writing. Run the first command below before indexing a new note. After indexing run the scoped review before requesting independent review. Omit its ID for the vault-wide report.

```sh
python3 -B scripts/research.py --draft 05-Specifications/Instant-Transfers.md
python3 -B scripts/research.py --review INS-07
```

Draft prompts are advisory. Indexed review returns 2 for outstanding draft blockers, 1 for structural errors and 0 when no automated blockers remain. It excludes attestations. Readiness includes both the draft checks and attestations.

From the repository root, run the offline checks with Python 3.9 or later. Only the standard library is required.

```sh
python3 scripts/check_vault.py
python3 scripts/research.py
python3 scripts/research.py --impact S051
python3 scripts/research.py --ready INS-07
python3 -B -m unittest discover -s scripts -p 'test_*.py'
git diff --check
```

The first command checks local links and instruction files. The second checks rules, source inventory, coverage and gaps. Use `--details` for direct flags by ID. Use `--as-of 2026-12-28` to reproduce the initial audit date. Without that option the local calendar date applies. The readiness example should return 2 while blocked. Structural errors return 1. Invalid command arguments return 2 with a usage message. Source review flags and drafts can coexist with a structurally valid vault.

## Work through a question

1. **Researcher** — [Research a domain](../.agents/skills/research-domain/SKILL.md). Locate the question in [[Research-Plan]], confirm settled scope in [[Decision-Log]] and find the owning note. Define the actors, direction, product, date and observable question. Reuse existing evidence first. Use [[Research-Template]] for a new investigation.
2. **Researcher** — [Verify sources](../.agents/skills/verify-sources/SKILL.md). Read the original issuer's document and relevant amendments. Record the exact edition, clause, date checked, jurisdiction, effective dates, exceptions and limits. Distinguish a law, scheme, technical field constraint, operator procedure, vendor claim and measured result. Add stable IDs to [[Source-Registry]]. Preserve divergent evidence and explain which applies. If access fails, record the limit and avoid unsupported conclusions.
   Before extracting a discretionary rule, compare all six evidence layers and resolve conflicts under [[Decision-Research]]. Without Python check each layer, source date, scope, two distinct bank examples and the proposed disposition manually.
3. **Business analyst** — [Extract rules](../.agents/skills/extract-business-rules/SKILL.md). Apply [[Specification-Standard]] and [[Business-Rule-Template]]. Link the source of each external obligation and give local choices their own rationale. Update [[Coverage-Matrix]]. Use [[Module-Template]] to define a module boundary.
4. **Architect** — [Analyze impact](../.agents/skills/analyze-impact/SKILL.md). Walk reverse dependencies and related prose, including roles, funding, clocks, evidence and failure recovery. Compare hypotheses with [[Architecture-Decision-Template]]. Only recommend a policy after [[Decision-Research]]. Preserve the owner’s existing decisions.
5. **Reviewer** — [Review the specification](../.agents/skills/review-specification/SKILL.md) and [analyze gaps](../.agents/skills/analyze-gaps/SKILL.md). Reconstruct expected behavior from primary evidence. Compare two possible implementations at equality, a unit either side, restart, simultaneous actions and loss of evidence. Test each claim against its exclusions. File conflicts, missing outcomes and resolution evidence in [[Knowledge-Gaps]]. Self-review can identify gaps. It cannot count as independent review.
6. **Knowledge maintainer** — [Assess readiness](../.agents/skills/assess-readiness/SKILL.md). Follow [[Definition-Of-Ready]], refresh [[START]] when project state changes, and report exactly what was checked. A human or an authorized agent can perform any role. Independent review needs a reviewer other than the author.

## Reassess independent progress

Use [[Readiness-Dimensions]] when an unresolved decision blocks handoff. Run --status for each affected end-to-end rule. Check the new boundary against an indexed public trigger, fixed obligations and the actual simulation design. Treat missing or contradictory evidence as inconclusive and record what remains outside the model. Run --ready separately.

## Example and manual fallback

For S051 inspect the citing notes, follow the instant rules to REC-02, and compare the restoration requirement with proposed inquiry and limit behavior in [[Payment-Rules]]. The impact list only follows declared edges. Search the vault for the source URL, aliases, topic and changed threshold as well. If one change affects a whole domain, inspect every affected rule before accepting an unchanged outcome.

Without Python, compare the first cells of rule tables to the matrix, follow source and dependency IDs in both directions, inspect dated evidence and open gaps, then check examples and the decision log. State that automated checks and revision matching were unavailable. Keep handoff blocked when any required check cannot be established.

Before indexing, draw the posting sequence from the governing procedure. At each boundary record the deciding actor, send time, receipt time, booked balance, availability and outstanding duty. Move one event across the clock, replay after a compensating entry and test two failures together. Trace operative prose to a numbered rule and its public evidence even where no cue fires. See [[Draft-Review]].
Before narrowing to one product, follow the comparison procedure in [[Draft-Review]]. Treat a missing peer mechanism as a lead even when the original rule has binding evidence. Compare each relevant architecture separately and preserve the governing authority of each.

For mixed corridors, map each actor and leg before selecting shared law. A bare layer applies to every listed jurisdiction. Write EU@BE,FR in [[Legal-Scope]] to require EU authority for BE and FR only. Explain exclusions, extraterritorial effects and role changes manually. Vary the endpoint while holding the intermediary fixed. Recheck domestic account restrictions even when the message stays local.
