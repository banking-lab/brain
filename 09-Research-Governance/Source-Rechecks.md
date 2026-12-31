# Source rechecks

Records of a registered source that somebody opened again and found unchanged, changed or unavailable. The row in [[Source-Registry]] stays as it is, so the approvals that rest on it stay valid. The review interval starts again on the day of an unchanged result.

The owner chose this on 31 December 2026, see [[Decision-Log]]. It changes how long an approval lasts. Before, an approval stopped counting when a source became due, and a new date needed a new answer of the owner. With this table it stays valid without another question to the owner, for as long as every source is found unchanged. The checker sees the form of a record and never whether somebody read the source. The delivery check lists each new or edited record with its passages, its finding and the approved sets that rest on the source. The only guard is the reviewer of the pull request, who opens at least three of the recorded sources, or all if there are fewer, and compares them with the record.

`python3 -B scripts/shift_left.py next` names the sources that are due within 14 days and the approved sets that need them, also those that something else stops today. The hosted run repeats it every day. Many sources have an interval of 30 days, so they come back every month.

Before you add a row:

1. Run `python3 -B scripts/research.py --impact S001` with the actual ID. It names the rules that use the source and prints the revision of its row.
2. Open the source at its registered address on the day you record. Read the edition, effective dates, amendments and every passage that the citing notes rely on. A search result, a cached copy, a summary or an earlier note does not count.
3. Ask whether a newer text changes this one. Look first in [[Source-Changes]] and the registry for a source that changes it, then at the issuer for later editions, amendments and notices. An unchanged page says nothing about a text that somebody published elsewhere. If one changes a passage that the rules rely on, the result is changed.
4. Compare the passages with the claims in the row and in the citing notes. Follow [Verify sources](../.agents/skills/verify-sources/SKILL.md).
5. Name the passages you compared, one by one, and where you looked for a newer text. "All read" is no record. Write what you found, including a new date or notice that changes nothing for the rules.

Use one result:

- **unchanged:** The edition and every passage that the rules rely on are the same. The interval starts again.
- **changed:** The edition or one of these passages differs, or a newer text changes one of them. The source blocks its rules at once. Then change the registry row and the notes, get a new review and the owner's answer under **End an approval** in [[Definition-Of-Ready]]. Only a new row ends the block.
- **unavailable:** You could not open it. The interval goes on. Try another official address and follow [[Decision-Research]].
- **withdrawn:** An earlier record of this table was wrong. Change its result to this and add the reason to the Finding. Taking back a changed one lets its approvals count again. So the delivery check wants at least three new words with three letters or more, and shows them to the reviewer.

The first cell holds the source and the day, such as S001 2027-01-28. There is one record for a source and a day. If you look twice, keep the later result, except that a changed one stays. Add a changed result before you edit the registry row, with the revision printed before the edit.

An unchanged result counts only while its revision names the present registry row. A changed result blocks the rules until the row has a checking date from that day or later, even if its revision was copied wrongly. On the very day of the row's checking date a wrong revision cannot be told from a row that was renewed that day. The report then lists the record as an earlier row and blocks nothing, so check that list after you add one. If the recorded scope was wrong from the start, correct the row and not this table. Keep older rows. The delivery check refuses dropping a changed one, and an edit of its revision to anything but that of the present row. `python3 -B scripts/research.py` lists the records of an earlier row, and a new record in that list has the wrong revision.

| Recheck | Reader | Result | Revision | Passages compared | Finding |
|---|---|---|---|---|---|
