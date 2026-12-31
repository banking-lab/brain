# Discovery steps

Measured on 31 December 2026 from the public history. Question: at which step were our problems found, and did that move earlier?

**Answer:** No clear move to an earlier step. Of the records that say when a problem was found, about 70 percent name a fault in a text that was already on main. Readers who list situations before a new text is written now find many problems, but often in rules that were already there.

Each of the 181 task records on main at 4a8ce5e0 was sorted by the step at which its first problem was found. Two agents did this separately. The first is the author of this note and read excerpts, with the full text where they were unclear. The second read every record in full and didn't know the first result. They agree on 144 of 181 (Cohen's kappa 0.65).

The records are split into three groups by the time (UTC) at which they reached main. Each cell gives the first and the second reader.

| Found | 29 Dec, 14:09 to 23:01 (60) | 29 Dec, 23:06 to 30 Dec, 10:58 (60) | 30 Dec, 11:26 to 31 Dec, 00:47 (61) |
|---|---|---|---|
| Before the text was written | 0 / 2 | 2 / 1 | 13 / 11 |
| While writing | 2 / 2 | 8 / 4 | 4 / 0 |
| In an independent review before the merge | 12 / 16 | 4 / 5 | 2 / 6 |
| After the merge | 35 / 28 | 45 / 44 | 35 / 37 |
| By the owner first | 0 / 0 | 0 / 0 | 1 / 1 |
| No problem, or the record doesn't say | 11 / 12 | 1 / 6 | 6 / 6 |
| Share after the merge, of those that say | 71% / 58% | 76% / 81% | 64% / 67% |

At least 7 of the 11 records in the last group that both readers placed before the writing (125, 140, 142, 151, 152, 153 and 166, counted from 1) describe a fault in rules already on main, noticed while the next text was prepared. Counted as found after the merge, they raise that share in the last group to about 76% / 80%, and the finds before writing fall to 6 / 4.

Limits:

- The history covers 35 hours. The work changed in that time from correcting old drafts to writing new ones, so the groups don't compare like with like.
- We wrote the records about ourselves. A record is made for each delivery and not for each problem, so a problem that nobody wrote down is missing. A review that found ten things in a draft may appear as none.
- A record with several problems counts once, by the first. This makes reviews look weaker than they are.
- Later audits looked harder for old faults. More finds after the merge can mean better audits and not worse drafts.
- The owner's question about the rules that wait only through others came up in no record as found by the owner, although it was.

This shows no effect of a single instruction. Before anybody claims one, compare the same kind of task with and without it.

To measure it better later, say in Evidence who found the problem and whether the text was on main by then. Repeat this after about 200 more records, with two readers who don't see each other's result.

Codes in the order in which the records first appeared on main, ten to a group:

- **B:** Before the text was written, for example by a reader who had seen no draft. A fault in an existing rule that such a reader found is counted here too. Count it under L next time.
- **D:** While writing, by the author or an automatic check.
- **R:** By an independent reader before the text was on main.
- **L:** After the text was on main, by a later audit, challenge, evaluation or other work.
- **O:** The owner noticed it first.
- **N:** No problem was found, as in the record of an approval or an experiment.
- **U:** The record doesn't say.

```
First  URNLRLLRRR LNLLLLLLRR LRNLLLRLLN LLLLNLNRLU LLLDULLLRL LLNNLDLLRL LDLLLLLLLD DLLLLLLLLL LLLBDLLLDL RLLLRRRLLL LLLULLLLLL DDLLBLLLDL LLLUBULBLL RLLLLNLLLB RBBLLLBBLL BBBLLLULLU BUBLLBDLDL LLOLLDDLLL L
Second URNLRLURRR LNLLRLRLBR LRNLRLBLLN RLRLNLNRLL LDLDLLLLRR NLNNLULLRL LULLLLLLLD LLLLLRLLLN NLLBULLLDL RLLLRRULLL LDLLLLLLLL DLLLRLLLNL LLLUBRLRUL RLLLLLLLLB RBBLRLRBUL BBBLLLULLU BUBLLBLLLL LLOLLLLLLL L
```
