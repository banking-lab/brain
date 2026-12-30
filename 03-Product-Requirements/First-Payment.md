# First payment from BE to FR

Research draft · 2026-12-30. This note follows one ordinary payment from start to end, then a second one to the same person and one whose confirmation is lost. It answers whether the open questions G014 and G015 in [[Knowledge-Gaps]] can change a step. It approves nothing and lifts no blocker. The rules stand in the notes that it names. Public cases for the new rule are in [[First-Payment-Cases]].

## The example

A customer of BE pays €50 to a customer of FR. Both are adults with an open sole account in EUR. The payer has €200, the payee €20. The payer orders on an open day before 16:00, the account number exists, the service has cover, and there is no fee. Nobody has seized, frozen or stopped anything, and neither holder has died or lost control. The payer uses the own login. How a bank gets its first administrator and its logins belongs to the task `vendor-installation`.

## Step by step

| Step | What must be seen | Rules | Can G014 or G015 change it? |
|---|---|---|---|
| 1. The payer signs in at BE and opens the account | The bank, the account, €200 booked and €200 available. A login of FR opens nothing here | CFG-05 | No |
| 2. The payer enters name, account number and €50 | Amount and number are tested before anything else happens | R1, ENT-08, ENT-09 | No |
| 3. BE asks FR whether name and number belong together | A match, a close name, no match or no answer, each with its own text | ENT-07, ENT-10, VOP-01 to VOP-04 | No |
| 4. BE shows the order | Both parties, €50, no charge, the latest day of arrival and the result of the check | INF-03 | No |
| 5. The payer authorizes with strong authentication tied to amount and payee | One authorization for this one order | The part **Shared authority for direct orders** in [[Bank-Configuration]] | No |
| 6. BE accepts | €200 booked, €150 available, one hold, a reference and the time of receipt | SCT-01, SCT-08, ACC-02, INF-04 | No |
| 7. BE sends | €150 booked and available. €50 is owed to the service. One instruction leaves | SCT-03, SCT-09, MSG-03 | Only if a restriction meets the order (G015) or a withdrawal is still undecided (G014) |
| 8. The service settles | €50 moves once from BE to FR, with one settlement number | CLR-01 to CLR-04, CLR-07 | No |
| 9. FR credits the payee | €70 booked and available on the same day. The payee is told | SCT-05, SCT-10, INF-05 | Only if the payee's account is restricted (G015) |
| 10. BE learns the result | BE owes the service nothing more. The payer sees that the money arrived at the bank of the payee | SCT-05, CLR-06, INF-04 | Only if nothing proves the result by the end of the next business day (G014) |

## Testing the two open questions

**Method.** Keep all facts of the example. Give the open question each answer that is still possible. Compare what customers, both books and the service show. If nothing differs, the question cannot change this payment. Then change one fact at a time until something differs.

**G015** asks what happens to a payment if an attachment or a freeze takes effect after it was sent.

| Path in [[Coverage-Matrix]] | When the rule at its end speaks | In the example |
|---|---|---|
| SCT-01, ENT-10, CFG-04, ACC-09, ACC-10 | A restriction is recorded while the order runs | Never |
| SCT-01, ENT-10, ACC-05, ACC-11 | A hold ends on a restricted or closed account | Never |
| SCT-03, ACC-09, ACC-10 | A restriction meets an order before or after sending | Never |
| SCT-05, ACC-12 | Money arrives for a restricted payee | Never |
| SCT-04, ACC-11 | A rejected debit comes back to a restricted or closed account | Never |

**G014** asks when the bank must give money back if the debit is booked and nothing proves by B that the payee's bank had the money. B is the first instant after the business day that follows the receipt.

| Path | When the rule at its end speaks | In the example |
|---|---|---|
| SCT-03, SCT-02 | An order after the cut-off or on a closed day is withdrawn before sending, and the right to do so is not clear | Never. The order came before 16:00 |
| SCT-05, SCT-03, SCT-02 | The same | Never |
| The result is not proven at B | Never while the proof comes first | SCT-07 |
| SCT-04, SCT-18 | Money is owed to the payer while the result is open, or was already given back | Never |

**Result.** With the facts of the example every possible answer to both questions gives the same balances, messages and notices. The dependencies are still right. They are needed as soon as one of the named facts changes, and a real product meets those facts. So they stay in the matrix, and the readiness report goes on blocking SCT-01, SCT-03 and SCT-05 as whole rules.

**What would remove the block honestly.** A rule that mixes a clear part with an open one blocks everything that builds on it. The clear part and the open part can stand in two rules, with the same results as before. For G015 this split of ACC-10, ACC-11, ACC-12 and ACC-14 is in work. For G014 the same can be tried.

| Clear part | Open part | Rule |
|---|---|---|
| Late intake, one hold, a clear withdrawal, a clear refusal of it | What to do while the right to withdraw is undecided | SCT-02 |
| One case, one question to the service, the alert and the record at B | What the bank owes at B without proof | SCT-07 |
| How a duty that is established is booked, and what a later result does | None of its own. It waits for the answer above | SCT-18 |

SCT-18 already speaks only of an established duty. Whether G014 must name it at all is a question for the review of that gap. A judge of a first version can test the example without the open parts. A run in which one of the named facts occurs must stop and go to REVIEW, and its verdict on that part is inconclusive.

## A lost confirmation

The service has settled, but its message to BE is lost. The money of the payee is not touched by this. What BE knows decides the rest.

| Run | What is seen | Open question |
|---|---|---|
| The message comes late, before B | The same balances as in the example. No case is needed | None |
| The message is lost, and the service answers the question of BE before B | The same balances, with a record of the question | None |
| The message is lost, and the service answers only after B | One case, one alert and an assessment at B. Whether BE already had to give back €50 is open | G014 |
| The service answers before B that it rejected the item | The payer has €200 again. SCT-04 decides | None |
| Nobody asks before B | The same as the third run, although an answer was there to be had | G014, without need |

The last run is a gap in the drafts. SCT-07 asks the service at B for the first time. [[Clearing-Settlement]] lets the service repeat a message that was lost, but no rule said when the bank has to notice. SCT-21 in [[Ordinary-Transfers]] now proposes a question after each window. It does not answer G014. It keeps that question to the cases in which the service cannot answer.

## Paying the same person again

1. *Without a list.* The payer enters name and number again, or takes them from an earlier payment in the history. This is a new order with its own reference, check, authorization, hold and notices. Two equal orders are two payments. A repeated request with the same key is not, as MSG-02 says.
2. *The check is due each time.* The law asks for it after the payer gives the data and before each authorization (S051, Article 5c). The Commission's services say that this also holds for a payee whom the payer has paid before or put on a list, and that no check is asked for when the entry on the list is made (S612, questions 93, 94 and 133). They add that this text does not bind anybody. If the payer only picks a name, the bank answers for the data being right.
3. *The authorization is due each time.* The law would let a bank leave out the strong authentication for a payee on a list of trusted payees, but asks for it whenever that list is made or changed (S078, Article 13). [[Bank-Configuration]] uses no such exception.
4. *If a list is offered later.* It only fills in a name and a number. A change of the list never changes an order that was given, a notice or the history, because an order keeps what the payer authorized. If the check returns another name than the one on the list, the payer decides, and the list does not change by itself. An agent sees and changes the list only as far as the recorded power says. These points are proposals.

[[Payment-Exception-Basics]] speaks of a payer who “chose a saved payee”. This is one example of a way to order and does not promise a list. The first version needs none. Whether one comes later is question 59 in [[Owner-Choices]].

## What is still missing for the first version

| Missing | Why it matters | Next step |
|---|---|---|
| What a customer sees between two monthly statements | INF-07 covers the statement and [[Bank-Configuration]] lets the holder inspect the account. No rule says which balances, entries and open payments the screen shows, how far back, and how it treats a result that is not known | Draft it with [[Customer-Information]] |
| The clear and the open parts of SCT-02 and SCT-07 in one rule | They block the example, although no answer changes it | Split them after the one for G015 is in |
| An answer to a restriction in a first version that does not handle it | Leaving the case out must not mean that the program ignores it | Decide with the milestone. The suggestion is to stop, record and go to REVIEW |
| Logins, the first administrator and a bank from an empty store | Step 1 assumes them | Task `vendor-installation` |
| An independent review and the owner's approval of the scope | The readiness report asks for both | After the points above |

## Sources and limits

S051 and S078 were read again on 30 December 2026 for Article 5c and Articles 13 and 14. S612 is a document of the Commission's services of 2024 and not law. No bank's list of payees was examined, because the page that a search found showed no text. The payment has not been run.
