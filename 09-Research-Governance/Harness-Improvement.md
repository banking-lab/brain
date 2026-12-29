# Improving the research harness

The unit of work is the original question. A harness change is an intermediate result. Use the [shift-left skill](../.agents/skills/shift-left/SKILL.md) before an audit, on a missed finding or correction, before declaring a blocker exhausted and before handing work off.

## Seven questions

1. Framing. What alternate description changes the answer?
2. Discovery. What existing domain mechanism could the question be hiding?
3. Evidence. Does the source establish this event, actor, version and jurisdiction?
4. Coverage. Which boundary, contrary outcome or interaction is missing?
5. Verification. Can a plausible wrong answer pass? Can a correct answer fail?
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

## Public record

Use [[Harness-Findings]] for reusable lessons. For changes to specifications, harness code or skills, append a short entry under the shift-left heading in the handoff or findings log. Give the task, attempted counterexample, disposition, concrete evidence and resumed work or precise blocker. Never paste private transcripts. Commit only sanitized evidence. The delivery check verifies record structure, not its truth.

## Queue

[Work queue](Work-Queue.json) holds durable tasks in priority order. Run `python3 -B scripts/shift_left.py next`. An explicit user task takes precedence. Claim work by changing its state to active in a reviewed branch and checking for competing open PRs. A blocked task needs a reopening condition. Record evidence for done tasks. Select only queued work whose prerequisites are done. When none qualifies, report why. The daily GitHub workflow only recommends work. It does not launch a model, assign an issue or authorize a change.

The optional SQLite index speeds up repeated impact lookups. It is rebuilt locally from Markdown when inputs, checker code or the day change. Use `python3 -B scripts/shift_left.py assess ACC-01` for a focused review or add `--fresh` to bypass the index. Always use [[Definition-Of-Ready]] directly for release. A cache is never approval evidence.

## Delivery check

Changes under `01-Research/`, `04-Architecture/`, `05-Specifications/`, `scripts/` or `.agents/skills/` require one new line in START.md or [[Harness-Findings]]. Replace each placeholder in this template and check the staged change with `python3 -B scripts/shift_left.py delivery origin/main --staged`.

```
- Task: question Counterexample: attempted case Disposition: classification Evidence: result Resume: next action
```

Run `python3 -B scripts/benchmark_impact.py` to compare fresh and cached results and median elapsed time locally.
