# Operational evidence rules review

29 December 2026. Scope is OPS-01 to OPS-09 in [[Operational-Evidence]]. This is a documentary review by agents. Nothing was executed. It gives no owner approval, legal conclusion or builder release.

## Why this set

Impact and readiness reports show no open gap in these nine rules or their prerequisites. They depend on no account, entitlement or reconciliation rule. At review time 62 other rules in [[Coverage-Matrix]] depended on OPS-09, so an error here spreads widely.

## Method

1. A reviewer derived expected duties and counterexamples from the primary sources without seeing the draft.
2. The same reviewer then compared that result with the rules and cases.
3. The author checked the disputed source claims and corrected the draft.
4. A second reviewer, who had seen neither the first report nor the reasons for the changes, reviewed the corrected text.

The scoped automated review had reported no blockers before step 1. It checks that case tags exist, not that a case exercises each clause.

## Findings on the original text

| Rules | Problem | Correction |
|---|---|---|
| OPS-01 | A refusal lost in a crash left no sequence gap. Behavior with a full decision store was unstated | Bind the event to its transition and declare the store-failure setting |
| OPS-06 | A clock interval ending exactly at an exclusive deadline could pass or stay unresolved | State both comparisons and test four intervals |
| OPS-05 | Scheduled deletion could proceed while hold status was unreadable | Unknown policy, hold or scope blocks all deletion |
| OPS-08 | Exact equality, unfinished items and unknown items in burn alerts were undefined | Fix the calculation and declare the remaining choices |
| OPS-03 | Overdue items did not clearly alert, and suppression could hide an undelivered or new alarm | Alert on each new item and suppress only after recorded delivery |
| OPS-04 | Removal of the newest records was untested and lawful disposal looked like tampering | Compare an independent last sequence and use disposal records |
| OPS-07 | Unsampled events had no category and retries overlapped other counts | One state per event and separate retry counts |
| OPS-09 | A run could end before the unavailable collector caused any cost | Continue past queue capacity and retry expiry |
| OPS-02 | A valid-looking forged trace ID could pass a format check | Keep external context only as an untrusted link |

Two evidence corrections accompany these. The S210 entry in [[Observability-Research]] now separates the source from a lab inference. [[Operational-Evidence]] now names the S079 provisions it relies on. Dependencies were added for OPS-03, OPS-04, OPS-07 and OPS-08.

## Findings on the corrected text

The second reviewer withheld a pass until these were fixed. Two were flaws in the first corrections. An inclusive deadline could be both met and missed, and a recurring fault could stay silent. The others concerned alert timing between evaluations, how current the independent count is, disposal records that hid a wrongful deletion, precedence between event states, overlapping burn windows, extra creation contexts on resubmission, a missing successful export and the disposal clock after a hold. Eight smaller points were also corrected.

A recheck then found two more gaps. A void number could hide a lost refusal, and a history deleted back to the last independent count still looked complete. After those fixes the second reviewer passed the set.

## Result

The independent documentary review passed on 29 December 2026 for OPS-09 and its eight prerequisites at this readiness revision.

```text
OPS-09 0d0bbbd97975c3d621dd58e95520cc7000213fd8a410d5c6a1b20634e6447727
```

The pass covers the consistency of the rules, settings and public cases, agreement with SCT-07, SCT-18, REC-02 and REC-08, and the source claims listed in [[Operational-Evidence]]. Both reviewers were agents. The owner has not approved the set. `python3 -B scripts/research.py --ready OPS-09` prints the current revision. If it differs, this result no longer applies.

## Choices for the owner

The rules require these values to be declared and make a dependent verdict inconclusive without them. The suggestions are proposals only. The settings table in [[Operational-Evidence]] is the complete list. It also covers the window assignment event, spread between runs and separate equality choices.

| Choice | Suggestion | Main trade-off |
|---|---|---|
| Work that stops when decisions cannot be recorded | Stop new customer instructions and continue duties already owed, with an alert | Stopping reduces availability. Continuing risks decisions that cannot be reconstructed |
| Meeting an objective or overhead ceiling exactly | Pass | Failing is stricter but surprises readers of a stated target |
| Alert when only unknown items reach the threshold | Lower-priority alert with prompt investigation | Paging catches more but adds noise |
| Retention, disposal period and copies | Set with the run plan after checking applicable law | GDPR, payment, accounting and national retention law were not reviewed |
| Observation interval, heartbeat limit, independent count lag, objective and overhead values | Set per workload before the run | No examined source fixes a value for this lab |

## Limits

The second reviewer checked the consumers named above. For the FX, MAD, BKS, ADP and MSG consumers the reviewer read only the matrix rows and [[Message-Trials]]. Several technical sources were compared by passage, not in full.

EUR-Lex returned no text. The acts were read from the EU Publications Office under the same CELEX numbers. Article 12(2)(b) of Delegated Regulation 2024/1774 refers to Article 24 for anomalous activities, although Article 23 covers them. The printed text is unchanged. Recheck the rolling technical pages at their registry dates. A later edit to a rule, case, mapped source row or its citing note needs renewed review under [[Definition-Of-Ready]].
