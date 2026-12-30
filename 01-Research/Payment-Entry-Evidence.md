# Payment entry evidence

Checked 2026-12-30. This note holds the sources behind the payee check in [[Payment-Entry]]. [[Payment-Amount-Evidence]] has those for the amounts. It gives no legal advice and decides nothing.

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

The rulebook asks for no warning of misdirection after a close match. The version has applied since 20 September 2026 (S043).

S051 is Regulation 2024/886, read again on 30 December in the copy of the EU Publications Office. S069 holds the answers of the Commission's services, which are guidance and not law. [[European-Credit-Transfers]] and [[Wrong-Account-Evidence]] have more on both.

| Point | What it says | Place |
|---|---|---|
| Instant payments | A bank that offers ordinary euro transfers to its customers offers instant ones too, for sending and receiving | S051, Article 5a(1) |
| Free, before authorisation | The check is free and comes at once after the payer has given the data, before the payer can authorise | S051, Articles 5b(2) and 5c(1) |
| Each payment | The check is due for each payment, also to a payee whom the payer has paid before | S069, questions 93 and 94 |
| No match | The bank notifies the payer and says that the money may go to an account that the payee does not hold | S051, Article 5c(1)(a) |
| Almost a match | The bank indicates the name. The law clearly asks for the warning after no match. Whether it also does so here is open | S051, Article 5c(1)(a) |
| Payer's choice | The payer can continue after any result | S051, Article 5c(5) |
| Consequences | The bank explains what ignoring a notification means for liability and a refund. The text speaks of a notification, not of a check that failed. Whether it also covers an almost matching name is open | S051, Article 5c(7) |
| Failed check | Who is liable depends on where the fault arose. A fault in the service of the payer's own bank is for that bank | S069, questions 142 and 146 |
| Closed account | The payer should learn that the check was not provided for this reason | S069, question 124 |
| Several holders, trade names | After almost a match only the name of the holder that was asked about is returned. A trade name can be used | S069, questions 100 and 102 |

**Limits.** The specification of the interface between the banks, with its reason codes, was not read. The rulebook names an account that the bank “does not maintain”. That a closed account is answered in the same words as an unknown number is a choice of this lab. S069 suggests naming the reason, and the words “no open account with this number” cover both. The recommendations on when names almost match were not read either.
