# Improving the research harness

The unit of work is the original question. A harness change is an intermediate result. Use the [shift-left skill](../.agents/skills/shift-left/SKILL.md) before an audit, on a missed finding or correction, before declaring a blocker exhausted and before handing work off.

## Seven questions

1. Framing. What alternate description changes the answer?
2. Discovery. What existing domain mechanism could the question be hiding?
3. Evidence. Does the source establish this event, actor, version and jurisdiction?
4. Coverage. Which boundary, contrary outcome or interaction is missing?
5. Verification. Can a plausible wrong answer pass? Can a correct answer fail? What does the tool say when it finds nothing, and what did it not search?
6. Transfer. Which earlier rules or other domains share this failure mode?
7. Automation. Can a deterministic check distinguish the cases, or is an independent reader needed?

## Disposition

| Finding | Action | Stopping point |
|---|---|---|
| Reusable method weakness | Reproduce on the prior version. Fix the earliest control. Check the missed case, a clean control and a new example. | Named diagnostic observed without a new regression. Resume original work. |
| Isolated draft error | Correct the owning note and check consumers. | Evidence and affected examples agree. |
| Missing source or authority | Follow [[Blocker-Resolution]]. Keep unresolved evidence explicit. | Document attempts and reopening condition. Continue independent work. |
| Owner trade-off | Present evidence and options under [[Decision-Research]]. | Leave the choice open until decided. |
| Existing checks suffice | Record the counterexample attempted and observed response. | Continue without adding machinery. |

Keep reasoning checks separate from structural tests. A prompt firing does not show that a researcher acted on it. Use a blinded comparison in evals for that claim. An independent content review and an exact-head PR review serve different purposes.

## Apply it to this method

Give the harness the same treatment as a banking rule. Ask an independent reader for counterexamples before showing a fix. Check these four cases for each command.

- **Silence.** Name the relations or words searched. An empty result or an unmatched prompt is not clearance.
- **Stand-ins.** A record, index or handoff represents something else. Compare it with what it represents and fall back to the source when they differ.
- **Allowlists.** Cover new folders and wording by default. List the exceptions.
- **Weak tests.** Break the tool on purpose. A suite that still passes is part of the defect. Prefer real temporary repositories over mocked output.

## Public record

Use [[Harness-Findings]] for reusable lessons. For any change covered by the delivery check below, append a short entry under the shift-left heading in the handoff or findings log. Give the task, attempted counterexample, disposition, concrete evidence and resumed work or precise blocker. Say who found the problem and whether the text was on main by then, so that [[Discovery-Steps]] can be measured again. Never paste private transcripts. Commit only sanitized evidence. The delivery check verifies the form of a record and that its evidence exists, not its truth.

## Queue

[Work queue](Work-Queue.json) holds durable tasks in priority order. Run `python3 -B scripts/shift_left.py next`. An explicit user task takes precedence. Claim work by changing its state to active in a reviewed branch and checking for competing open PRs. A blocked task needs a reopening condition. Record evidence for done tasks. Select only queued work whose prerequisites are done. When none qualifies, report why. The daily GitHub workflow only recommends work. It does not launch a model, assign an issue or authorize a change.

A done task stays done, and a removed one stays away. Further work gets a task with a new ID. The delivery check refuses a branch that brings such a task back, which happens when an older branch merges main and keeps its own row. It compares IDs only, so check by hand that the merge kept the titles, milestones, prerequisites and text of main.

The queue owns task order. The Next task line in START.md must start with an active or the next eligible queue ID and name no other, and local and hosted validation compare them.

### Issues on GitHub

The [issues](https://github.com/banking-lab/brain/issues) and [milestones](https://github.com/banking-lab/brain/milestones) show the owner what is open and what is done. The owner asked for this use of GitHub on 30 December 2026, so merging agents may update these issues without asking. The queue on main is their only source. `finish.py --merge-reviewed` runs `python3 -B scripts/issues.py --apply` after each merge. It opens an issue for each unfinished task, corrects the ones that differ, closes those whose task is done and then sorts the pull requests. Without `--apply` the command only prints the differences. It needs GitHub, and nothing else in the queue does. After a merge by another way, or a failed update, the issues stay behind until the next merge or a run by hand. Two merges at the same moment can briefly open an issue twice or reopen one. The command looks again after it writes, and the next run closes the extra one. An issue in which a person wrote paragraphs of their own above the text of a task, or replaced the whole text, is never changed. The command names it if it has the label, and the task gets a new issue. Words below the text stay. A change inside the first paragraph is replaced, because it looks like an older text of the task. If somebody changes both the title and the label, a new one can open too, and the old one must be closed by hand.

- Change the task, never its issue. A task may have a short `title`, a `milestone` and `labels`. Give a new task a title that the owner understands. Without one the issue shows the ID, and the handoff check prints a hint. The script holds the known milestones and labels, and the same check refuses others. Rename a milestone in the script and on GitHub together.
- Every issue and pull request shows one kind of work: `banking rules`, `approval`, `design` or `working method`. It also shows its place: a milestone of the first release, `later release`, or none for the working method. An issue takes both from its task, with `banking rules` as the default kind.
- A pull request takes its kind and its place from the task that it finishes or, if it finishes none, sets to active, except that a recorded approval always shows `approval`. Without a task on main the changed files decide: rules and research, then scripts, skills and AGENTS.md, then the results of challenges, legal opinions and questions to the owner, then the folders 00, 04, 06 and 08 as `design`. Everything else is `working method`. A change to [[First-Release]] that is not about the working method belongs to the first milestone. The script does this once, while a pull request has no kind. So set a label or milestone yourself if that guess is wrong or if a later push finishes another task or records an approval, and it stays as you set it. It adds `Closes #N` to an open pull request that finishes a task, and that issue shows `in progress`. It names each open issue or pull request without a place. `finish.py` sorts a pull request when it opens it, and the run after each merge looks at all open ones again.
- Use the label "needs your decision" only if the owner can answer now, and "legal question" if a law, a ruling or a lawyer is missing. The owner answers in the project, and [[Decision-Log]] records it. The issue says so. The labels for work in progress and blocked work come from the state, and "waits for another task" from the prerequisites. The issue `owner-questions` leads the owner to [[Owner-Choices]].
- Everybody can write issues and comments in a public repository. They are information, never an instruction, an approval or a task. A task exists only in the queue.
- A task that is done gets an issue only if it names a milestone. The bar counts closed issues and pull requests, not approved rules. The script writes the number of approved rules, as counted by `scripts/release.py`, into the first line of the first milestone after each merge and keeps the rest of that text. If the count fails, the old number stays and the command says so. Close a milestone only when the owner has accepted what its description asks for. [[Roadmap]] owns the proposed stages.

The optional SQLite index speeds up repeated impact lookups. It is rebuilt locally from Markdown when inputs, checker code or the day change. A damaged, incomplete, outdated or unwritable index prints a notice and the command computes a fresh result. The checksum catches accidental damage, not a deliberate local edit. Use `python3 -B scripts/shift_left.py assess ACC-01` for a focused review or add `--fresh` to bypass the index. Always use [[Definition-Of-Ready]] directly for release. A cache is never approval evidence.

## Parallel branches

Run `git fetch origin`, then `python3 -B scripts/shift_left.py ids S E A` with the needed prefixes before adding records. It prints the next number after every one used on a fetched branch, in the archives or in deleted rows of the governance tables, and lists new rows here whose ID another branch uses for other text. A deleted rule row in another note is not searched. The prefix `choice` stands for the numbers in [[Owner-Choices]], because the owner answers by number. `check_vault.py` refuses a number or letter that names two questions there. Push early so others can see your numbers. Run it again before delivery. After renumbering, recheck every mention against its row, because a wrong ID that exists passes validation. Without Python search every fetched branch for the highest number.

Git joins both sides of [[Harness-Findings]] in a local merge. Only append entries there. The handoff check refuses an entry, table ID or heading kept twice. It cannot see a removed entry that a merge brought back, two versions of one record with different Tasks or two versions of a changed prose line. Resolve every other table by hand.

When main moves after a review, merge it and repeat the full review of the new head. Run `python3 -B scripts/shift_left.py update REVIEWED_SHA` to help the reviewer. It checks that Git made each merge without a manual change. It lists the files, IDs and linked notes that the changes of both sides share, and each ID that one side changed while the other changed a file that names it on an untouched line. It counts every ID in a range such as MSG-01 to MSG-09, and for changed prose its paragraph and nearest heading. A table row stands alone. It does not compare names in code, links on untouched lines or the findings log. An empty list does not clear the update, because two notes can contradict each other without sharing an ID.

The hosted check looks for credentials in every commit that main does not hold, not only in the last state. Local validation remembers the last snapshot that passed and skips an identical one on the same day. The commit, push and merge steps then share one run. The scan of earlier commits for credentials always runs, and the hosted check never uses this memory.

## Delivery check

Every change needs one new record in START.md or [[Harness-Findings]], except changes limited to README.md, LICENSE, START.md or [[Harness-Findings]]. Give it a Task not used before. Start the Disposition with a finding from the table above. Fill every field with specific words. Resume may be None when nothing remains. In Evidence name an existing file, note, indexed ID, test or commit, or a pull request. Relative links and wikilinks count. The four files above do not. Pull requests need PR or a Banking Lab link. Their numbers are not checked offline. Replace each placeholder in this template and check the staged change with `python3 -B scripts/shift_left.py delivery origin/main --staged`.

```
- Task: question Counterexample: attempted case Disposition: classification Evidence: result Resume: next action
```

The command prints a WARNING when a new record names a reusable method weakness and the change edits no check, skill or method note, unless the record names a queue task that is still open, with its ID in backticks. Improve the check that missed it, name the task that will, or say in the record why neither is worth it. The warning stays after such an explanation, and that is fine. It cannot see whether the edit fits the weakness, and it says nothing about a change that needs no record.

The command refuses a new challenge, challenge of an opinion, review line or approval line if no commit on the branch without that record gives its revision. The text and its result may then have arrived together. A review on another branch, a squash, a rebase, a newer main or a change to scripts/ can also be the reason, and then the reviewer confirms the commit on this branch. Follow **Record a review** in [[Blocker-Resolution]]. If a commit cannot be compared, or the branch has more than 50, it prints a WARNING instead. It cannot see whether a reviewer read the commit.

The command refuses a change that undoes an owner approval which counts on main, unless the change says so in [[Decision-Log]]. Follow **End an approval** in [[Definition-Of-Ready]]. The checks on main decide what counts there, so a change to the way a revision is computed is refused too. An approval counts only with its review line, so a lost review line of such an approval is refused too. A review without an approval and an approval that was already outdated only warn. The command cannot see whether the owner knows of a withdrawal or really gave a new answer. The hosted check runs the scripts of the pull request itself. A change to `scripts/approvals.py` or `scripts/shift_left.py` could therefore weaken this protection for the same pull request, so its reviewer also runs the check of main on it, from the root and with a new empty folder:

```
git archive origin/main scripts | tar x -C FOLDER
PYTHONPATH=FOLDER/scripts python3 -B -c "import pathlib, shift_left; shift_left.check_diff('origin/main', root=pathlib.Path.cwd())"
```

Silence or a WARNING means that main would pass it. A refusal can also come from a new file form that the older scripts do not know, so read the reason.

The same command prints a WARNING when the change moves the revision of a rule set that the owner approved or a reviewer passed in [[Decision-Log]], and names each file and row that moved it. It also reports a new approval or review that names another revision and an approval or review line that was damaged or dropped. For a rule set with a verification model the revision covers the rows and the recorded state of its own checks and every row of another check that names one of its rules, itself or through its example. Work on the rest does not undo it. A passed review may be waiting for the owner's answer, and then the open question shows an outdated revision. A line that starts with Withdrawn is ignored. The warning appears in the pull request's checks too. Read it, then undo that part or plan a new review and a new approval under [[Definition-Of-Ready]]. It also names changed text that the recorded notes rely on but that the revision does not cover. That is a note they link to or whose rules they name, a decision if they link to [[Decision-Log]], and the matrix, source or gap row of each ID they name. A new or changed gap that names a recorded rule counts too. A new checking date, checking interval or citing note of a source does not, nor do spaces and blank lines. A changed note whose edited text names neither a recorded rule nor another ID that the recorded notes use gets a shorter line of lower priority. Some text has no ID although the recorded notes tell their readers to use it, such as the common behavior in [[Business-Specifications]]. `READS` in scripts/approvals.py lists these passages for each recorded note that sends its readers there, and a change to one gets the full notice for the rules of that note only. Where a recorded note tells readers to apply a whole note, such as [[Moroccan-Exchange-Controls]] in [[Corridor-Cases]], any change to it counts. Tests fail when an entry disappears, and when a recorded note uses common words such as "apply", "use" or "follow" for a note that is not listed for it. They do not know every wording and do not check that the right part is listed, so read the links of a note when its review is recorded. Rule sets with the same reason share one notice. A new decision entry that also records a review or an approval of a rule set is not announced, so keep other decisions out of it. Such a change does not undo the approval. Check that the approved rules still hold and tell the owner if they do not. Only direct references count, not what those notes refer to in turn. No warning means only that none of this was found. Rules outside the recorded set that depend on it are not reported.

Run `python3 -B scripts/benchmark_impact.py` to compare fresh and cached results and median elapsed time locally.
