# Operational evidence rules review

29 December 2026. Scope is OPS-01 to OPS-09 in [[Operational-Evidence]]. This is a documentary review by agents. Nothing was executed. The review itself gives no owner approval, legal conclusion or builder release.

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

Two evidence corrections accompany these. The S210 entry in [[Observability-Research]] now separates the source from a lab inference. [[Operational-Evidence]] now names the S079 provisions it relies on. Dependencies were added for OPS-03, OPS-04, OPS-05, OPS-07 and OPS-08.

## Findings on the corrected text

The second reviewer withheld a pass until these were fixed. Two were flaws in the first corrections. An inclusive deadline could be both met and missed, and a recurring fault could stay silent. The others concerned alert timing between evaluations, how current the independent count is, disposal records that hid a wrongful deletion, precedence between event states, overlapping burn windows, extra creation contexts on resubmission, a missing successful export and the disposal clock after a hold. Eight smaller points were also corrected.

A recheck then found two more gaps. A void number could hide a lost refusal, and a history deleted back to the last independent count still looked complete. After those fixes the second reviewer passed the set.

## Third and fourth reviews

The first pass was withdrawn on the same day. A third reviewer, who had proposed none of the wording, wrote down the correct behavior for crashes, lost replies, paired failures, exact boundaries, missing evidence and concealment before judging the text. That exposed three blocking gaps.

| Rules | Blocking gap | Correction |
|---|---|---|
| OPS-08 | A proven miss could be counted as unknown and never page | Define good, known miss and unknown by what the evidence proves |
| OPS-08 | Payments not yet due had no defined place in burn alerts | Burn windows hold intents by objective time and count only those due |
| OPS-05 | The disposal period and the block on unknown hold status could both bind | The block prevails for that item, with a catch-up period and an alert |

None of the three sentences was in the original draft. Earlier corrections had added them, and one followed wording the second reviewer proposed. The first reviewer had worked from the old text. The second had not derived expectations before reading the corrected text.

The third reviewer passed the fourth version. A fourth reviewer, new to the rules, still found that a hold placed late could erase a missed disposal deadline. Later versions fixed this and the material points, partly by removing detail. OPS-01 now leaves client answers to the rules that own them, including the shared identity sequence in [[Message-Contracts]]. Approving these rules approves none of those answers.

## Life cycle reviews

The fourth reviewer passed the sixth version at revision `36df8077…`. Two readers in a separate blind test then pointed to two gaps, and both were real. An alert that was delivered but never acknowledged went no further. Evidence could expire and be deleted while its case was still open.

All four reviews had asked whether the sentences agree. None had asked what happens next to each object. Three new reviewers therefore first wrote down the full life of every alert, fault, attempt, record, hold, case and run, including what happens when nobody responds or a period expires. They then walked each life through the rules. They proposed no wording.

| Rules | Blocking gap | Correction |
|---|---|---|
| OPS-03 | An unreachable first recipient stopped all escalation | The limit runs from the first attempt to send |
| OPS-05 | An alert about late disposal was itself a hold that prevented the disposal | Work that only waits for disposal holds no evidence |
| OPS-05 | That exemption then released the evidence needed to investigate a wrongful disposal | Such an investigation is a hold and covers the access and hold history |
| OPS-08 | Orders stuck before a decision raised no alert until the window closed | A declared decision limit starts a fault |
| OPS-08 | One lost attempt could close or keep open the alert for all others | A proven loss leaves the list and stays reported |

Only the fourth gap was in the text that had passed. The others came from corrections made after the blind test. Patching sentences kept producing new ones, so the life of an alert became one short section with two kinds of fault. The remaining points then closed.

## Result

Two of the three passed the corrected set. Four smaller points were then corrected, and one of the two passed that exact version on 29 December 2026 for OPS-09 and its eight prerequisites at this readiness revision. That last check read every change and relied on the same reviewer's full reading of the unchanged text.

```text
OPS-09 cb51dc360f8b968603458e8744dd1b1591916f30cb8c67b5a4b8ca8fe3fa3a88
```

One limit is accepted and stated. Attempts or overdue items that join an alert already acknowledged can wait up to one resolution limit before anyone is alerted again.

The pass covers the consistency of the rules, settings and public cases, and agreement with SCT-07, SCT-18, REC-01, REC-02, REC-07, REC-08 and CFG-07. Earlier reviewers checked the regulation text and the technical sources. The life cycle reviewers did not, and the cited claims have not changed since. All reviewers were agents. The owner approved the set at this revision on the same day and left the settings open. [[Decision-Log]] holds that decision. `python3 -B scripts/research.py --ready OPS-09` prints the current revision. If it differs, this result no longer applies.

## Choices for the owner

The rules require these values to be declared and make a dependent verdict inconclusive without them. The suggestions are proposals only. The settings table in [[Operational-Evidence]] is the complete list. It also covers the events that start and end the latency objective, the alert resend interval, spread between runs and separate equality choices.

| Choice | Suggestion | Main trade-off |
|---|---|---|
| Work that stops when decisions cannot be recorded | Stop new customer instructions and continue duties already owed, with an alert | Stopping reduces availability. Continuing risks decisions that cannot be reconstructed |
| Meeting an objective or overhead ceiling exactly | Pass | Failing is stricter but surprises readers of a stated target |
| Alert when only unknown items reach the threshold | Lower-priority alert with prompt investigation | Paging catches more but adds noise |
| Retention, disposal and catch-up periods, and copies | Set with the run plan after checking applicable law | GDPR, payment, accounting and national retention law were not reviewed |
| Alert recipients and the limits for acknowledgement and resolution | Set before the run, with at least two recipients | Short limits add noise. Long ones delay a large fault that joins an open alert |
| Follow-up after run close and the role that then takes over | Continue until the last disposal is due where practical | A shorter follow-up leaves later disposal to the named role |
| Observation interval, decision limit, heartbeat limit, independent count lag, objective and overhead values | Set per workload before the run | No examined source fixes a value for this lab |

## Limits

A pass by one reviewer is not proof of completeness. Each new reader found something the previous one missed. The reviewers checked the consumers named above. For the FX, MAD, BKS, ADP and MSG consumers they read only the matrix rows and [[Message-Trials]]. Several technical sources were compared by passage, not in full.

EUR-Lex returned no text. The acts were read from the EU Publications Office under the same CELEX numbers. Article 12(2)(b) of Delegated Regulation 2024/1774 refers to Article 24 for anomalous activities, although Article 23 covers them. The printed text is unchanged. Recheck the rolling technical pages at their registry dates. A later edit to a rule, case, mapped source row or its citing note needs renewed review under [[Definition-Of-Ready]].
