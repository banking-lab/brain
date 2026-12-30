# Bank start evidence

Checked 30 December 2026. Question: what must a bank have shown before it opens and sends its first payment? See [[Bank-Start]] for the proposals and [[Bank-Start-Cases]] for the public cases. The lab is no bank, so these texts guide the proposals and oblige nobody here. All sources were already in [[Source-Registry]]. Their rows there name what was read first.

| Source and locator | Finding | Limit |
|---|---|---|
| S613 Regulation (EU) 2022/2554, Articles 12(2), 24 and 25 | A bank sets up a backup and tests its procedures for backup, restoration and recovery at intervals. A bank that is no microenterprise has a programme of tests, which can hold tests from end to end and tests of cases. Independent people do them, from inside or outside the bank | No text here asks for a rehearsal with other banks. Only securities depositories and central counterparties must look for weak points before each new use |
| S614 Delegated Regulation (EU) 2024/1774, Articles 8(2)(b)(v) to (vii) and 16(5) | The bank writes down how systems in real use are kept apart from those for development and tests. Test systems hold no real data of people, unless the names are removed or replaced, or a short exception was approved | Says nothing on joining a payment system |
| S633 TIPS User Testing Terms of Reference, version 1.2, points 2.1 and 2.2 | A participant first shows that it can communicate, then runs named test cases in a separate environment. A central bank looks at the evidence before the participant can use the real system | Instant payments at one service. Read for [[Bank-Keys-Evidence]] |
| S634 TIPS certification test cases, version 1.3.00, sections 1 and 2.1 | Cases for sending, accepting, a recall and an investigation. A participant can be certified for receiving first and for sending later | The section names no case with a wrong key |
| S618 PostgreSQL 18, section on timelines | After a recovery to an earlier point a database marks a new history, so that later records do not overwrite the first one | It cannot know what another bank has already seen. No technology is selected |

**What follows.** The practice of S633 and S634 supports a separate rehearsal and a permission for each direction. The step with a wrong key, the confirmation by three sides and the comparison of store and outside record at every start are additions of the lab. A bank that stays closed with an older copy meets no duty to recover. That is a limit of the first release and is named as a legal risk in [[Bank-Start]].

**Not searched.** The conditions under which a real clearing service admits a bank, and what a supervisor asks before a new bank opens.
