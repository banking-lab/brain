# Where a release comes from

Draft for owner review · 2026-12-31 · Apply the shared evidence and failure rules in [[Business-Specifications]].

A release acts with every right of the bank that runs it. A false one can send money, hide a booking and sign in the bank's name. SYS-06 in [[Bank-Installation]] asks a bank to check before an upgrade that the release is the one that the vendor published. This note says what proves it, also at the first installation and at a payment service, and what happens if the proof fails. It also says how a service changes its release while payments wait. Nothing here is approved. Sources and limits are in [[Release-Origin-Evidence]], and public cases in [[Release-Origin-Cases]].

**No part of the first release.** These rules count only in a run that declares them. A run can declare REL-01 to REL-06 alone. In a run that declares them, REL-07 to REL-10 take the place of the first sentence of SVC-05 and of point 1 of **The end** in [[Service-Setup]], as far as these forbid another release within a run. Everywhere else SVC-05 stands: a service that needs another release needs another run.

**The main idea.** A signature shows who released a file. It does not show that the file is harmless, and a thief with the key can sign too. The vendor gives every bank the same files, as [[Decision-Log]] says, so two parties that compare what they received notice a file that was made for one of them only. Against a fault that the vendor itself has built in, neither helps. Then the bank must notice it, stop and start from a clean copy.

**Words.**

- The *vendor* is whoever publishes the software. For the software of a service this can be somebody else.
- A *release* is everything that the vendor publishes under one version: the server programs, the command line tool, the packages for other programs and the user interface.
- The *check value* of a file is a short number computed from its content. If one character changes, it changes.
- The *release key* is the key with which the vendor signs. It signs no payment message and is none of the keys in [[Signing-Keys]].
- The *release list* is a list that the vendor publishes and signs with this key. It has a number and a last day. It names each release with its version, day, files and their check values, and says which ones are withdrawn.
- The *second path* is the one of [[Signing-Keys]]. For the vendor it is a contact that was recorded before and that does not come from the release or from a message about it.
- *Two people* are two administrators of a bank, or two people of a service under SVC-04. At least one of the two neither asked for the release nor fetched it.

| Rule | Condition | Proposed decision |
|---|---|---|
| REL-01 | A bank or service wants to install software of a vendor for the first time | Take the release key from two ways that do not depend on each other or on the release. Follow **The first trust**. |
| REL-02 | A bank or service has received a release, for a first installation or an upgrade | Two people check it before anything from it runs. Follow **The check**. |
| REL-03 | A program of the vendor starts, or a file of it may have changed | Run only what was checked. Follow **What runs**. |
| REL-04 | A check of REL-02 fails, or one of them cannot be made | Install nothing. Follow **If the check fails**. |
| REL-05 | There is a reason to think that a running release is false or was changed | Stop everything that it can reach and start again from a clean copy. Follow **A false release that runs**. |
| REL-06 | The vendor changes its release key, or the key is lost or in other hands | Accept another key only as **Another release key** says. |
| REL-07 | A service wants another release within a run | Choose a time at which no payment misses its window, and agree on it beforehand. Follow **Before a service changes**. |
| REL-08 | The time for the change of a service has come | Follow **The change**, one step after the other, and open only when both lists agree. |
| REL-09 | The new release of a service fails, or the time is up | Go back while that is still safe. Follow **If the change fails**. |
| REL-10 | The service that changes its release is the instant one | Follow **The instant service** in place of the times in the other parts. |

## The first trust

1. The bank gets the check value of the release key in two ways. One is the written contract, or a person at the vendor whom the contract names. The other is a public place of the vendor, or another bank or service that uses the key already. If both ways lead to the same place, they count as one.
2. The file that carries the release proves nothing about its own key. A key or an address that comes with a release is never the first proof.
3. Two people compare both values and record the key, both ways, the names and the time. This happens before the installation, so there is no store yet. The bank keeps this record, and that of the first check, outside the machine that it installs. Once the store runs, both are entered once like any other event, in the store and then in the outside record. An entry that stood only in the outside record would make the store look like an older copy under LAU-06.
4. If the two values differ, no key counts, and nothing is installed. The bank asks the vendor by the contact in the contract.
5. SYS-01 follows only after REL-02 has passed. A false release would otherwise see the proof with which the first administrator starts.

## The check

The check runs on a machine that reaches neither the store nor the keys of the bank, with a tool that is not part of the release. Two people see all of these points and record them with the check values, the list number and the time:

1. *Signature.* The release list is signed with the key of REL-01 or REL-06.
2. *List.* Its last day has not passed, and its number is not lower than the highest that this bank has seen.
3. *Files.* Every file that came is on the list under this version with the same check value, and no file on it is missing. An extra file fails the check too.
4. *Version.* The list does not call the release withdrawn. It is newer than the one that runs. An older one runs again only on the way back below. If the list withdraws the release that runs, that is a report under FIX-01, and under REL-05 if anybody doubts that it is genuine.
5. *The same as elsewhere.* The bank asks one other bank or a service over the second path for the number of the list and the check value of the release that it fetched itself. It need not have installed it. The values must be the same. If a list at one of them has a higher number, both fetch the newest list and compare again. A service asks a bank or the other service. Whoever is asked needs the release key of this vendor, and takes it under REL-01 if it does not have it yet.

*The way back.* For files that were checked before and kept, only the check values are compared with the record of that check. SYS-07 decides whether the older release may run, and at a service REL-09. If it was withdrawn since then because of a fault, FIX-05 decides too. If somebody doubts that it is genuine, REL-05 does.

The bank keeps the checked files, the list and the record as long as it may go back to this release and as long as OPS-05 asks. When the files reach the machine on which they will run, the check values are computed again there and compared with the record. The check of the store and of the message version under SYS-06 follows. This check does not replace the tests of LAU-03, LAU-04 or FIX-05. [[Coverage-Matrix]] cannot list FIX-01 and FIX-05 for REL-02, because both build on SYS-06, and SYS-06 builds on REL-02.

## What runs

1. At every start the part of the machine that starts the programs compares each file with the record of REL-02 first. That part does not belong to the release, because a false program would call itself genuine. If a value differs, the program does not start, and an alert goes out.
2. The bank also compares all files once on every open day while they run, with the same part. The day is a proposed value.
3. Nobody changes a file of the release on the running machine, also not to mend a fault quickly. Each mend is a release of its own and passes REL-02. The bank's name, limits and flags are its configuration under CFG-01 and no part of the release.
4. If the record cannot be read at a start, nothing starts, and the bank stays closed as LAU-06 says for the outside record. A program that runs already goes on, and the comparison is made once the record can be read.
5. A difference on a running machine is a reason under REL-05. It is not mended by copying the right file over it, because that would remove the trace.

## If the check fails

1. *Nothing from it runs,* not even to see what it does. The release that runs goes on. If the check fails before the first opening, the bank does not install and does not open.
2. *Something is wrong.* The signature, a check value or the number of files is wrong, the release is withdrawn, or two parties hold different values. The two people keep the files apart, record what differs and tell the vendor over the second path at once. They tell the other banks and the services on the same day. A party whose files match the signed list goes on, because the file of the other one may only be damaged. If the files at both match a signed list and still differ, two lists are signed with the same key. Then whoever runs one of these releases follows REL-05.
3. *Something is missing.* There is no valid list, no answer from another party or no working tool. This says nothing about the files. The check stays open with an owner, and is made once the missing part is there. Time that passes never counts as a passed check.
4. *Another file.* If the vendor sends the release again, every point is checked again. The same file with the same failure is not tried until it passes.
5. *Under pressure.* A repair that is urgent gets no shorter check. The function that has the fault stays off under FIX-02, and people do the due steps. If the last day of support passes meanwhile, point 6 of **Repair and opening** in [[System-Faults]] applies.

## A false release that runs

A reason is enough, such as a word of the vendor, a difference under REL-03, another value at another bank or a program that contacts a stranger.

1. *Stop.* A false release can reach everything, so the smallest part under FIX-02 is the whole bank. One administrator suspends it at once under SYS-02. If the software does not obey, the person who runs the machine cuts its connections and leaves it switched on. Nothing on it is erased. FIX-01 opens the fault case.
2. *When only the key is in doubt.* If the vendor's key was stolen after the check of the running release, and this release still matches the list of that time and the value at another party, the bank goes on. It accepts no other release until REL-06 is done. If the time of the theft is not known, the bank closes under point 1 and compares. If another party holds the same values, and the vendor confirms them over the second path, the bank opens again without points 3 to 5. If not, all of this part applies.
3. *Keys and logins.* The bank reports each of its signing keys that this release could use, as KEY-05 says. The other side therefore pauses it, and KEY-06 decides about what was signed since the installation. Under KEY-06 the bank says which waiting items it really sent. Its own records of this time are no proof, so it asks the customer first. An item that is not confirmed by its last window is rejected, and SCT-04 applies. Every other secret that the release could read is replaced, such as its access to the identity provider. The rights of employees and the logins of customers are compared with the outside record before they count again.
4. *Clean copy.* The bank starts again on another machine with a release that passes REL-02 and that nobody doubts. It takes no program from the old machine. It uses the newest store, as SYS-07 asks, because later records are never dropped. If no such release can read this store, the bank stays closed until the vendor publishes one that can.
5. *Look back.* The open time of FIX-03 begins with the installation of the false release, or with the last comparison under REL-03 that was right if a file was changed later. For this time an entry in the store or in the outside record is no proof by itself, because the false release wrote both. The bank compares it with what customers, other banks and services hold. What the outside record held before this time counts. FIX-04 corrects, EXC-07 pays back what nobody ordered, question 162 in [[Owner-Choices]] asks who bears a loss between two banks, and DLK-01 decides about data that may have left. If the release could read reports about a wrong inside the bank, the person who takes them hears it at once, because the name of a writer may have come out.
6. *Due steps.* What needs neither this software nor a key goes on at once, such as blocks, freezes, reports of customers and answers over the second path. A step that needs one of them, such as a Return, cannot leave. It is done at once after the clean start and the new key. If its last day has passed by then, the record says so, and the money is still owed. No period stops.
7. *A service.* If the false release runs at a service, two of its people close it at once, or one of them if the other cannot be reached. Its records are in doubt. In a run that declares [[Service-Recovery]], SVR-02 begins with a clean copy. In every other run the service stays closed, as SVC-03 says of a lost store. In both the service reports its own keys under KEY-05. For messages since the installation of the false release, point 7 of **Messages under a stolen key** in [[Bank-Keys]] comes before the words of **The store** that a settlement ID or a statement still counts, because the false release may have written it.
8. *Telling the authority.* For a real bank this can be a failure that it has to report. The part **Telling the supervisor** in [[Data-Leaks]] holds what the lab does.
9. *Opening.* The bank opens when FIX-05 is met, its new keys have passed the link check, and two administrators have confirmed the lists of step 5.

## Another release key

1. *A planned change.* The vendor names the new key in a release list that the old key signs, with the day from which it counts. Two people also confirm its check value over the second path. Only both together make it count.
2. *Two keys.* From its day the new key alone signs lists. A bank removes the old one after it has taken the first list that the new key signed. The numbers of the lists go on without a new start.
3. *Lost, stolen or in doubt.* A list signed with the old key counts no more from the moment of the report, also if it names a new key, because the thief could have written it. The new key needs the whole of REL-01 again. A report is enough for this. No proof is asked first.
4. *Releases of the old key.* A release that was checked before the theft stays usable, also as a way back. Its check values in the bank's own record count and no longer the signature. If the time of the theft is not known, it needs the comparison with another party again, and the vendor confirms its values over the second path.
5. *The vendor is gone.* Then no key and no release follows. The bank goes on with what it has, as SYS-10 says, and point 6 of **Repair and opening** in [[System-Faults]] applies.

## Before a service changes

1. *Who.* Two people of the service decide and check the release under REL-02. If the service has a second place that can run it, the checked files stand there too before the change. A bank does not change its own release on the same day, so that a link that fails has one possible cause.
2. *When.* The ordinary service changes on a closed day of its calendar. The change begins after the statements of midnight have been sent and ends before the next midnight. No window falls into this time, and both statements of the calendar day are still made under SVC-06.
3. *Notice.* The service tells both banks the day, the hours and the version at least ten open days before, a proposed value. Both confirm that they are ready. If one does not, the change is put off.
4. *Rehearsal.* The new release has passed the steps of LAU-03 that the change can touch, in a run of its own with invented data. This includes reading a store of the old release with a waiting item, an isolated item, a request to cancel, an item with a result whose delivery is not proven, and an item that already settled. If the message version changes too, CHG-01 to CHG-07 in [[Outside-Changes]] come as well.
5. *No open doubt.* A line of a statement on which a bank and the service differ puts the change off. Money that waits in a queue does not.
6. *Urgent.* A repair of a fault that does harm waits for no closed day and no ten days. The service closes and tells the banks at once by the second path. From this word both banks count the link as off, and a new order gets ROUTE_UNAVAILABLE. The repair still has to pass REL-02 and the rehearsal.
   - If the repair is ready and the service can open again before midnight, it changes on the same day. It then runs the windows that it missed on this day, as **A window that the service missed** in [[Clearing-Settlement]] says. Waiting would do harm, because after midnight each item whose last window was on this day is rejected.
   - If not, it changes as soon as it can, and turns back in time to be open at 08:30 on an open day, a proposed value.
   - Within five open days, a proposed value, two people who did not decide the change look at it again and record whether it stays.

*Orders and items during an announced change.* The announced hours are no outage. The banks leave the flags and the link on and take orders as usual. An order that is placed on a closed day counts as received on the next open day at 09:00 (SCT-02) and is not sent before that. From the announced beginning until the opening the banks send no item at all, also no money that goes back. If the change is not over at 08:30 on the next open day, both banks count the link as off from then on, and a new order gets ROUTE_UNAVAILABLE.

## The change

1. *Stop.* The banks have stopped sending. The service takes no item, answers no question and signs nothing. It brings what it has begun to an end or records where it stopped. An item that got no receipt is not sent again for that reason. The bank asks for it after the opening under SCT-21, or for a Return under SCT-06, and what these rules say decides, because a second copy could pay twice. A question may be sent again with the same ID.
2. *List.* The old release writes a list from its records: the position of each bank, the waiting items in their order with their last windows, the isolated items, the requests to cancel, each result or other message that waits for its delivery, the banks that take part, the number of the last statement for each, and the last number of a record. In a run with disputes, it also holds each dispute message with its state and times. It also holds how many message IDs, results, settlement IDs and funding IDs the service knows, with one check value over all of them in a fixed order. Without this an item that had already settled could get lost without a sign, and its repeat would settle again. The service keeps an unchanged copy of the store.
3. *Start.* The new release takes a higher number for its start, as point 2 of **The store** in [[Service-Setup]] says. From then on every exit, the store and the second place refuse the old one. The steps of the change are recorded in the second place apart from the numbered records. The two numbers of the last record therefore stay equal, also after a way back.
4. *Compare.* The new release writes the same list before it does anything else. Two people compare both. Every line must be the same. A missing line is never read as none or zero.
5. *What stays.* Every item keeps its ID, its time of receipt, its place and its last window. The same item or question again gets the same result as before. A result that was stored is delivered again and not made again.
6. *Banks.* The service passes the link check of LAU-04 with each bank. It then delivers each stored statement and notice that this bank has not confirmed yet. It tells the bank its position and the number of its last statement, and the bank confirms that both are what it has.
7. *Open.* The service opens only when point 6 is done with both banks, because every payment needs both. Two people of the service confirm the opening and tell both banks. If the link counted as off, it counts as on again from this word. The next statement carries the next number. Its first position is the last one of the old release.

A bank that has no result during the change goes on as SCT-21 says. The missing answer is no result, and the bank does not send the payment again.

## If the change fails

1. *The turning point.* The service declares beforehand the time at which it turns back if it is not open. It leaves enough time to start the old release and to check the links before the next midnight.
2. *Going back.* As long as the new release has done nothing but the steps above, the old one starts again from the unchanged copy with a number above that of the new one. It writes its list again, and steps 4 to 7 of **The change** follow. Its files need only what **The check** says about the way back.
3. *Too late to go back.* Once the new release has taken an item, given a result or sent a statement, the copy is out of date. The copy is then never used, because it could settle a payment twice. The service repairs the new release or uses an older one that can read everything since. Until then it stays closed.
4. *Neither works.* If no release is open at 08:30 on the next open day, both banks are told, and the link counts as off. The service runs the windows that it missed on this day when it is back before midnight. What a payer and a payee are owed meanwhile is in SCT-07, SCT-14 and SCT-18.
5. *Closed at midnight.* If the service is closed at midnight, no statement of that midnight is made later. The next one covers the time, and the bank's cut follows BOK-07 until then. [[Service-Recovery]] says the same. It adds to SVC-06, which is approved.
6. *Lists that do not agree* are no reason to go on, also if the sum of the positions is right. If the old release shows the wrong list too, its records are in doubt, and SVC-03 applies, or SVR-02 in a run that declares it.

## The instant service

It works at every hour, so it has no closed day. The proposal is a short announced pause. The approved rules of [[Service-Setup]] are for the ordinary service. A run that declares REL-10 therefore gives the instant service people, a start, a store, a second place and the statement of midnight in the same way, as **The instant service** in [[Service-Recovery]] does.

1. The pause is at most 30 minutes long and begins at 03:00 in Brussels, both proposed values. The banks are told ten open days before, and they tell their customers at least two open days before, on the page where an instant payment is ordered.
2. At its first instant both banks switch the way off for new instant orders. An order then gets ROUTE_UNAVAILABLE at once, and never becomes an ordinary payment by itself. The service rejects at once a new original that reaches it later.
3. What the service had already taken goes on to its own end under CLR-03 to CLR-05. Each item has its result by T + 7,000 ms at the latest. The old release takes no new original, but it passes on results and proofs of a credit until T + 10,000 ms of the last item. Only then it stops. If it stopped earlier, a payer could get money back for a payment that succeeded. INS-18 applies at T + 10,000 ms as always.
4. A question under INS-10 or INS-24 and a proof of a credit under INS-23 whose delivery is not proven are sent again with the same ID after the pause. Money that goes back is not sent during the pause. If it was sent before and has no receipt, the bank asks for it after the pause and does not send it again.
5. Steps 2 to 7 of **The change** follow. If the link check with one bank fails, the service is not open.
6. If the service is not open after 20 minutes, it turns back under step 2 of **If the change fails**. If it is not open after 30 minutes, the banks tell their customers that instant payments do not work, without naming an end that nobody knows. Ordinary payments go on.
7. An urgent repair waits for no ten days and not for 03:00. The service closes at once, and points 2 to 6 follow without the notice. The banks tell their customers at once. Point 6 of **Before a service changes** says who looks at it later.

## Questions for the owner

[[Owner-Choices]] holds them with a suggestion each. Number 160 asks what proves that a release is genuine. Number 161 asks whether the instant service may pause for a change. Number 162 asks who bears a loss between two banks after a false release or a mistake in the records of a service.

## What stays open

- **A bank that never confirms.** One bank can put a change of the service off again and again. Nobody has decided who ends this.
- **The vendor's own house.** How the vendor builds, tests and signs is outside these rules, and so are the parts that it takes from others. The bank can only ask.
- **Which versions work together** is question 62 in [[Owner-Choices]].
- **Real law.** The lab is no bank. A real one has duties on software from outside, on reports of failures and on contracts with its providers that were read only in part, see [[Release-Origin-Evidence]].
