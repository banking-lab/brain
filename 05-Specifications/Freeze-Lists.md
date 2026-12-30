# Freeze lists

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note follows a list of frozen names from its publication to the last settled alert: who watches for it, how the bank knows that it is genuine and complete, who is compared, what holds if it does not arrive or cannot be read, and how a name leaves it. What happens to a customer or a payment after a match is in [[Stopped-Payments]] and [[Account-Lifecycle]]. Sources and limits are in [[Freeze-List-Evidence]]. Public cases are in [[Freeze-List-Cases]].

**The lab uses invented lists only.** Every publisher, name and date in it is made up. No real list is ever loaded, because a real person could otherwise be compared with invented customers.

**Words.** A *measure* is the legal act that freezes a person's money or ends that. An *entry* is one person or body on a list, with other names, birthday, numbers and the act. A *file* is the copy of a list that a machine can read. A *version* is what the bank uses at one moment: all entries of all its lists, with a number and a time. *New entries* are the entries that were added or changed since the last version.

| Rule | Condition | Proposed decision |
|---|---|---|
| LST-01 | A bank starts, or a law about lists changes | The bank has every list of **Which lists**, each with its publisher, its two ways to hear of a change and the moment from which a measure counts. |
| LST-02 | A list can change at any hour | Look for changes as **Watching** says, on every day and at every hour. |
| LST-03 | A change was found | Make a new version as **Taking in** says. A measure counts from its legal moment and not from the arrival of a file. |
| LST-04 | A new version is in use | Compare as **Who is compared** says. |
| LST-05 | A list, a file or the comparison is missing | Follow **When something is missing**. |
| LST-06 | An entry was changed or ended | Follow **A name leaves the list**. |
| LST-07 | A list of MA changed | Report a match or a possible match to the commission at once, and every result within eight hours after the publication, also if nobody matched. Follow **The report of MA**. |
| LST-08 | Every day, once a year and after each change of the comparison | Test it as **Tests** says. |

## Which lists

| Bank | List | It counts from |
|---|---|---|
| BE and FR | Freezes of the European Union | The moment that the regulation in the Official Journal names (S340 paragraph 30, S069 question 161) |
| BE | Names of the United Nations Security Council | The moment at which the Council or its committee adopts the freeze (S756 Article 236) |
| BE | The Belgian national list | The day that the decree names. In the two decrees that were read it is the day of their publication (S726, S728). That this day begins at 00:00 is a reading |
| FR | French orders | The day on which the order enters into force (S340 paragraph 123) |
| FR | Names of the Security Council | The moment at which they stand in the French register. That holds until a regulation or a French order takes over, for at most ten open days (S340 paragraph 25) |
| MA | Names of the Security Council and the local Moroccan list | The publication on the site of the national commission. It is an order to freeze without a warning, say the guides of the commission (S755, S259) |

- FR's register holds French, European and United Nations names in one file. It is a help for the whole of FR and does not replace the look at the Official Journal.
- *The ten days of FR.* The last of them stands in **The list of dated steps** in [[Operating-Day]]. FR looks for the act that takes over on each of them. If none has come by the end of the tenth, FR asks the Treasury at once and does not lift by itself until it has an answer. This is a local choice with a legal risk, because the ground has ended by law. Compliance decides again on every calendar day.
- *Before the bank could know.* A measure at BE can count from a moment at which no text was public yet. A payment in between is recorded as in point 5 of **Who is compared**.
- MA does not use the European or French lists as its own. No text read makes them law there. BE and FR compare their side of a payment. Question 131 in [[Owner-Choices]] can change this.
- No bank uses a list of another country, such as that of the United States. At BE and FR a regulation of the Union forbids to follow some of those rules (S340 paragraph 111). For MA this is a local choice.
- A firm can deliver the files. The bank stays responsible, and the contract says that every list above is covered, how fast a change is delivered on any day and how the bank can check that (S340 paragraphs 102 and 110, S584 paragraphs 26 to 29).

## Watching

1. *Two ways.* For each list the bank gets the notice of the publisher and also looks at the publisher's page itself. The two do not depend on the same mailbox, firm or line.
2. *How often.* A program looks every 15 minutes on every day, a proposed value, because the law at BE and FR says “immediately” and gives no number. Every look is recorded, also if nothing changed.
3. *Who.* Each bank names a person and a deputy for lists. At any hour of any day two people for lists and one person of compliance can be reached at the same time. MA gives both names to the national commission, which asks for it (S259).
4. *Known before it counts.* A regulation can be published before the moment from which it counts. The bank prepares the version at once and compares it quietly. Nobody is stopped and nobody is told anything before that moment. Compliance hears of a match and has people ready. The stop begins with the first second of the measure. If the match also gives a suspicion, SUS-03 applies by itself.
5. *A press report or a rumour* is no measure. The person for lists looks at the official source.

## Taking in

1. *The text decides.* The file is a help. The European Commission itself says that only the Official Journal is authentic, and that a bank may not wait for its file (S069 question 161). If the text is there and the file is not, two people enter the new entries from the text within one hour, a proposed value.
2. *Is it genuine?* The file comes from the recorded address over a protected line. If the publisher gives a checksum, it must fit (S737). A file that somebody sends by e-mail is never used.
3. *Is it complete?* The bank checks that the file can be read to its end, that its date is later than the last one, and that it holds as many entries as the publisher says, or fits the checksum. If the publisher gives neither, two people compare the new entries with the text. A file without entries is never a valid list. A file that is whole but leaves out names is a valid one. Point 5 deals with the names that it leaves out, and its new entries are used at once.
4. *Added or changed names* go into the version at once and without a person. A wrong addition is found when its alert is settled, and a missing one can let money go.
5. *Missing names.* If an entry of the last version is not in the file, it stays until two people have found the act that ends it. A cut file could otherwise free a frozen person.
6. *A strange file.* If it adds more than 500 entries or raises alerts for more than one customer in a hundred, both proposed values, the person for lists looks at once. The entries stay in use meanwhile. Two people can take out an entry that the text does not hold. Its alerts then end as disproved.
7. *All at once.* A version replaces the last one as a whole. No comparison uses one half of each. Old versions are kept as long as the checks that used them.

## Who is compared

1. *New entries first.* As soon as a version is in use or counts, the bank compares the new entries with everybody in point 2. This is short. It then repeats the whole comparison. Both are finished, with every alert settled, on the same calendar day, as SUS-01 and SUS-02 ask. For a measure that counts or is found so late that the day ends first, the work goes on without a break. All times are recorded, and compliance decides on the next business day whether it was a serious failure. A change after the daily run needs a second run on that day.
2. *Everybody.* All holders of every account, agents, representatives, directors, owners and beneficial owners, board members of an association, the people behind the money of a group (ASC-09), people who asked for an account that is not decided yet, and former customers, heirs and others to whom the bank still owes money.
3. *Every day.* BE and FR repeat the whole comparison on every calendar day. For the lists of the Union the law asks for it (SUS-01), and for the French list the French guidance (S340 paragraph 147). For the Belgian list, for names of the Security Council and at MA it is a local choice. Its guide asks for a comparison at each update and all the time, without a number (S252).
4. *Payments that wait.* An ordinary or international payment that was compared with an older version, and is not yet sent, credited or passed on, is compared with the new entries first. For an ordinary payment between BE and FR [[Payment-Checks]] says which names are compared and when. For the others SUS-12 says it, and what FR does with an instant one.
5. *No general halt.* While the comparison runs, payments of customers without an alert go on. If one of them turns out to be on the list, **A payment made before the alert was raised** in [[Stopped-Payments]] applies, from the moment at which the measure counts. This is a local choice with a legal risk. A halt for everybody would delay all instant payments at every change.
6. *People cleared before.* A customer, or somebody related to one, whose identity the bank has checked and who was cleared for an entry raises no new alert for the same entry. The bank forgets that clearance as soon as the entry or the data of the person change (S584 paragraph 13). Nobody else is ever cleared for later payments, because the other side of a payment is known by little more than a name.
   An alert on a person behind an account stops the payments of that account in the same way as an alert on its holder under SUS-02.
7. *What the record says.* Each comparison keeps the number of the version, its start, its end, how many people were compared and how many exist in the books. If the two numbers differ, the comparison is not finished.
8. *How close.* The bank also finds names that are written in another way, in another order or in another alphabet. S738 calls exact comparison a thing to avoid and names 85 percent as a usual degree. `NAME_MATCH_PERCENT` is a setting with 85 as the proposed value. Two people change it, with a reason, and everybody is compared again at once.

## When something is missing

| What is missing | Step |
|---|---|
| One way of watching | The other one goes on. The person for lists hears of it within one hour |
| Both ways for one list, for one hour | A person looks at the official source in another way every hour and records what stands there. The last version stays in use |
| The official source itself | The last version stays in use. The bank looks for the text in another official place, such as the journal in place of the register |
| All official sources of one list for 24 hours | Compliance and the last decision maker decide on every calendar day what goes on, and record it. Suggested: payments go on with the last version. Ordinary ones to or from another country and international ones go on only after a person has looked in another official place, or in the press of that day, for a new measure on either name. If a report names one of them, the payment waits as under an open alert in [[Payment-Checks]] or SUS-12. Question 130 in [[Owner-Choices]] |
| A file that cannot be read, or fails a check | Not one entry of it is used by the machine. Two people enter the new entries from the text |
| The comparison itself | The bank compares the new entries by a second program or by hand. Payments that need a comparison of both names wait until their time limit under [[Payment-Checks]] or SUS-12. The instant ones that need no such comparison go on |
| The daily comparison is not finished when the day ends, and no late measure is the reason | BE and FR have then broken their duty. An incident opens, the head of compliance knows at once, and the comparison goes on without a break. FR tells its supervisor of a serious failure (S340 paragraph 100). At BE and MA telling it is a local choice |

1. *When it is back,* the bank makes every version that it missed and compares each one from the moment at which it counted. It looks at each payment since then of a person who matches. It also compares both names of every payment that needed such a comparison and had it with an older version, or since the last good test. Point 7 of **A listed name on the other side** in [[Stopped-Payments]] applies to a match. What was sent stays sent and is recorded as a breach with both times.
2. *A late file* is no excuse and no reason to blame a customer. The record shows when the measure counted, when the text could be read, when the version was in use and when the last alert was settled.
3. *Customers* hear nothing of the failure by itself. An order that ends because of it gets the text of **What people are told** in [[Stopped-Payments]].

## A name leaves the list

1. *Proof.* Two people find the act or the entry in the official source that ends the measure and the moment from which it ends. At MA that is the removal from the list on the commission's site. S259 says so for the names of the Security Council. For the local list it is a reading.
2. *Every other list.* The person can still stand on another list of the same bank. A Moroccan freeze stays if the name is also on the local list (S259). An attachment, a suspicion or another ground stays too.
3. *Lift.* If nothing else holds the money, the freeze ends at once, also on a closed day, without waiting for a letter of the authority. It never ends before the moment that the act names. ACC-08 and **When a restriction ends or narrows** in [[Account-Lifecycle]] say what happens to the money. As long as the bank does not use the full drafts there, **Limit** in [[Account-Change-Basics]] applies to a debit that still waits. The bank tells the holder.
4. *A changed entry.* If a birthday, a number or a name changes, everybody is compared with the new entry. A person who was frozen and no longer fits follows **A freeze on the wrong person** in [[Stopped-Payments]] at once. A person who was cleared and now fits gets a new alert.
5. *A regulation that has run out.* Many measures end on a day unless they are renewed. The bank enters that day in **The list of dated steps** in [[Operating-Day]] and looks for the renewal from a week before. Two people read the official source once more after the last moment has passed, also on a closed day. [[Counting-Periods]] does not move this step to an earlier day. If they find no renewal, point 3 applies. Until they have read it, nothing is lifted.

## The report of MA

1. *A match at once.* MA reports a match or a possible match without delay on the commission's platform, with the name, the identity papers and the amount and list of what it holds, and each attempt to use it as soon as it happens (S259).
2. *Eight hours for every result.* The result is due within eight hours after the publication on the commission's site, also if nobody matched. Hours at night, on Sundays and on holidays count. A list published at 08:30 is answered by 16:30 (S259).
3. *Two clocks.* One place in the guide counts from the publication alone. Another names the publication and the request through the platform. MA counts from the publication as a cautious local choice, keeps both times and asks the commission if they lie more than an hour apart.
4. *The freeze does not wait* for the report or for an answer. An identity that stays plausible after the analysis counts as a match (S252). It stays frozen until the commission decides. A match that the analysis disproves before the money is frozen needs no freeze. Once it is frozen, only a decision of the commission ends it (S259 page 28, SUS-11). SUS-02 says what that means for each payment.
5. *After it.* The institutions get the decision that confirms a freeze within 24 hours after the publication. MA then sends the list of what it has frozen, with attempts and the steps taken, within 48 hours after that decision (S259). If no decision comes, the freeze stays and MA asks every fifth business day, as in SUS-11 and SUS-12.
6. *Platform out of order.* MA sends the report by the other way that it has agreed with the commission, records it, and repeats it on the platform when that works again.
7. BE and FR tell their Treasury of a match, as [[Stopped-Payments]] says. No text read asks them for a report without one.

## Tests

1. *Every day* the bank enters an invented entry and an invented customer that fit each other in a different spelling, one for each list. The alert must come. If it does not, the comparison counts as missing. The pair can never touch a real account or a report to an authority.
2. *Once a year,* and at once after a doubt or a change, somebody who does not run the comparison looks at the degree, the lists, the people compared, the payments and the times (S584 paragraphs 6, 55 and 56).
3. *A serious weakness* goes to the management and is corrected without delay (S584 paragraph 57). That the management hears it on the same day is a local choice.

## Evidence

The record names for each change the measure, the moment at which it counts, each look that found it, the file with its checksum, the people who entered or removed something, the version, each comparison with its numbers, each alert with its end, and the report of MA. It is part of the control file of [[Personal-Data]]. Operators outside compliance see that a version is in use and that a comparison is finished, and no name. OPS-01 to OPS-09 apply.

## Values and choices for the owner

- *Values.* A look every 15 minutes. One hour to enter names from the text and until a person takes over a look that fails. 500 entries or one customer in a hundred as a strange file. 85 percent for `NAME_MATCH_PERCENT`. 24 hours without any official source before the last decision maker decides.
- *May payments go on if no official source of a list can be reached for a day?* Suggested: yes, with the last version, and those to or from another country after a person has looked in another place. The other answer stops them, so no new name is missed and many customers wait. Question 130 in [[Owner-Choices]].
- *Does MA also compare with the lists of the Union?* Suggested: no. BE and FR compare their side. The other answer finds a match before the money leaves MA and stops people whom no Moroccan law freezes. Question 131 in [[Owner-Choices]].
