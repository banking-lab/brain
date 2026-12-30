# French and EU law in the official data

Research note · 30 December 2026. Many French articles behind G015, G016 and G017 had been read only in private copies, because Légifrance refuses automated reading. The French state also publishes the codes as open data for download. For EU law the notes used official consolidated texts, but nobody had looked for later changes. This note records both checks. It answers no open question and approves no rule.

## French codes

S762 is the [LEGI collection](https://echanges.dila.gouv.fr/OPENDATA/LEGI/LEGI_20261230-225947.tar.gz) of the DILA, the body that runs Légifrance. The base file is `Freemium_legi_global_20261108-140000.tar.gz` with the SHA‑256 `90c9dc4a0a362943eef055881f00a727ac5d5f08fb9b4ec472e9da6da572bda2`, the same file that [[Ordinary-Liability]] used. All 56 updates from 8 November to `LEGI_20261230-225947.tar.gz` were applied in order, with their lists of deleted articles.

For each article the version in force was selected by its start and end dates. Each of the 100 articles has exactly one on 30 December 2026, and each of those was already in force on 29 December. No later version with a real date is in the data. L330-1 of the monetary code also has an entry dated 2222, which the source marks as never in force.

| Code | Articles | Which | Private copy compared |
|---|---|---|---|
| Code of civil enforcement (LEGITEXT000025024948) | 32 | L112-4, L162-1, L162-2, L211-2, L211-3, L211-5, L523-1, L523-2, R. 112‑5, R. 162‑2, R. 162‑3, R. 162‑4, R. 162‑5, R. 162‑6, R. 162‑7, R. 162‑8, R. 162‑9, R. 211‑4, R. 211‑5, R. 211‑6, R. 211‑7, R. 211‑8, R. 211‑9, R. 211‑10, R. 211‑11, R. 211‑12, R. 211‑13, R. 211‑22, R. 511‑7, R. 511‑8, R. 523‑7, R. 523‑9 | S334, edition 19 December |
| Monetary and financial code (LEGITEXT000006072026) | 15 | L133-2, L133-7, L133-8, L133-10, L133-18, L133-19, L133-20, L133-23, L133-24, L312-1, L312-1-1, L312-1-4, L330-1, L562-7, L562-10 | S335, edition 29 December |
| Commercial code (LEGITEXT000005634379) | 11 | L622-3, L622-7, L622-13, L622-21, L631-14, L632-1, L632-2, L641-3, L641-9, L681-1, L681-2 | S377, in its newer edition of 30 December |
| Civil code (LEGITEXT000006070721) | 37 | 427, 444, 464, 465, 477, 494-7, 587, 600, 724, 730-3, 730-4, 757, 758-3, 815-17, 882, 1156, 1302-1, 1309, 1310, 1311, 1342-3, 1347, 1347-1, 1347-2, 1347-3, 1347-4, 1347-5, 1347-6, 1347-7, 1415, 1538, 1939, 1940, 2003, 2005, 2008, 2009 | S378, edition 25 December |
| Tax procedure code (LEGITEXT000006069583) | 1 | L262 | S401, edition 19 December |
| Consumer code (LEGITEXT000006069565) | 4 | L212-1, L241-1, R. 212‑1, R. 212‑2 | None, read directly |

The words of the first five codes were compared with the private copies by a program that ignores punctuation, accents and spacing. All 96 articles have the same words. The four articles of the consumer code were read in the official text instead. Neither of its two lists of unfair terms mentions set-off.

## EU law

The EU Publications Office publishes for each act which later acts change it and which consolidated texts exist. It was asked on 30 December 2026 through its [public query service](https://publications.europa.eu/webapi/rdf/sparql) (S760). The newest answer was an act of 17 December, so the data are recent.

| Act | Text used | Later change | Effect on the articles used |
|---|---|---|---|
| PSD2, Directive 2015/2366 | S077, consolidated 17 January 2025 | None. The last amending act is of 13 March 2024 | None |
| Account preservation order, Regulation 655/2014 | S346, consolidated 1 May 2025 | None. The last amending act is of 13 December 2023 | None |
| Insolvency, Regulation 2015/848 | S398, as adopted | Five acts. The newest consolidation is of 6 November 2025 (S759) | Articles 2, 7 and 31 have the same words in both texts |
| Asset freeze, Regulation 269/2014 | S332, consolidated 16 November 2026 | 2026/2784 of 14 December and 2026/2829 of 17 December change only the list of persons. 2026/2828 of 17 December (S758) changes Articles 3, 4, 6b, 6h, 11c and 14 and adds Article 6ga | The text of Articles 1, 2, 5, 6 and 7 is not touched, but 6h, 6ga and 14(5) add exceptions to Article 2 for named persons and bodies and one electricity provider. In Article 6b only paragraph 5e gets three more entry numbers |

The new payment regulation that was signed on 16 December 2026 is not in force and is a task of its own in the [work queue](../09-Research-Governance/Work-Queue.json).

## What follows

- In [[Legal-Authorities]] 40 French and 15 EU entries now count as official and applicable on 29 December. The older reading of each French article stands, because the words are the same.
- French rulings are not in this source. Their entries stay as they were. So does E484, an order on the deposit guarantee.
- This does not finish the search. [[Resolution-Questions]] names what is still open, such as a ruling on a transfer that was already sent.

## How to repeat it

For French law download the newest base file and every later update from the same folder. Record the SHA‑256 and apply the updates by date, because each one can replace or delete an article. For EU law ask the query service for every act that amends the regulation or directive, and read each act that is newer than the consolidated text. Repeat the check when the source row falls due.
