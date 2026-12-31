# Bank setup review

30 December 2026. Scope is SYS-01, SYS-02, SYS-05 and CFG-07 in [[Bank-Administrators]], KEY-01 to KEY-03 in [[Signing-Keys]] and INF-01 in [[Account-Contract]], with their cases in [[Bank-Setup-Cases]]. These are eight rules. This is a documentary review by agents. Nothing was executed. The review itself gives no owner approval, legal conclusion or builder release.

## Why this set

[[First-Release]] needs these rules, and none of them reaches an open gap. They stood in long drafts, where a later edit of any other rule would have undone an approval. CFG-04, CFG-06, ACC-08 and ACC-09 were planned for the same step. This set does not need them, so they are left out.

## Method

A reader followed an empty bank to its second administrator, a changed setting and a confirmed key, broke each step and recomputed the cases. A second reviewer compared the claims about the outside world with their sources. A third read the full difference and the links to approved text and to the drafts. All worked without editing. The text was corrected after each reading until nobody found anything that must be fixed. Some corrections use wording that a reviewer suggested.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| First steps | An accomplice entered as reserve approver could approve everything before anybody checked | The last decision maker checks first. A wrong name voids the whole step |
| Settings | Two approved versions could count at the same time | Each version names the one that it follows |
| Suspension | Nobody said what happens to waiting, sent and arriving payments | New orders are refused, accepted ones wait, and what was sent is booked |
| Missing administrators | Two people could take over a bank while its administrators were on leave | The reason is recorded first, and a short absence is none |
| No key | A payment could be debited and not signed | The link counts as closed for sending |
| Isolated instruction | The bank could send it again, against an approved rule | It is confirmed over a second path and never sent again |
| Who confirms a message | Administrators could confirm a payment | Only operators of the case can |
| New key | It could never be used, because even its check needed a key in use | The check is the one exception |
| Contract | Items of the law and the legal risks were missing | Added, with the limits below |

## Result

All readers passed the text. The reader and the reviewer of the full difference each read these revisions at commit b58d886. The reviewer of sources passed them at 151a915. After that no claim about a source changed, except for one line of the evidence note that this reviewer had suggested. KEY-03 covers seven of the rules and INF-01 itself.

**Later on 30 December 2026** the owner supplied the French order in force. INF-01 was completed with it, so the result for INF-01 below no longer applies. It needs a new review and approval. The result for KEY-03 stands.

```text
KEY-03 e46191f6d5613b3e7ff340d7d01e19736931dbbec9b24f5aa94be28cbed16adb
INF-01 b48e182f9099aec0e82ab335394f847ac1028c5d4b043cf211c51777a5193a05
```

`python3 -B scripts/research.py --ready KEY-03` prints the current revision, and the same works for INF-01. If one differs, this result no longer applies to it.

## What the owner should know

- **Alone at the start.** One person can set up an empty bank alone. Others confirm most steps before it opens. European rules ask for an independent approval of every change, so this is a legal risk.
- **Alone in an emergency.** One administrator can stop a product or the whole bank at once. Starting again needs two people, and somebody else reviews each stop by the end of the next business day.
- **Nobody left.** Two people named in advance can appoint a new administrator, after a third person has recorded why.
- **Keys.** Each bank creates its own keys. A new key counts only after two people on each side have compared it over a second way.
- **A message with a wrong key** is set aside and not rejected, so the payer's money stays bound until people have settled it or the payment ends.
- **Contract.** All banks use one list of ten items. The present French order on its content could not be read, so the list is not proven complete for France.

## Limits

- The step that shows that a new link works, KEY-07, is still a draft. Until it or a part of it is approved, this set lets no payment leave.
- Opening a bank, the login service, a stolen key and a restored copy are drafts in other notes.
- No Moroccan text on information systems was read.
