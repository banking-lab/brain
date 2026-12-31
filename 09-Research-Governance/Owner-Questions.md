# Questions for the owner

This note shows which readers have finished before the owner is asked. [[Definition-Of-Ready#Ask the owner]] has the steps. It holds no answer, because answers stand in [[Decision-Log]]. A row here approves nothing.

Under *Covers* name what the owner decides about, with a comma between two things: a rule set such as `BOK-05`, an open choice as `choice 7`, or a whole note as a link. A choice includes the notes that its row in [[Owner-Choices]] links to, apart from that list itself, this note, [[Decision-Log]], [[Harness-Findings]] and the handoff. If one of these texts or the words of the question change before the owner is asked, the readers must confirm the new text.

## Questions

| Question | Covers | Words for the owner | Choices and what follows from each |
|---|---|---|---|
| OQ002 | [[First-Release-Design-Choices]], [[First-Release-Architecture]], [[First-Release-Data]], [[First-Release-Messages]], [[First-Release-Interface]], [[First-Release-Trace]], [[First-Release-Judge]] | Do you accept the technical design of the first release? AI readers walked the four runs on paper and their findings are corrected. Nothing has been built or tried. The supplement to the specification needs its own yes | *Accept the design as proposed* fixes the five choices, four added staff actions and what happens if the store of a bank fails, and allows no building, no new repository and no cost. *Discuss single choices first* fixes nothing until the owner has decided the choices that they name. *Accept it, languages to the builder* does the same as the first choice, except that the builder may choose the programming languages |

## Readers

Give each reader one row per question and keep the last result. The result is `pending`, `passed` or `objected`. The revision comes from `--ask`.

| Question | Reader | Commit | Revision | Examined | Result | Risks for the owner |
|---|---|---|---|---|---|---|
| OQ002 | Reader who walks the runs | | | | pending | |
| OQ002 | Reader who looks for failures in practice | | | | pending | |
| OQ002 | Reader of the whole change | | | | pending | |
| OQ002 | Reader as the owner | | | | pending | |
| OQ002 | Reader as a customer | | | | pending | |

Keep the rows after the answer. They show what it rested on. A new question gets a new ID, also about the same rules.
