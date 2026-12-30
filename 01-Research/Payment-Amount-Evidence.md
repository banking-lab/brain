# Payment amount evidence

This note holds the sources behind the range of amounts in [[Payment-Entry]]. It stands alone, because other approved rules rest on the same two documents. It decides nothing.

Checked on 28 December 2026 against the original interbank settlement amount AT-T002 in pacs.008. S067 is [EPC115-06 SCT 2025 v1.0 p. 22](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2025-10/EPC115-06%20SCT%20Inter-PSP%20IG%202025%20V1.0.pdf) and S068 is [EPC122-16 SCT Inst 2025 v1.0 p. 18](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2025-10/EPC122-16%20SCT%20Inst%20Inter-PSP%20IG%202025%20V1.0.pdf). Both ask for EUR, at most two decimal places and an amount from €0.01 to €999,999,999.99, both included. S041, the overview of the EPC, says that the instant scheme has no maximum of its own any more. The range of the field still applies.

These are rules for messages between banks. They do not say what a bank tells a customer, or in which order it checks.

The page numbers are those of the PDF. The printed numbers are 21 and 17.
