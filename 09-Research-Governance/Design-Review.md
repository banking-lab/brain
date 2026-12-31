# Design review

This note says how a design is reviewed before the owner accepts it and before anybody builds from it. The owner asked for the roles and for this workflow on 31 December 2026, and for the data architect later on that day, see [[Decision-Log]].

It covers architecture, data, interfaces, screens and what a builder gets. Rules and their cases go through [review-specification](../.agents/skills/review-specification/SKILL.md), and rules stand above every design. The checks in [[Definition-Of-Ready]] stay as they are. A row of the [work queue](Work-Queue.json) says when a review must come before a next step.

## The roles

| Role | Its question |
|---|---|
| [Solution architect](../.agents/skills/solution-architect/SKILL.md) | Is it what the owner asked for, in the simplest form that later releases can build on? |
| [Technical architect](../.agents/skills/technical-architect/SKILL.md) | Could it run as written, and would somebody notice when it does not? |
| [Security architect](../.agents/skills/security-architect/SKILL.md) | What can somebody do who should not, and would it be seen? |
| [Backend architect](../.agents/skills/backend-architect/SKILL.md) | Do data, states and functions carry out the rules, also when things come twice, late or not at all? |
| [Data architect](../.agents/skills/data-architect/SKILL.md) | Does each fact have one home, one meaning and one owner until it is removed? |
| [Frontend architect](../.agents/skills/frontend-architect/SKILL.md) | Can each person do the task without being misled, and can the screens be built from the text? |
| [Developer experience expert](../.agents/skills/developer-experience/SKILL.md) | How soon can a builder or a caller do the right thing, and notice the wrong one? |

## Who reviews what

| What is new or changed | Roles |
|---|---|
| A release, its scope, a new party or a new product | All seven |
| Programs, connections, start and stop, a chosen product, the clock | Technical, security |
| Logs, measurements, traces and alerts | Technical, data, security, and whichever of frontend and developer experience owns the layer |
| A batch job or a file | Data, backend, technical, security |
| Tables, states, bookings, messages | Backend, data. Security too if a right, a key or personal data is touched |
| Functions of the interface | Backend, developer experience. Frontend too if a screen uses them |
| Screens and their texts | Frontend. Security too for sign-in, consent and sessions |
| A command line or an SDK | Developer experience, frontend, security, backend |
| What a builder gets | Developer experience, solution |
| The judge, its checks, the lab around a run, the plan of the runs | Technical, security, solution |
| Sign-in, rights, keys, an AI agent as a user | Security, backend |
| A design principle, new or changed | The roles whose question it touches, for every design that is accepted and not yet built |
| Only wording, with no change of meaning | None. The review of the pull request is enough |

If a change fits two rows, both count. When in doubt ask one role more.

## The steps

1. **Set the frame.** Whoever runs the review names the commit, the notes to read, what the owner has already accepted and what happens next, such as a trial. It gives each of the [[Design-Principles]] to the roles that must judge it, or says why it does not apply here. If none is recorded, it says so, and the review goes on unless its task waits for them. The author of a design neither reviews it nor runs its review. A role may advise the author while the text is written. Its reading of that part then does not count, and a fresh session of the same role reads it.
2. **Read apart.** Each role works in a fresh session that only reads. It gets the frame and its skill, and neither the reasons of the author nor the findings of another role. Before it opens the design it writes from the rules and the decisions what it expects to find. Then it does the walks of its skill and goes through the design principles one by one. For each it says *kept* with the place, *broken* with a finding, or *not my question*. It may not give the last answer for a principle that the frame gave to it.
3. **Report.** Each role returns its findings in the form below, what it did not read, and each risk that the owner should know. *Nothing found* is a good result if it says what was tried.
4. **Check each finding.** Whoever runs the review opens the place that is named and marks the finding *confirmed*, *wrong*, *already accepted* or *same as another*. A finding counts by its evidence and not by the number of roles that share it. The role that made it sees the reason if it is refused. If the role still disagrees, a second reader who knows neither side decides.
5. **Settle differences.** If two roles want different things, an approved rule decides first, then the latest decision or design principle of the owner on that point, then the accepted text, then the documents of the product. If a principle speaks against a design that the owner accepted, the owner chooses, because both are the owner's words. The owner has already chosen if the principle came after the acceptance and names the point. If none decides, write both ways with what each costs. The one that is easier to undo is taken, unless it changes what the owner accepted. Then the owner chooses. If only a trial can tell, the trial gets the question.
6. **Correct.** The author of the design changes it. A change that touches what the owner accepted goes to the owner first, as [Ask the owner](Definition-Of-Ready.md#ask-the-owner) says.
7. **Read again.** The role that made a finding reads the corrected text at its new commit. A role whose area the correction touches reads that part too. Stop when a round brings no confirmed finding that must be settled before the next step. If the third round still brings one, stop and record *not reviewed*. The part is probably too complicated. Its author proposes a simpler one, and the owner decides if that changes an accepted text. It then starts as a new review.

## A finding

| Field | Content |
|---|---|
| ID and role | For example SEC-3 |
| Place | Note and heading, at the commit that was read |
| What happens | One concrete course of events that goes wrong, or two builders who read the text differently. Without one it is an opinion and stands in a separate list |
| Against what | The rule, the decision, the design principle by its ID, the accepted text or the document of a product |
| When | *Before the next step*, *before the whole release* or *later* |
| Proposal | The smallest change that settles it, and whether it changes what the owner accepted |

*Before the next step* is meant only for what would make that step fail, give a wrong result, or have to be done again. Everything else can wait and says for what.

## When a design counts as reviewed

It counts only for the next step that the frame names. Before a later step, the findings that waited for it are settled and read again.

- Every role that the table asks for has read the present text, or has confirmed that a later change does not touch its result.
- Each design principle that applies was judged *kept* or *broken* by every role to which the frame gave it.
- Every confirmed finding for the next step is corrected and read again, or the owner has accepted it as a risk in the owner's own words.
- Every other confirmed finding has a task or a place in the design where it waits.
- The record names the commit, the roles, what was not read, and each finding with its result. For a release it is a note of its own beside the design.

A later change reopens only the roles that the table names for it. The review approves nothing. It does not show that the design works, because agents of one kind can miss the same thing. Only building and the judge can show that.

## Does it help?

Nobody knows yet whether these roles find more than one good reader. The first use therefore sets a reader without a role beside them on the same commit. The record says which confirmed findings only a role made, which only the plain reader made, and how many were wrong. If a role brings nothing in two releases, drop it.
