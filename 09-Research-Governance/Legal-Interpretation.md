# Legal interpretation and risk review

Research method · 29 December 2026. The previous checks could identify missing law and contrary evidence for each issue. They could not show whether an independent reviewer had tested the application of those provisions together. This step reuses the authority records, findings, hypotheses, counterexamples and simulation boundaries. It adds a reasoned application and a separate challenge. It confers no banking, legal or release approval.

## Why this method

- [S232, CJEU, Consorzio Italian Management, C-561/19, 6 October 2021](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A62019CJ0561), paragraphs 40–49. Check language differences, autonomous terms, context, purpose, development and genuinely plausible alternatives. The case concerns the referral duty of a court of last instance. We borrow interpretive questions only. A researcher cannot apply a court’s referral exemption to close a gap.
- [S233, Basel Committee, IAC20, Compliance functions](https://www.bis.org/committees/bcbs/basel-consolidated-guidelines/module/iac/20), paragraphs 20.27–20.36, rolling text inspected 29 December 2026. Qualified staff, clear responsibilities, advice, risk identification, monitoring and reporting inform the division of work. This supervisory guidance allows different organisational arrangements. It neither mandates our five skills nor resolves a payment dispute.
- [S234, Directive 93/13/EEC, consolidation of 28 May 2022](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A01993L0013-20220528), Articles 1, 3–6. Check scope and exceptions, individual negotiation, imbalance, the surrounding transaction, clarity and effects of unfairness. Check national implementation and relevant decisions before drawing any conclusion about a particular agreement. Published terms alone cannot establish enforceability.

## Run the review

1. [Research law](../.agents/skills/research-law/SKILL.md). Follow [[Blocker-Resolution]]. Apply this check to both legal and regulatory questions, including directly binding rules. A binding answer needs no experiment. Establish applicable dates, layers and factual exceptions with [[Legal-Scope]], [[Legal-Authorities]] and [[Legal-Findings]]. Recover missing primary evidence before repeating commentary searches.
2. [Interpret law](../.agents/skills/interpret-law/SKILL.md). Start from [[Resolution-Questions]]. For each legal question and each local jurisdiction list every issue once in [[Legal-Opinions]]. These names join to the specific legal findings and their evidence. Compare rival readings on identical facts using [[Competing-Hypotheses]] and [[Counterexample-Checks]]. Distinguish what was known at decision time from later proof.
3. [Review contracts](../.agents/skills/review-contracts/SKILL.md). Test the operative clause and its limits against mandatory law, channel, accepted edition and actual disclosure. Repeat without the clause. For a recovery test the existence of a debt, enforceability, permitted collection route and any prior credit separately.
4. [Challenge the opinion](../.agents/skills/challenge-legal-opinion/SKILL.md). Run `python3 -B scripts/research.py --interpret G014` with the actual gap. Give the reviewer the facts and authorities first. Require opposing arguments from operations, consumer protection, compliance and dispute perspectives. Reconcile the postings and practical access. Record the strongest objection and response for that revision in [[Opinion-Challenges]], as **Record a review** in [[Blocker-Resolution]] says. Use a separate reviewer from the author. Confirm identity, independence and competence manually. An automated reviewer can challenge reasoning. Only a suitably qualified human can provide professional advice. Keep confidential instructions and privileged opinions out of the vault.
5. [Assess legal risk](../.agents/skills/assess-legal-risk/SKILL.md). Describe adverse outcomes for both sides, controls that remain fixed, evidence needed to resolve them and work that can proceed. Run --legal, --interpret, --decision and --work for the gap, then --ready for the affected rule. Use [[Definition-Of-Ready]]. A qualified answer must be checked against scope and authority and recorded through the existing evidence process. It cannot silently change an owner decision.

## Classification and stopping

Use the narrowest answer warranted for each question in each country. If issues need different decisions, split the parent question. Preserve established duties in the individual findings even when their application remains disputed.

| Research position | Minimum basis |
|---|---|
| mandatory or prohibited | Supported parent and findings, applicable direct binding authority for each issue and manual review of whether it requires or forbids the action |
| permitted-discretion | Applicable direct discretion for the exact decision and actor, followed by [[Configuration-Review]] |
| contract-dependent | Identify the operative term and outstanding scope or enforceability question |
| reasoned | A preferred inference with a credible counterargument and discriminating test |
| qualified-review | Material interpretation requires a qualified answer on the stated facts |
| evidence-unavailable | Identify the missing authority or fact and the route to recover it |

The last four remain open. When more than one limit applies, record the first unmet dependency and preserve the remaining questions in the referral. Experimental isolation is a separate design axis from [[Simulation-Review]]. It cannot change a legal classification. The public case count measures required tags only. Check actual scenarios, observation records, review and authorisation separately. A documented observation may settle a behavior question while permission remains unresolved.

A successful --interpret requires complete current legal checks, matching direct evidence and a recorded independent challenge. Exit 2 means unresolved work, including a reasoned opinion. The revision binds evidence and affected drafts, questions, opinion rows and the simulation assessment. Checks cannot decide the meaning of a provision, validate a signature or prove professional qualification. Without Python compare the same inputs manually and re-challenge changes. Do not reuse an old review on changed evidence.

Stop repeating general searches when only a specific missing publication, governing agreement, matching adjudication or qualified application could distinguish the readings. Reopen on changed facts, source editions, contrary decisions or an identified lead. Repeated disagreement alone does not justify more tooling.

## Current disposition

- **G002**. Compare only the unresolved contribution to the daily maximum under the existing [[Decision-Log]] design authority. Preserve immediate restoration. Test actual access independently from counter usage. A new cash restriction has a separate legal question. No live default or experiment execution.
- **G014**. Preserve the proof burden, trace request and prompt remedy when liable. Compare late evidence with actual late credit and non-execution. Keep the legally determined remedy as an input. No selectable legal trigger or automatic collection. See [[Ordinary-Liability]].
- **Both**. Confirm officially the finding in [[Belgian-Update-Check]] that no relevant Belgian change followed 4 August 2026. Obtain a scoped interpretation of the remaining country questions in [[Legal-Opinions]] before any legal conclusion. The French evidence does not fill Belgian coverage. The G003 eligibility audit can proceed independently.
