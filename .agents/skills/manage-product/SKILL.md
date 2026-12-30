---
name: manage-product
description: Keep the product vision, releases, milestones and task order in line, and prepare the owner's product choices. Use when planning or reviewing a release or milestone, after an owner decision that changes scope or order, when a milestone seems finished, or when somebody asks what comes next or how far the work is.
---

# Manage the product

Read the [shared instructions](../../../AGENTS.md), [vision](../../../00-Vision/Vision.md), [roadmap](../../../08-Roadmap/Roadmap.md) with the release list it links, [product coverage](../../../03-Product-Requirements/Product-Coverage.md), the latest entries of the [decision log](../../../07-Decisions/Decision-Log.md) and the [work queue](../../../09-Research-Governance/Work-Queue.json).

The owner decides the vision, what a release contains, the order of releases, and whether a milestone is accepted. You propose, keep the notes and tasks in line with those decisions, and say where they drift. Never record your proposal as a decision.

1. **Start from the vision.** For the current release name the question of the vision that it helps to answer and what somebody could observe at its end. Say where the other questions are answered later. If a limit removes the very case that the vision asks about, tell the owner what is lost. A smaller release is fine when that is stated.
2. **Give each milestone an end that can be checked.** State the outcome, the evidence that shows it, what is left out, what it depends on and who accepts it. A date, a number of rules or a closed list of tasks is no outcome. Keep one name for each milestone and one order of releases, both in the roadmap. If a second order exists, such as one for experiments, say where the two meet.
3. **Walk back from that end to the tasks.** List what must be true, in order. Each missing piece needs a task, an owner question or a stated reason to wait. Look also for work that nobody drafts, such as reviews, approvals, design and the faulty controls for the judge. Put real dependencies in the `after` field and not only in prose.
4. **Order the queue.** First comes work that the current milestone cannot end without, and among that the work that most other work waits for. Then what lowers a large risk early. Work for later releases comes when the rest waits for the owner, a reviewer or evidence. The newest request is not first because it is new, unless the owner says so. Leave active tasks with whoever holds them. Change the task and never its [issue on GitHub](../../../09-Research-Governance/Harness-Improvement.md#queue).
5. **Look for drift.** Compare the latest decisions with the roadmap, the coverage map, the queue, the handoff and the owner's list. Search for the old wording, because a settled choice often stays open in another note. Correct it, or tell whoever is changing that note.
6. **Ask the owner little.** From the [open choices](../../../07-Decisions/Owner-Choices.md) take at most three that hold up the current milestone or are costly to change later. For each give the options, a recommendation, what follows and what waits. Do the work that needs no answer meanwhile. Preserve an answer with [ingest-directive](../ingest-directive/SKILL.md).
7. **Report progress honestly.** Lead with what works or is accepted now, then what stands between here and the end of the milestone. Give a count only with what it counts, what it leaves out and whether the list changed since the last report. Approved rules are not a finished share of the product. Do not give a date without a basis.

Finding missing journeys belongs to the [coverage method](../../../09-Research-Governance/Product-Coverage-Review.md), readiness for builders to [assess-readiness](../assess-readiness/SKILL.md) and doubts about the method to [shift-left](../shift-left/SKILL.md). Use them and do not repeat them here. An accepted milestone approves no rule and lets nobody build.

End with a short result: the current milestone and its end, what changed, the next task and why it is next, and the choices for the owner. If nothing drifted, say what you compared and change nothing.

For example, the owner decides to design a small first release before the rest. The next task in the queue drafts a rule for a later release, while no task covers the review that the design waits for. Add the review, put it first and tell the owner. If that review waits for the owner's answer, the later rule is the right next task, and nothing needs to move.
