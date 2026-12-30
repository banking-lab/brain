# Clearing rules review

30 December 2026. Scope is CLR-01 to CLR-08 in [[Clearing-Settlement]] with their cases in [[Clearing-Cases]], and CFG-02 in [[Bank-Configuration]], which they need. This is a documentary review by agents. Nothing was executed. The review itself gives no owner approval, legal conclusion or builder release.

## Why this set

A readiness check over all rules on 30 December showed no other complete group without an open gap on which so many rules depend. More than 100 rules build on it, directly or through other rules. Its other prerequisites are OPS-01 to OPS-09 and the message rules, which the owner approved on 29 December.

## Method

One agent followed payments through the earlier text and found 15 gaps. The note was then rewritten. Two readers who had seen no earlier version followed payments, outages, crashes, cancellations and Returns through the new text, one after the other, and recomputed every case. A third reviewer compared each claim about the outside world with its source. All four worked without editing. Some corrections use wording that a reviewer suggested. The text was read again after every correction, until neither reader found anything that must be fixed.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| Last window | The service had to know when the customer's bank counted the order as received, but nobody told it | The sending bank names the last window |
| Return in the queue | A Return that could wait blocked a payment that could not | On its last window an item can pass one that may wait |
| Return without cover | It could block the queue for ever or end as a rejection of the original | The attempt ends, the original stays settled, and the bank can try again |
| Outage | No answer for a missed or interrupted window | Missed windows run on the same day only |
| Lost notices | No answer for a lost rejection | Every notice is stored with its result and repeated |
| Used message ID | A second message with other content could be answered like a rejection of a settled payment | It is closed without effect, and never as a rejection |
| Money going back twice | Two Returns for one payment could both settle | At most one can be open or settled |
| Restart of the instant service | The order of the steps decided which payment settled | One fixed order |
| Funding | No rule said who may add money | Only events that the run declares |
| Sources | The text hid that a real service cancels unsettled payments at the end of the day | The text says so and names the choice of this lab |

## Result

Both readers passed CLR-01 to CLR-08 and CFG-02, and the source reviewer passed the claims. The result applies to this readiness revision of CLR-08, which covers the other seven rules, CFG-02 and all prerequisites.

```text
CLR-08 a097b7cd1584f584a01ce4b5f0a03350d0ecab5ea7ba7103664d283385ece28b
```

`python3 -B scripts/research.py --ready CLR-08` prints the current revision. If it differs, this result no longer applies. On 30 December the owner renewed the approval at a new revision without a change of words, and later that day once more, see [[Entry-Rules-Review]] and [[Ordinary-Payment-Review]].

## What the owner should know

- **Outage over midnight.** If the ordinary service is down past midnight, payments on their last day are rejected although there was enough money. The customer must order again and the payment is late. Money that arrives on the same day after a missed window does not count for that window, so a payment on its last day can be rejected then too.
- **Small before large.** On its last day a small payment can pass a larger one that may still wait. It can use money that the larger one needed.
- **BE goes first.** FR can use money that it gets from BE in the same window, never the other way round. A payment of BE can therefore fail for lack of money that arrives seconds later.
- **Lost acceptance.** If the instant service crashes before it has recorded an acceptance, and the answer does not come again in time, a good instant payment is rejected. The alternative could settle a payment that the customer's bank has already given back.
- **Late Return.** A bank without enough money at the service can miss the limit of three days that the scheme sets for a Return. The payment stays settled, and the customer waits for the money.
- **Switched off.** Money going back passes even when payments in that direction are switched off. Accepted payments also go on.
- **Nobody moves money by hand.** Banks cannot move money between the two services, and only the plan of a run adds any. TIPS, a real instant service, lets banks move money in and out (S053).
- **Inventions of this lab.** The three windows, the order of the queue and the fixed order of the banks do not describe a real service.
- **Isolated payments.** A payment that is set aside for a check, for example because its messages conflict, has no time limit. It waits until two operators decide or, in the ordinary service, the sending bank cancels it. If its last window passes meanwhile, it is rejected even when it was valid.
- **CFG-02.** An approval includes it. It says that a route is open only if both banks are switched on for the same service and the link works. Its source gives only background, so it is a choice of this lab.

## Known limits

- The rules say what a service does. When a bank sends an item, what it books and what it tells its customer stand in drafts, see [[Ordinary-Transfers]] and [[Instant-Transfers]].
- [[Instant-Transfers]] still says that a rejection goes to both banks. Under these rules the receiving bank hears of it only if it was asked and gave no valid answer in time. The draft must follow before it is offered.
- The source reviewer could read the page S161 only through a page reader. A reader of the rules opened it directly.
- S045 and S161 describe one real service in general terms. No rulebook of that service was read.
- [[Clearing-Settlement]] and [[Bank-Configuration]] keep the heading of a draft, because an edit would change the revision.
- Approving this set does not approve CFG-01, CFG-03 or CFG-04.
