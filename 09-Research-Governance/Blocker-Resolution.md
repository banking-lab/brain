# Blocker resolution

For legal questions, declare [[Legal-Scope]] before synthesis. Match each jurisdiction and shared layer in [[Legal-Authorities]] and record separate conclusions, contrary readings and reopening evidence in [[Legal-Findings]]. Run `python3 -B scripts/research.py --legal G014` with the actual gap. Check the full applicable text, conflicts and contractual fit manually. The questions, sufficiency and work checks surface missing coverage. The legal and decision checks also block qualified conclusions. Independently challenge territory selection and issue completeness. With no Python, cross-check each issue against each jurisdiction and the shared law by hand.

Use this workflow when a specification depends on an unanswered question. A report identifies the next step and records what may continue. It cannot close a gap, declare compliance, authorize an experiment, approve a policy or release builder material.

## Run the checks

From the vault root, replace G002 with an open ID in [[Knowledge-Gaps]].

```sh
python3 -B scripts/research.py --classify G002
python3 -B scripts/research.py --discover G002
python3 -B scripts/research.py --configuration G002
python3 -B scripts/research.py --expand G002
python3 -B scripts/research.py --simulation G002
python3 -B scripts/research.py --sufficiency G002
python3 -B scripts/research.py --implementations G002
python3 -B scripts/research.py --hypotheses G002
python3 -B scripts/research.py --experiments G002
python3 -B scripts/research.py --questions G002
python3 -B scripts/research.py --work G002
python3 -B scripts/research.py --resolve G002
python3 -B scripts/research.py --interpret G002
python3 -B scripts/research.py --decision G002
```

For legal questions run [[Legal-Interpretation]] before escalation. Distinguish the independent challenge of the problem from the challenge of the resulting opinion. Record both separately.

When the primary question remains silent, complete [[Simulation-Review]] before escalation. The work and resolution checks require an explicit assessment. Preserve unresolved authority even when a fictional comparison is possible.

Each command checks one stage. Zero means that stage has a usable record. Two means work remains or an argument is invalid. One means a structural or file error. A successful experiment report can describe an unexecuted plan. Check the state and method. The separate decision command returns zero only for a documented discretionary choice after challenge. The open gap still blocks affected rules. Documented permission to propose a policy never establishes an empirical result, even when a comparison is planned.

## Continue until the accessible work is done

For a resolution task, run --work after classification and after each round of evidence changes. Act on every accessible branch within the request in the same turn. A failed lookup calls for a safe alternative such as an issuer archive, a versioned source tree or a published integration test. Complete independent work while another branch waits. Respect requests limited to tooling or analysis. The offline checker lists work. The researcher must perform it and look for leads the checker cannot infer.

1. Complete documentary coverage. Where sources are silent or empirical proof is still needed, investigate sandbox controls, public source and integration tests independently. Record a bounded negative search as a study with its method, exact search scope and dated E entry. Do not invent a target. Check each candidate against the actual fault and observable result. A binding answer or sufficient independent observations can end the corresponding search. A gap of the class `legal` with a recorded DEFER in [[Simulation-Review]], no question of the kind `behavior`, no study and no plan is not asked for these searches or for an experiment, because no program shows what the law says. The reason for the DEFER must say so.
2. Append an A ID of at least three digits in [[Resolution-Attempts]] for each investigate or qualified question, outstanding external study and applicable planned or inconclusive experiment. Use the Q, I or X ID, ISO date, action, result, fallback, same-gap E IDs including evidence for the question or study, and a concrete reopening condition. Use available for a usable lead and failed for a failed attempt. Both require continued work. Use limited for a question, study or inconclusive run only after checking alternatives and recording the remaining limit. Use authorization only for a planned run after verifying the actual permission boundary. A proposed comparison for an expressly discretionary policy can remain a design during policy review.
3. Use the printed work revision after reviewing the evidence. The last chronological entry per target controls. Preserve prior rows. Reassess after 90 days, earlier source expiry, new evidence or changed scope. Plans also depend on the full protocol and on each entry of the decision log that names the gap, its questions, plans, studies or explanations, or speaks of an experiment, a trial, a pilot, a simulator, a simulation, a sandbox, a test run, a dry run, a test bed, a prototype or a proof of concept, or writes a gap as “gap 2”. Changes there conservatively reopen checks across affected plans. Lines that approve a rule, pass a review or pick a result do not count. Words such as “stops every run” or “permits a run” count too. The word run alone does not, because every approval says that it permits no run. So an entry that permits, limits or stops a run in other words must name the gap or the plan. Verify the content before recording a new revision. Never refresh a digest alone. The independent challenge also covers the latest attempts. This step and the renewals below are the researcher's own work only for attempts. A challenge comes from the reviewer, see **Record a review**.
   - Stale is a normal state for a gap nobody is working on. A stale or objected challenge blocks conclusions about that gap and nothing else. Working on a gap means researching, answering or closing its question. A change elsewhere that makes the gap stale does not count. Renew when the gap is next worked on or escalated, not after each merge. If other open pull requests touch it, let them merge or close first where that is near. When your own work covers the gap, renew it in your own pull request before handoff.
   - Run `python3 -B scripts/shift_left.py changes G014` with the actual gap to list what moved since its challenge and its attempts, and the first objection `--work` raises to the challenge. Expired sources and other tasks appear only in `--work`. It explains the stale flag and cannot clear it. After a change to how a revision is computed it says *Inconclusive* until the gap is renewed. The last such change came with the entry on [decisions about something else](Harness-Findings.md). For a record from before it, run the command in a checkout of `495aec8d`. For G002 that does not help, so review it in full. Follow the printed diff and decide whether each change alters the answer. A renewal needs new reasoning, even if it only names what was compared and why nothing changes. The delivery check refuses a recorded row that has a new revision with the same reasoning and names attempts that repeat an earlier text. It compares with main, so it cannot see a revision copied again later on the same branch.
   - The revision stays broad on purpose. Leaving out prerequisites, the prose around rules, related passages or notes citing the same source each missed a real change in this vault. See [[Harness-Findings]]. It leaves out the line numbers of related passages, so a passage under a new heading does not count as a change, and the lines of the decision log that approve a rule, pass a review or pick a result.
4. Exit 2 from --work means continue the listed work or obtain the outstanding independent review. Exit 0 requires both an empty indexed investigation queue and a current challenge. Inspect --resolve, verify recorded limits manually and check for new leads, review objections or permissions before stopping. State the precise remaining question, who can answer it, the evidence needed and what may proceed. Never ask for a policy choice to fill an evidence gap. Without Python walk each branch and record the same checks manually.

A current limited attempt for a behavior question can move that search to the dependency list. A missing, expired or mismatched revision reopens work. The empirical evidence requirement still applies. A primary implementation capability may use DEFER with no variants. Never offer it as a selectable setting.

## 1. Classify before searching

Use [classify uncertainty](../.agents/skills/classify-uncertainty/SKILL.md). Add a row in [[Blocker-Register]] for each new gap. Record one class and separate questions when the proof would differ. Every rule that depends on a named rule waits too. If only a part of the rule is open, separate it so that the settled part keeps a rule that no gap names. If others depend on a rule whose text must stay, write a new rule with the settled part and point them to it.

| Class | Decisive evidence |
|---|---|
| regulation | Binding law with jurisdiction, applicability and effective period |
| scheme | Applicable participant rule and any exceptions |
| convention | Multiple comparable independent implementations, with differences explained |
| behavior | A reproducible observation under the actual triggering condition |
| policy | Evidence of discretion for the precise question, options and owner decision |
| legal | A qualified interpretation or authoritative clarification of unresolved legal scope |

List affected work as space-separated values. Use research for a conclusion, specification for a deterministic rule, implementation for building that behavior, validation for judging correctness and compliance for claiming conformity. State what else can proceed and what would change the assessment. No entry means unclassified. Existing conservative handoff checks remain in force.

### Discover overlooked controls before concluding

Use --discover for each classified gap. For questions without a binding answer, complete [[Discovery-Review]]. A binding obligation can be applied directly. Separate any remaining uncertainty.

1. **Internal retrieval.** Follow affected rules and their transitive prerequisites. The scanner also matches terms from the question and scope across the vault and decision log. It shows up to three passage previews per topic and the names of all matching notes. Read relevant sections in full, including the owner, lifecycle and decision history. Record at least one assessed internal finding.
2. **Banking mechanisms.** Check every surfaced topic. The vocabulary is a starting point. Inspect uncategorized matches and look for synonyms, other products and controls from adjacent modules. Add topics even if the scanner missed them. Compare actors, trigger, resources, finality and failure modes against external sources. Explain mismatches. An internal draft alone cannot establish industry practice.
3. **Alternative framings.** Test at least two distinct assumptions. Vary identity, amount, ordering, knowledge at the decision, actor or lifecycle. Give a falsifier or a narrower condition for each. Turn unresolved leads into investigate rows and continue work.
4. **Independent resolution challenge.** A different reviewer reconstructs the question independently, searches for a missing mechanism and tests a recorded reframe. In [[Independent-Challenges]] include the assessed reframe D ID in the strongest objection and cite the response evidence. Use the current challenge revision after all attempts. No author's self-assessment counts. Pending, objected, generic or stale review blocks an exhaustion claim. A review cannot settle an unresolved legal question.

Use D followed by three or more digits, a gap, stage (internal, mechanism or reframe), topic, exact note name without extension, a verbatim fragment of one line, same-gap E IDs, assumption, finding or next action, and assessed, excluded or investigate. For a suggested mechanism use its topic as printed and cite a line containing the control. Use excluded only with a reason. The scanner checks links, coverage and revisions. It cannot verify reasoning, independence or complete discovery. Matched passages and discovery records affect the work revision. Archive rows with the gap. Without Python follow the links and search the vault manually, then apply the same four checks.

### Check who controls each setting

Run --configuration on each gap. In [[Configuration-Review]] use K plus at least three digits and one primary row for the precise unresolved behaviour. Use related rows for separate decisions. Include each legal and policy Q ID in its scope. Record the actor, boundary, same-gap evidence, alternatives, observable test, forbidden effect and missing evidence. Compare variants with identical inputs and change one configuration at a time. Identify applicable version, effective time and jurisdiction before proposing any profile.

| Class | Test |
|---|---|
| regulation | Identify the legal requirement and affected actor. |
| scheme | Identify the participant obligation and applicable edition. |
| bank | Cite affirmative permission for the bank to select between at least two distinct alternatives separated by a slash. |
| customer | Identify the user's choice and the bank's duty to honour it. |
| contract | Locate applicable terms and jurisdiction. Check enforceability separately. |
| implementation | Describe a product mechanism with version and limits. |
| unresolved | Keep the decision open. A qualified question stays here until the assessment changes. |

For the primary bank choice require discretion in [[Evidence-Search]]. For related bank choices use a dedicated option:K entry with the exact setting ID. Check the provision manually. The checker verifies linkage and source type. It cannot decide that a clause legally permits a behaviour. Neither customer choices nor technical switches create bank discretion.

Use M plus at least three digits for each [[Market-Comparison]] row. Link one E entry to one K ID in the same gap. Check jurisdiction, product, channel and trigger against the specific decision. Use same, different or unclear for product and trigger. Use documented, silent, conflict or investigate for the outcome. State what was actually disclosed and the remaining limit. Follow open leads and resolve conflicts before stopping. Record every bank context entry against the primary question, even when the comparison fails. Investigate two distinct banks for the primary setting and for each related bank option. Repeated publications from one institution count once. Operator analogies do not count as banks.

Only the same product, same trigger and documented outcome count as a direct match. Never combine fragments from different banks to imply a direct answer. A zero count leaves practice unestablished. It neither defeats an express permission nor supplies one. Check disclosure and comparability manually. Without Python match rows, institutions, dates and coverage by hand. Changes reopen attempts and independent review. Archive both tables with the gap.

Exit 2 from --configuration can mean either missing checks or unresolved primary authority. Use --work for unfinished research and --resolve for the remaining dependency. An unresolved classification can be fully researched while remaining unavailable for configuration. No report approves a profile.

## 2. Stop or redirect documentary work

Use [assess evidence sufficiency](../.agents/skills/assess-evidence-sufficiency/SKILL.md) with [[Evidence-Search]] and [[Decision-Research]]. Set the evidence state only after reading the material.

| State | Next action |
|---|---|
| unsearched | Define the actor, scope and target outcome. Start the six-layer search. |
| incomplete | Fill the missing layer or refresh stale evidence. |
| inaccessible | Seek another primary path and document any remaining access limit. |
| conflict | Compare authority, actors, dates, products and exceptions. Route unresolved legal disagreement to qualified review. |
| silent | After the bounded comparison, pause repeating the same searches. Identify an observation or new authority that could distinguish alternatives. |
| explicit | Cite affirmative discretion in an applicable provision. Compare alternatives within that scope. |
| binding | Apply the requirement within scope. Keep residual policy choices separate. |

A negative search is bounded by its terms and date. Silence cannot become permission. An unavailable material source or unresolved disagreement prevents a clean stopping assessment. Review dates still apply. A directly applicable duty can be captured immediately. A bank comparison cannot override it.

## 3. Compare implementations and alternatives

Use [research implementations](../.agents/skills/research-implementations/SKILL.md) and [challenge hypotheses](../.agents/skills/challenge-hypotheses/SKILL.md). In [[Implementation-Evidence]] and [[Competing-Hypotheses]] use permanent I and H IDs with at least three digits. Reference one or more space-separated E IDs from the same gap. Cite issuer documentation, published test results or a versioned implementation. Describe controls, access conditions and missing capability. Use sandbox, reference, open-source, integration-test, support, controlled or simulation as the method. Reference material and self-authored models do not constitute independent observations.

Compare at least two genuinely distinct predictions on the same inputs when a choice or disputed behavior remains. Record supporting and opposing evidence, legal limits, costs, side effects, counterexamples and falsifiers. Label analogies. Avoid inventing alternatives for an established obligation.

### Separate conclusions and challenge each prediction

Run --questions for each gap. For documentary silence, record at least two distinct questions in [[Resolution-Questions]]. Use Q plus at least three digits, the parent gap and same-gap E references. Choose legal, regulation, scheme, operational, financial, policy or behavior. Separate what can proceed from the unresolved decision. Record the observable result, prohibited effect, missing evidence and next action.

- **investigate** adds the next action to --work.
- **supported** needs direct support for this precise claim. For a legal, regulatory or scheme conclusion cite binding or discretionary authority. Split out any separate fixed duty when the parent is silent.
- **conditional** describes a prediction under named assumptions. It grants no authority.
- **qualified** records a legal question for a qualified reviewer. Specify jurisdiction, actor, facts, conflicting consequences and the requested authority. A silent legal gap needs this question linked to law and a separate supported or conditional outcome.

Assign each implementation E entry to a non-simulation study, even for excluded paths. For silent gaps account for each remaining context, binding or discretion entry in a question or external study. Compare relevant analogies from other schemes and record why the actor, trigger and outcome transfer or differ. Check cited passages manually. Coverage alone cannot establish sufficiency. Address every objected challenge and obtain independent reassessment. A refreshed attempt cannot clear an objection.

For each plan under documentary silence, use C plus at least three digits in [[Counterexample-Checks]]. Link the same gap, Q, X and one H from that plan. Use identical case and invariant text for every alternative in a comparison. Try opposing late outcomes from identical histories. Record the predicted effect and what it would disprove or leave unknown. Every case must cover all alternatives in the plan. Keep these deductions separate from run records.

Changes to scoped questions, checks and shared scenario prose invalidate affected attempts and challenges. Preserve both tables on archival. Without Python match every reference, check the full hypothesis list per case and trace outstanding objections manually. A successful --questions only checks this analysis stage. Use --work and --resolve for the remaining checks.

## 4. Design and record experiments

Use [design experiment](../.agents/skills/design-experiment/SKILL.md). In [[Experiment-Plans]] use X plus at least three digits. List the H IDs and one I ID from that gap. Include controls, initial state, exact fault, timing and observable evidence, forbidden effects and reasons for an inconclusive result. Compare every option. Use planned with dashes in both result fields until work occurs. Keep plans separate from completed runs using distinct IDs.

For observed or inconclusive runs enter the actual ISO date and a wikilink to a dedicated public domain note with build, authorization scope, inputs, evidence, timestamps, deviations and limitations. Use the exact [[Experiment-Run-Template]] table for each X ID. A demonstrated failure is an observation. Record inconclusive if the target fault or required evidence is unavailable. Never report a planned run as a result. The checker accepts independent observations only from sandbox, integration-test or controlled methods. Verify actual independence and scope manually. Each external study must identify one bank or operator through context evidence. Use separate studies for separate institutions. A convention needs replication at two or more independent institutions per alternative. Never use a lab simulation to prove another bank's behavior.

The commands are offline. Use fictional data in an authorized isolated environment only. Do not contact banks, create accounts, access private cases or transact as part of this workflow. An experimental variant requires a separate owner decision on its scope, permitted effects and boundaries. Never promote a hypothesis to a default because its simulator behaved as programmed.

## 5. Challenge and route the result

Use [resolve blocker](../.agents/skills/resolve-blocker/SKILL.md). Run --resolve before recording a challenge. A different reviewer should reconstruct the strongest counterexample and record actual objections and responses in [[Independent-Challenges]]. Use the revision that the reviewer reported, ISO date and passed or objected. The revision includes the decision evidence, classification, hypotheses, studies, the experiment plan note including protocols, and linked run evidence. Changing that note can require another challenge for every gap using it. A name comparison or digest cannot establish reviewer independence. A challenge is distinct from the separate review and decision in [[Definition-Of-Ready]].

| Finding | Route and boundary |
|---|---|
| Applicable binding answer | Specify the obligation. No preference vote. |
| Evidence supports a real choice | Check --decision, then present the bounded choice and trade-offs for explicit approval. |
| Documented silence | Design a comparison. Withhold a policy recommendation and any live use. |
| Reproduced behavior | Describe only the observed implementation and conditions. Do not infer legal permission. |
| Unresolved legal question | Retain the restriction, identify qualified review needs and continue independent work. If the search is finished, offer careful results to the owner under [[Careful-Results]]. The question stays open. |

Archive active rows, challenges and evidence together on closure following [[Decision-Research]]. Preserve their IDs. Without Python compare all tables manually, verify same-gap links and dates, check each alternative and original observation, and record that revision matching was unavailable. Do not declare a challenge current from a prior digest.

### Record a review

This applies to every challenge, challenge of an opinion and review of a rule set. The author can print a revision at any time, so a printed revision does not show that anybody read the text.

1. Commit the text and give the reviewer that commit.
2. The reviewer returns the commit read, the revision printed there, the result and every objection.
3. Only then the author writes the record, from that report and in a later commit. Name the commit and the pull request beside the result, because a merge to main keeps only the pull request. Keep each objection, also one that has been answered. Until the report is there, write no result, not even as a draft. The handoff can say that the review is pending.
4. If the text changes afterwards, also through a merge, the reviewer reads the new commit and says whether the result still holds. If it does, the author records the new commit and its revision: in place of the row in [[Independent-Challenges]], as a new row in [[Opinion-Challenges]], and as a new line in [[Decision-Log]] with the old one marked as withdrawn. If it does not, start again at step 1. If nobody has asked the reviewer, the old record stays as it is and is stale.

The delivery check refuses a new record, or a new owner approval, whose revision no commit without that record gives. If a commit could not be compared, it only warns. It cannot see whether a reviewer read that commit or what the report says. A result written too early therefore passes if its text was already committed, so does one that was taken out and put back, and so does a changed result for the same revision. Step 3 is up to the author. A review of a version that never reached this history belongs in prose and not in the table.

## Worked example on 2026-12-28

G002 has market comparison coverage and no decisive answer in the inspected sources. The counter treatment remains legally unresolved. The four hypotheses in [[Competing-Hypotheses]] share one planned, unexecuted comparison in [[Experiment-Plans]]. [[Resolution-Attempts]] records the candidates from [[Implementation-Evidence]]. ClearBank documents delay and leaves underlying customer limits to clients. Solaris describes usage and test outcomes. The checks found no combined trace of missing bank confirmation and admission after restoration. A qualified interpretation could change the legal conclusion. A comparable observed trace could clarify practice only. [[Independent-Challenges]] tests the framing. National legal coverage remains incomplete. No preferred policy or experimental approval is recorded.

## Expand a search before stopping

Run `python3 -B scripts/research.py --expand G002` with the actual gap after the initial comparison and whenever new mechanisms or editions appear. A silent or discretionary question without a direct bank match triggers expansion. So do two compared banks without a match even while research is incomplete. Keep an existing expansion current until a binding answer supersedes it. A direct match concerns practice only. Follow an open lead even with a direct match. With no Python, apply the following checks by hand.

Use [[Research-Expansion]] with one permanent P ID per row, gap, stage, target, same-gap E IDs, ISO check date, actual search or comparison, result with limitations and state. Use open until the work is done. Mark checked only after inspection. Repeat checks in 90 days or when the evidence changes. The script suggests searches and checks the records offline. The researcher runs the searches and assesses meaning.

1. For domestic, inspect applicable account terms. For peers, compare other issuers with the same scheme, direction and customer type first. Link distinct bank evidence and explain any differences. Include every contextual bank record in a substantive stage.
2. For language, collect local product and control vocabulary from issuer documents. Use a two or three letter language code and separate product and aliases with slashes. Run the generated query pairs, try inflections and local issuer domains, and retain negative results. For multilingual footprints use at least two local language sets. Label English fallbacks. A language code cannot establish translation quality.
3. For footprint, cite the current scheme list, distinguish participation from reachability, and target Note/country-count/territory-count. Use the [[Sepa-Instant-Country-Review]] table layout. Each unique area needs a register count or dash, a linked lead followed by its S ID, limitation, query, country or territory, language code and depth. Use terms for a contractual passage, screen for other material and fallback for indirect or missing coverage. Verify names against the official list manually. The checker compares counts, unique names and source links. Follow material leads even after reaching the count. For a genuinely narrower remit or a purely local question use bounded only for footprint, target Scope followed by the actual restriction, and explain exclusions and what would justify widening. Do not claim full coverage or use a low yield alone to skip applicable markets.
4. For mechanism, follow each active D mechanism and contract or implementation K setting across jurisdictions, terms, vendor manuals and traces. List their IDs separated by spaces. Group only related searches. If none exist use alternatives and document the closest controls checked. Record new mechanisms immediately so the next pass asks for them. For history compare editions, effective dates and amendments for each repeated issuer. Distinguish unrelated products and document when an earlier version cannot be verified.
5. For authority, investigate regulators, association models, ombudsmen and courts in relevant languages. Separate issuer practice, applicable authority and analogies. Index new sources and exclusions. Never import a foreign right or infer regulatory causation from timing.
6. For stop, record why additional accessible searches would repeat existing evidence, missing observations, the precise residual question and reopening conditions. Reassess after the last search. Keep open leads visible and continue independent work. Check --sufficiency, --work and --resolve. Changes to steps and footprint notes invalidate attempts and independent challenge. The reviewer must challenge coverage, exclusions, jurisdiction, terminology, versions and the stopping rationale. No search count establishes a legal answer.

## Compare adjacent systems early

Before narrowing the question use the effect search in [[Draft-Review]]. The discovery report suggests other notes for value recovery, access restrictions and commitment using aliases even without matching rule IDs. These prompts are advisory and separate from indexed findings. Inspect siblings and alternate architectures even when nothing matches. Record material counterexamples and evidence in the owning research and structured cases. Do not borrow authority or timers across systems.

## Follow the original question through a harness change

After fixing a missed check, rerun --work for the originating gap in the same task. A passing regression, independent review or open PR does not finish the investigation. For every investigate or qualified question record a Q target in [[Resolution-Attempts]], even without software candidates. Use available for a viable next path, failed for an unsuccessful attempt with alternatives left, limited only after testing the distinct fallback and recording the concrete remaining dependency. Link the question’s own evidence and document separate jurisdictions in the findings. Pursue all available work, update affected drafts and public cases, then repeat the checks. With no Python compare every question against its latest attempt by hand. A limited attempt cannot clear missing authority. Respect explicit narrower requests.
