# Source changes

Which registered source changes which other one. [[Source-Registry]] marks a source that only changes another text, but not which one. A note could therefore cite the old text alone while the change stood in the registry. This table closes that gap. It lies outside the registry so that a new row undoes no approval.

Run `python3 -B scripts/research.py --amended` for every place that cites a changed article in a note that names neither the newer source nor a note that compares both. The delivery check names the new ones. Read the newer text at each place:

- If it changes what the note says, correct the note. For an approved text follow **End an approval** in [[Definition-Of-Ready]].
- If it changes nothing there, name the newer source in the note and say why in a few words.

Add a row when you register a source that changes another one, in the same change:

- **Newer text and Older text** are IDs of the registry. Use one row for each registered copy of the older text. Put a dash under Older text if none is registered or the registered one already holds the change, and say so under Remarks.
- **Part** is a word that stands in every citation of that text if the source is a collection, such as 5/W/2017. Otherwise put a dash.
- **Articles** is a plain list such as 1 to 3, 7 bis and 9, written as the notes write them.
- **Remarks** says when the change applies. A link names a note that compares both texts. Notes that link to it count as informed.

Limits: The check reads article numbers after a source ID. It misses a citation without an ID, a whole law cited without an article and an article that is named in words. It cannot see whether a change matters. A bill and a law that isn't in force yet get a dash, so look at them again when they are published.

| Newer text | Older text | Part | Articles | Remarks |
|---|---|---|---|---|
| S251 | S258 | 5/W/2017 | 1 to 11 bis, 14 to 16, 18, 20, 21, 24, 26 to 28, 31, 39, 41, 42, 48 to 52, 54 and 56 | From its signature on 5 November 2026. Its approval is not confirmed. Compared in [[Moroccan-Rule-Updates]] |
| S251 | S442 | 5/W/2017 | 1 to 11 bis, 14 to 16, 18, 20, 21, 24, 26 to 28, 31, 39, 41, 42, 48 to 52, 54 and 56 | Same file as S258. Compared in [[Moroccan-Rule-Updates]] |
| S772 | S258 | 5/W/2017 | 19 | From its signature on 20 December 2024. Compared in [[Moroccan-Rule-Updates]] |
| S772 | S442 | 5/W/2017 | 19 | Same file as S258. Compared in [[Moroccan-Rule-Updates]] |
| S649 | S644 | - | 214 | From 2027, see [[Authority-Question-Evidence]] |
| S758 | S332 | - | 3, 4, 6b, 6h, 11c and 14 | Law of 17 December 2026. Compared in [[Official-Law-Check]] |
| S392 | S250 | - | 240 to 328 | Law 71-24 on cheques and bills. S392 is a page about it. Range from [[Moroccan-Rule-Updates]] |
| S330 | S371 | - | VII.57, VII.59, VII.59/3, VII.89, VII.147/2, VII.148, VII.154/1 and VII.154/2 | From 24 December 2026, some later. Compared in [[Belgian-Update-Check]] |
| S330 | S186 | - | VII.57, VII.59, VII.59/3, VII.89, VII.147/2, VII.148, VII.154/1 and VII.154/2 | Same code as S371 |
| S330 | S590 | - | VII.57, VII.59, VII.59/3, VII.89, VII.147/2, VII.148, VII.154/1 and VII.154/2 | Same code as S371 |
| S036 | - | - | - | Lists its own changes |
| S060 | - | - | - | Lists its own changes |
| S061 | - | - | - | Lists its own changes |
| S062 | - | - | - | Lists its own changes |
| S063 | - | - | - | Lists its own changes |
| S067 | - | - | - | Lists its own changes |
| S068 | - | - | - | Lists its own changes |
| S170 | - | - | - | Lists its own changes |
| S040 | - | - | - | S356 holds Regulation 260/2012 as consolidated after it |
| S051 | - | - | - | Same act as S040 |
| S096 | - | - | - | The changed agreement of this bank is not registered |
| S102 | - | - | - | Terms of one bank. No older edition is registered |
| S138 | - | - | - | It changes Regulation 2020-04 of San Marino, which is not registered |
| S185 | - | - | - | Papers on a bill. S186 holds the later code |
| S187 | - | - | - | Papers on a bill. S186 holds the later code |
| S188 | - | - | - | Papers on a bill. S186 holds the later code |
| S199 | - | - | - | Awaited publication when checked. It will replace rules of S077 later, see [[Ordinary-Liability]] |
| S200 | - | - | - | Awaited publication when checked. It will repeal S077 later, see [[Ordinary-Liability]] |
| S256 | - | - | - | A decision about data sent abroad. Which older decision it changes was not looked up |
| S331 | - | - | - | A bill before its final adoption |
