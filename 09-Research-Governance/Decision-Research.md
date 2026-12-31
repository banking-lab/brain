# Research before a policy decision

For legal questions, declare [[Legal-Scope]] before synthesis. Match each jurisdiction and shared layer in [[Legal-Authorities]] and record separate conclusions, contrary readings and reopening evidence in [[Legal-Findings]]. Run `python3 -B scripts/research.py --legal G014` with the actual gap. Check the full applicable text, conflicts and contractual fit manually. The questions, sufficiency and work checks surface missing coverage. The legal and decision checks also block qualified conclusions. Independently challenge territory selection and issue completeness. With no Python, cross-check each issue against each jurisdiction and the shared law by hand.

| Gap | Route | Evidence revision | Binding constraints | Conflict analysis | Remaining uncertainty | Disposition or residual choice |
|---|---|---|---|---|---|---|
| G002 | research | - | Restore funds and respect user limits. | Successful usage and interbank reservation are different. | None of the nine banks compared in [[Market-Comparison]] documents the K001 second-order decision. K002 and K003 permissions do not answer it. | Compare the two fictional variants under [[Simulation-Review]]. Seek applicable authority before any live policy choice. |
| G014 | research | - | Prompt remedy where liable | User notice, trace and liability have distinct triggers. H007–H010 tested in [[Ordinary-Liability]] | Effect of missing proof before and after notice | Keep Q013 open. No policy recommendation. The owner chose a careful result for the lab, see [[Decision-Log]] |
| G003 | requirement | c9171aee8f355330a97a893efe343c4a9a6fa5ce2df1f4dda0ea91072d29d2ba | Reject or ask when data are missing, and hold money only while asking. Test a withdrawal at MA against the debit of the payer | A rule on immediate access could forbid any waiting. An answer: the rule on missing data is the special one | None for the number of days. The owner chose three working days, see [[Decision-Log]] | Apply the law and the choice, drafted in UNF-08 |
| G004 | research | - | Preserve original currency cap and separate compensation | Current trade value can differ from amount owed | Allocation, price and fees under actual mandates | The owner chose a careful result for the lab, see [[Decision-Log]]. The question of law stays open |
| G007 | research | - | Guard every sender and preserve withdrawal rights | An exclusive reservation does not fence a copied payment | Candidate behavior through restart unobserved | Keep active coordination unvalidated |

## When this applies

Before proposing a banking policy, ranking alternatives or asking the owner to choose, identify the open question in [[Knowledge-Gaps]]. This includes questions discovered in prose, even when an earlier draft already preferred an option. Keep a provisional example labelled as a hypothesis. Do not ask the owner to fill missing research. Direct owner instructions and historical decisions remain in [[Decision-Log]]. This procedure cannot confer approval.

Use one gap per decision with the actor, product, direction, jurisdiction, dates, exclusions and effect on money or access. Separate a fixed duty from any remaining discretion. For example, the duty to restore an account and the effect on a daily counter need separate evidence. The same process applies to any future proposal to recover funds after late success. The existing manual stop does not establish collection rights.

## Investigate in order

Use the additional **implementation** layer for software, published tests and bounded searches. It accepts context, excluded or searched. It cannot replace any of the six layers below, count as a bank or establish authority.

Use [[Evidence-Search]] to record actual work. Read issuer documents and applicable amendments. Distinguish mandatory rules, permitted options, interpretations and observed practice. One publication can have different effects for different actors.

1. **law** — applicable legislation, binding technical rules and national implementation. Verify jurisdiction, effective period, derogations and institutional scope.
2. **guidance** — official regulator interpretations, decisions and Q&A. Establish the authority of each answer and which question it actually resolves.
3. **scheme** — applicable rulebooks, implementation guides and clarifications. Check editions, participant roles and optional procedures.
4. **operator** — clearing or settlement procedures, service contracts and participant documentation. Distinguish a specific implementation from a scheme obligation.
5. **standard** — applicable industry standards and profiles. Distinguish field validity, identity and protocol behavior from customer policy.
6. **bank** — compare at least two distinct banks using their own public terms, procedures or developer documentation. Use one canonical institution name per bank and separate source IDs. Check comparability of product, jurisdiction, date and channel. A bank example cannot decide what is mandatory.
7. **Synthesis** — match actor, product, event, clock, boundary, geography and effective date across sources. Explain contrary evidence, authority and precedence. Record remaining uncertainty, including missing or inaccessible material. If two applicable sources disagree and the conflict cannot be resolved, keep researching.

Do not delay recording a clear obligation for a bank comparison. The comparison is required before discretionary advice. No benchmark overrides a binding duty. No need to contact institutions or obtain private materials.

## Evidence format

Use E followed by at least three digits. Key each row to an open gap. Use one state below and a single registered source ID where applicable. Record issuer, edition and exact locator, search or inspection date, applicability and a bounded finding. Link primary evidence through [[Source-Registry]] and keep the full claim in its domain note. The date for a cited row must match the actual source inspection. Use a dash for unknown fields only in unfinished work.

- **binding** means the cited provision settles this precise question. If it only constrains alternatives for a different question, describe that constraint as context here and separately trace the duty in [[Coverage-Matrix]].
- **option:K002** illustrates permission scoped to a related bank setting in [[Configuration-Review]]. Replace K002 with the relevant setting ID. Use a dedicated E entry per permission from an applicable authority. This cannot settle the primary question or authorize a sibling setting. See [[Market-Comparison]] for separate practice evidence.
- **discretion** identifies affirmative permission from an applicable authority for the exact alternatives. Record its limits. Bank practice and silence cannot establish permission.
- **context** records relevant evidence that leaves discretion. Bank comparisons use this state.
- **excluded** needs a verified citation establishing why the layer or provision is outside scope. Explain the exclusion. Do not infer exclusion from silence.
- **searched** records a negative search with date, named repository, actual terms, scope and limits. With no document use a dash for the source. Repeat after 90 days. A negative result alone cannot establish that a layer is inapplicable.
- **pending** and **unavailable** keep the question open. Record the next search or access limitation. When resolved, preserve prior observations in the research note and update the current evidence row.

Use primary sources directly. Imported, unavailable, superseded or overdue citations block a decision. When the same issuer appears under different names, normalize them before counting banks. Two URLs for one bank are one example.

## Assessment and command

Run `python3 -B scripts/research.py --decision G002` with the relevant gap ID. Every gap defaults to **research** even without assessment or search rows. Complete the table above with the applicable constraints, conflict analysis, uncertainty and disposition. For a genuine residual choice describe feasible options and consequences under the same assumptions. No preferred option until the check and manual review are complete.

- **research** or **conflict** keeps work with the researcher. An unresolved conflict cannot be turned into a preference.
- **requirement** directs the researcher to capture the obligation and its limits. Never ask the owner whether to obey it. File a different question for any residual choice.
- **choice** requires a complete comparison with no binding answer to the precise residual question. Explain why alternatives remain permissible and how uncertainty was bounded.

Use [[Blocker-Resolution]] for classification and independent challenge. For a choice, require policy class, explicit state, a discretion entry, implementation evidence, alternative predictions, a comparison plan and a current independent challenge. A completed plan alone cannot validate an empirical claim. These checks apply to new assessments. Preserve archived assessments under their original review conditions.

For requirement or choice, enter the proposed assessment first with a dash for revision. Review the evidence, then copy the printed revision into that cell and rerun. The revision covers the question, affected rules and dependencies, search results, source rows and assessment text. A changed revision requires renewed review. Do not mechanically refresh it.

Exit 0 is reserved for a documented choice that passes structural checks. Exit 2 means no owner escalation, including an established requirement. Exit 1 means a structural or file error. Read the actual disposition. A passing check does not prove source independence, completeness, legal accuracy or absence of conflicts. Before recommending anything, manually verify the seven steps above and give the owner only the remaining choice with citations, trade-offs, uncertainty and the reason for any recommendation. Without Python perform the same review manually and record that revision matching was unavailable.

All open gaps still block [[Definition-Of-Ready]]. On closure preserve the assessment and search history in a dated section of the owning research note, keep source IDs and rule dependencies indexed, and retire active rows together with the gap. Preserve any actual decision separately in [[Decision-Log]]. Do not erase an open question merely to pass a check.
