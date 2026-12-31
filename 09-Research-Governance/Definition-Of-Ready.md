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
- Ask the owner only as **Ask the owner** says.

## Ask the owner

This holds when the lab asks the owner to approve rules or to choose from [[Owner-Choices]], also when a chat or a decision card carries the question.

1. Add the question to [[Owner-Questions]] and name there every reader who was asked, also for parts that somebody else wrote. A reader who has not answered yet is *pending*.
2. When a reader answers, record the commit, the revision, what was examined, the result and each risk that the owner should know. Ask for the risks. If the reader found none, write *none found*. A pass of an earlier text does not count until its reader confirms the present one.
3. Commit this and run `python3 -B scripts/research.py --ask OQ001` with the actual ID. It names what is missing, or prints between two lines what the owner should see, with the risks of all readers. Ask with that text only. If somebody else puts the question to the owner, send them that part.
4. If a reader objects or finds another risk after the question, record it in the row of that reader. Tell the owner what is new and ask again. The same holds if the text changes. Keep the rows after the answer.

The owner may also answer an open choice in the project without being asked, for example after reading the list. Record that answer as [ingest-directive](../.agents/skills/ingest-directive/SKILL.md) says. If a reader later names a risk that the owner did not know, tell the owner. An approval of rules or the pick of a careful result always needs the finished question.

The delivery check refuses a new approval, a new pick and a new row under **Asked and waiting** if no earlier commit held the finished question, or if a reader objects or names another risk in the same change. It also refuses a change that takes a reader out, names a commit that nobody can find, or answers a question while a reader has not passed another question about the same rule, choice or note. If a question gets another ID, its readers keep their names. The name of a reader is a role. If the reader cannot answer any more, somebody else reads the text in that role and under that name. An objection to another rule or note that this one builds on isn't seen. If a new risk is committed first, the check cannot see whether the owner was told. It does not check other answers in [[Decision-Log]], and a new row under **Asked and waiting** passes although the options in the linked text changed after the readers had finished. It cannot see a reader who was left out of the table, a risk that nobody named or what the owner was shown in the chat. In the entry of [[Decision-Log]] name the risks that the owner was told.

## Record an actual decision

In the dated [[Decision-Log]] entry identify the reviewer, owner decision, rationale, evidence and exact scope. After independent review or approval respectively, record the applicable line with the placeholders replaced. For a review follow **Record a review** in [[Blocker-Resolution]]. These lines illustrate the format only.

```text
- Independent review passed RULE_ID REVISION
- Owner approved RULE_ID REVISION
```

The revision printed by the command covers the rule and prerequisite rows, owning and public example notes and mapped source rows with their citing domain notes. A change to those inputs requires a new review and decision. Re-evaluate indirect changes to prose, business decisions and external evidence manually. The digest detects edits, not reviewer identity. The checker cannot authorize a handoff.

## End an approval

An approval counts while the log holds its line and its review line for the revision that the present files give. The delivery check names each new approval, also one that does not count yet, and each set that starts to count, so that nobody overlooks an answer that the owner never gave. It refuses a change that undoes an approval which counts on main. If it stops yours, take the first of these that fits:

1. Undo that part. A remark in the row of a mapped source counts, and so does another link to that source in any note outside the decision and governance folders. To say who read a source or where else it is used, write its number, without the link, in a note that no approval covers, or in the pull request.
2. If the content must change, get a new review of the new text and the owner's own answer to it. Push the text first, so that both can read it. `finish.py` then warns and opens the pull request, and its hosted check fails until the answer is recorded. Add both as new lines. Keep the old ones and mark them as withdrawn, so that they cannot count again if the old text returns. The log starts with the newest entry, so compare the revision and not the place of a line. A new checking date in the row of a mapped source counts as a change too. If you checked a source again and it is the same, record that in [[Source-Rechecks]] instead.
3. If the approval must end before that, keep its line and put the date and the reason before it as shown here. One edit can end several approvals, and each needs its own line. Tell the owner in the pull request and in the same turn:

```text
- Withdrawn YYYY-MM-DD, REASON. Owner approved RULE_ID REVISION
```

Mark a review line in the same way. The check wants a date that has come and a reason of at least three words with three letters or more, and it refuses taking a mark off. An approval that the owner gives again needs a new line. A script cannot tell a harmless remark from a new limit of a source, so the whole row counts towards the revision.

## Move on with a careful result

Where finished research found no clear legal answer, the owner may pick a careful lab result. [[Careful-Results]] holds the method, the table and the conditions. Run `python3 -B scripts/research.py --design RULE` with the actual ID. Exit 0 means that the set is reviewed, approved and complete apart from legal questions that such a result covers. It is good for design only. --ready still names the open question and the mark, and stays blocked. A design must show the mark wherever it uses the rule.

## Separate assessments

Run `python3 -B scripts/research.py --status RULE` for the dependency set before --ready. Follow [[Readiness-Dimensions]] to distinguish incomplete behavior, a conditional specification, a comparison design and unresolved legal application. Record controlled inputs, protected outcomes and evidence gaps separately. Keep release attestations independent.

## Release boundary

A blocked check produces a list of missing evidence and decisions. If records pass, independently confirm actual approval, exact content and outstanding gaps. Supply only the approved scope and public examples through an already authorized isolated workspace. A note may contain other drafts. Never export whole notes by default. No harness command publishes, changes permissions, copies builder material or creates private tests.
