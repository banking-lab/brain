# Payment entry evidence

Checked 2026-12-30. This note holds the sources behind [[Payment-Entry]]. It gives no legal advice and decides nothing.

## Amounts

Checked on 28 December 2026 against the original interbank settlement amount AT-T002 in pacs.008. S067 is [EPC115-06 SCT 2025 v1.0 p. 22](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2025-10/EPC115-06%20SCT%20Inter-PSP%20IG%202025%20V1.0.pdf) and S068 is [EPC122-16 SCT Inst 2025 v1.0 p. 18](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2025-10/EPC122-16%20SCT%20Inst%20Inter-PSP%20IG%202025%20V1.0.pdf). Both ask for EUR, at most two decimal places and an amount from €0.01 to €999,999,999.99, both included. S041, the overview of the EPC, says that the instant scheme has no maximum of its own any more. The range of the field still applies.

These are rules for messages between banks. They do not say what a bank tells a customer, or in which order it checks.

## Check of the payee

S042 is the [rulebook of the payee check, EPC218-23 v1.1](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-03/EPC218-23%20v1.1%202026%20Verification%20Of%20Payee%20Scheme%20Rulebook_0.pdf) of 16 March 2026, read again on 30 December. It is a rulebook of a scheme and no law.

| Point | What it says | Place |
|---|---|---|
| Time | The payer's bank gets the answer within at most five seconds, preferably one. The bank decides how it measures this, for example in its own system from sending to receipt. Banks may agree on less | §3.3.2, p. 22 |
| No answer in time | The bank tells the payer at once that the check was not possible for an unknown reason. It may offer another try | §3.3.2, p. 23 |
| Late answer | “If the Response is received after the reply to the Requester has been provided, the Requesting PSP must discard that Response.” | §3.3.2, p. 23 |
| Results | Match, no match, close match with the name, or check not possible. Without a result for another reason, such as a wrong number or one that the bank does not maintain, the bank gives an accurate reason code | §3.2.1, p. 21 |
| Warning | After no match, check not possible or no answer, the payer learns that the money may go to an account that the named person does not hold | p. 12 and §3.3.2, p. 23 |
| Match | The bank is free to tell the payer | §3.3.2, p. 23 |
| Several holders | The first and last name of one holder should be given. For a close match the bank returns only that person's name and no name of another holder | §1.4, p. 13 |
| Name | First name and surname of a person, legal or commercial name of a company | AT-E001, p. 32 |

The rulebook asks for no warning of misdirection after a close match. [[Payment-Entry]] shows it there too, because Article 5c of S051 asks for information about the consequences when the payer is told of a difference. [[European-Credit-Transfers]] and [[Wrong-Account-Evidence]] own the reading of that article.

**Limits.** The specification of the interface between the banks, with its reason codes, was not read. The rulebook names an account that the bank “does not maintain”. That a closed account is answered in the same way is a choice of this lab. The recommendations on when names almost match were not read either.
