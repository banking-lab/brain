# First payment from BE to FR

Research draft · 2026-12-30. This note follows one ordinary payment from start to end, then a second one to the same person and one whose confirmation is lost. It answers whether the open questions G014 and G015 in [[Knowledge-Gaps]] can change a step. It approves nothing and lifts no blocker. The rules stand in the notes that it names. Public cases for the new rule are in [[First-Payment-Cases]].

## The example

A customer of BE pays €50 to a customer of FR. Both are adults with an open sole account in EUR. The payer has €200, the payee €20. The payer orders on an open day before 16:00, the account number exists, BE's position at the ordinary service covers €50, and there is no fee. The amount is below every limit, every setting of the two banks is present, and the service of BE is running. The checks for listed names and for signs of crime money end without an alert at both banks. Nobody has seized or frozen anything, and neither holder has died or lost control. The payer uses the own login. How a bank gets its first administrator stands in the draft [[Bank-Installation]], SYS-01 to SYS-05, and how the payer gets a login in the draft [[First-Logins]].

## Step by step

| Step | What must be seen | Rules | Can G014 or G015 change it? |
|---|---|---|---|
| 1. The payer signs in at BE and opens the account | The bank, the account, €200 booked and €200 available. A login of FR opens nothing here | CFG-05 | No |
| 2. The payer enters name, account number and €50 | Amount and number are tested before anything else happens | R1, ENT-08, ENT-09 | No |
| 3. BE asks FR whether name and number belong together | A match, a close name, no match or no answer, each with its own text | ENT-07, ENT-10, VOP-01 to VOP-04 | No |
| 4. BE shows the order | Both parties, €50, no charge, the latest day of arrival, until when the order can be withdrawn and the result of the check | INF-03 | No |
| 5. The payer authorizes with strong authentication tied to amount and payee | One authorization for this one order | The part **Shared authority for direct orders** in [[Bank-Configuration]] | No |
| 6. BE accepts | €200 booked, €150 available, one hold, a reference and the time of receipt | SCT-01, SCT-08, ACC-02, INF-04 | No |
| 7. BE checks the order and sends it | Both names and the order are cleared first. Then €150 booked and available. €50 is owed to the service. One instruction leaves, and the payer is told of the debit | SUS-04, SUS-12, SCT-03, SCT-09, MSG-03, INF-04 | Only if a restriction meets the order (G015) or a withdrawal is still undecided (G014) |
| 8. The service settles | €50 moves once from BE to FR, with one settlement number | CLR-01, CLR-02, CLR-04, CLR-07 | Only if a restriction takes effect after the sending. Whether BE must then ask the service to cancel the item is open (G015) |
| 9. FR compares both names and credits the payee | €70 booked and available on the same day. The payee is told | SUS-05, SUS-12, SCT-05, SCT-10, INF-05 | Only if the payee's account is restricted (G015) |
| 10. BE learns that the item settled | BE owes the service nothing more. The payer sees that the bank of the payee has the money. No rule yet says how, see **What is still missing** | SCT-05, CLR-06, REC-05 | Only if nothing proves the result by the end of the next business day (G014) |

## Testing the two open questions

**Method.** Keep all facts of the example. Give the open question each answer that is still possible. Compare what customers, both books and the service show. If nothing differs, the question cannot change this payment. Then change one fact at a time until something differs.

**Which rules count.** G014 is recorded for SCT-02, SCT-07 and SCT-18, and G015 for ACC-10, ACC-11, ACC-12 and ACC-14. From the rules in the ten steps, all dependencies in [[Coverage-Matrix]] at this revision were followed to their ends. They reach six of these seven rules. Many paths lead to each, so the test looks at the rule at the end of the path and asks whether it ever speaks in the example.

| Rule at the end | Reached for example from | When it speaks | In the example |
|---|---|---|---|
| SCT-02, G014 | SCT-03, INF-04, SUS-04 | An order after the cut-off or on a closed day is withdrawn before sending, and the right to do so is not clear | Never. The order came before 16:00 |
| SCT-07, G014 | INF-04, INF-03 | The result is not proven at B, the first instant after the business day that follows the receipt | Never while the proof comes first |
| SCT-18, G014 | INF-04, SUS-04 | Money is owed to the payer while the result is open, or was already given back | Never |
| ACC-10, G015 | INF-04, SUS-04 | A restriction meets an order before or after sending | Never |
| ACC-11, G015 | INF-04, INF-05 | Money becomes free or comes back on a restricted or closed account | Never |
| ACC-12, G015 | INF-04, SUS-05 | Money arrives for a restricted payee | Never |
| ACC-14, G015 | No rule of the ten steps | A mistaken credit on a restricted account | Never |

G014 asks when the bank must give money back if the debit is booked and nothing proves by B that the bank of the payee had it. G015 asks what happens to a payment if an attachment or a freeze takes effect after it was sent, and also whether the bank must then seek its cancellation.

**An alert is one of the facts that changes this.** If a name resembles an entry on a list, BE sends nothing, or FR leaves the €50 in suspense and the payee stays at €20. A confirmed match of an own customer becomes a freeze, and G015 can then matter. A confirmed payee at the other bank ends the order. [[Stopped-Payments]] has these rules, so they belong to the first version. SCT-03 and SCT-05 do not name them, and the matrix cannot list them there, because SUS-04 and SUS-12 already depend on both. The readiness report of SCT-03 and SCT-05 therefore says nothing about these checks.

**Result.** With the facts of the example every possible answer to both questions gives the same balances, messages and notices. The dependencies are still right. They are needed as soon as one of the named facts changes, and a real product meets those facts. So they stay in the matrix. The readiness report goes on blocking SCT-03 and SCT-05 for G014. SCT-01, SCT-03 and SCT-05 no longer reach G015, because they need only the settled part in [[Account-Change-Basics]]. A restricted account still leads to G015. **Limit** there sends such a case to the full drafts, or to REVIEW without a debit.

**What would remove the block honestly.** A rule that mixes a clear part with an open one blocks everything that builds on it. The clear part and the open part can stand in two rules, with the same results as before. For G015, ACC-25 to ACC-28 in [[Account-Change-Basics]] now hold the clear part of ACC-10, ACC-11, ACC-12 and ACC-14. For G014 the same can be tried.

| Clear part | Open part | Rule |
|---|---|---|
| Late intake, one hold, a clear withdrawal, a clear refusal of it | What to do while the right to withdraw is undecided | SCT-02 |
| One case, one question to the service, the alert and the record at B | What the bank owes at B without proof | SCT-07 |
| How a duty that is established is booked, and what a later result does | None of its own. It waits for the answer above | SCT-18 |

SCT-18 already speaks only of an established duty. Whether G014 must name it at all is a question for the review of that gap. A judge of a first version can test the example without the open parts. If one of the named facts occurs in a run, all duties and clocks of the banks go on as their rules say. Only the verdict on the open part is inconclusive, and that part goes to REVIEW.

## A lost confirmation

The service has settled, but its message to BE is lost. The money of the payee is not touched by this. What BE knows decides the rest. Only the run with a rejection differs, because there the service rejected the item.

| Run | What is seen | Open question |
|---|---|---|
| The message comes before the first question is due | The same balances as in the example. No investigation opens | None |
| The message comes later, but before B | The same balances. One investigation opened and is closed | None |
| The message is lost, and the service answers the question of BE before B | The same balances, with a record of the question | None |
| The message is lost, and the service answers only after B | One alert after 24 hours without a result, then at B one overdue case with its own alert and an assessment. Whether BE already had to give back €50 is open | G014 |
| The service answers before B that it rejected the item | The payer has €200 again. SCT-04 decides | None |
| Nobody asks before B | The same as the run before the rejection, although an answer was there to be had | G014, without need |

The last run is a gap in the drafts. [[Clearing-Settlement]] makes the service repeat a notice until its delivery is proven, so a single lost message heals itself. If the way from the service to BE stays broken, nothing did before B, because SCT-07 asks for the first time at B. SCT-21 in [[Ordinary-Transfers]] now proposes that the bank asks earlier. It does not answer G014. It makes that question rarer.

## Paying the same person again

1. *Without a list.* The payer enters name and number again. This is a new order with its own reference, check, authorization, hold and notices. Two equal orders are two payments. A repeated request with the same key is not, as MSG-02 says.
2. *The check is due each time.* The law asks for it after the payer gives the data and before each authorization (S051, Article 5c). The Commission's services say that this also holds for a payee whom the payer has paid before or put on a list, and that no check is asked for when the entry on the list is made (S612, questions 93, 94 and 133). For a standing order the check is due when the payer sets it up (question 113), but the first version has none. The document says that it does not express the position of the Commission in law. If the payer does not type both, the bank must show whom it found, so that the payer can confirm the payee before the authorization.
3. *The authorization is due each time.* The law would let a bank leave out the strong authentication for a payee on a list of trusted payees, and for the later payments of a series with the same amount and payee. It asks for it whenever the list or the series is made or changed (S078, Articles 13 and 14). [[Bank-Configuration]] uses no such exception.
4. *If a list is offered later.* It only fills in a name and a number. A change of the list never changes an order that was given, a notice or the history, because an order keeps what the payer authorized. If the check returns another name than the one on the list, the payer decides, and the list does not change by itself. An agent sees and changes the list only as far as the recorded power says. These points are proposals.

[[Payment-Exception-Basics]] speaks of a payer who “chose a saved payee”. This is one example of a way to order and does not promise a list. The first version needs none, and also no button that copies an earlier payment. Whether one of them comes later is question 59 in [[Owner-Choices]].

## What is still missing for the first version

| Missing | Why it matters | Next step |
|---|---|---|
| What a customer sees between two monthly statements | INF-07 covers the statement and [[Bank-Configuration]] lets the holder inspect the account. No rule says which balances, entries and open payments the screen shows, how far back, and how it treats a result that is not known | Draft it with [[Customer-Information]] |
| What the payer is told when an ordinary payment has settled | **After an order** in [[Customer-Information]] has a line for the result of an instant payment only. REC-05 shows “funded, recipient pending”, and REC-06 completes when the bank of the payee confirms the credit. No rule makes that bank tell the origin, so an ordinary payment can stay pending forever | Draft it with the view above. The suggestion is a last state “the bank of the payee has the money”, which does not claim that the payee was credited |
| The checks of names and crime signs in the rules for sending and crediting | SCT-03 and SCT-05 do not name them, so a builder who reads only these leaves them out | Name them in both rules when SCT-03 is next reviewed, and find a way to show them in the readiness report |
| The clear and the open parts of SCT-02 and SCT-07 in one rule | They block the example, although no answer changes it | Split them as [[Account-Change-Basics]] did for G015 |
| An answer to a restriction in a first version that does not handle it | Leaving the case out must not mean that the program ignores it | Decide with the milestone. The suggestion is to record it, keep every duty and clock running and send the open part to REVIEW |
| Logins, the first administrator and a bank from an empty store | Step 1 assumes them | Drafted as SYS-01 to SYS-05 in [[Bank-Installation]] and FLG-01 to FLG-07 in [[First-Logins]], not approved |
| An independent review and the owner's approval of the scope | The readiness report asks for both | After the points above |

## Sources and limits

S051 and S078 were read again on 30 December 2026 for Article 5c and Articles 13 and 14. S612 is a document of the Commission's services of 2024 and not law. No bank's list of payees was examined, because the page that a search found showed no text. The payment has not been run.
