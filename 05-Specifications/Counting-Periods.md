# Counting periods

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Many rules give a person or a bank a number of days or months. This note says once how these are counted, what happens if the last day is a closed day and what an event during the period changes. Sources and limits are in [[Counting-Period-Evidence]]. Public cases are in [[Counting-Period-Cases]].

**Which rule comes first.** A rule that says itself how it counts keeps its own way. So do periods that a law or a payment scheme sets with its own way of counting. Examples are the days of a recall in [[Payment-Exception-Basics]], the days of a stop in [[Stopped-Payments]] and the last days for the public funds in [[Dormant-Accounts]]. This note fills what they leave open. If two results remain, **When the rules leave a doubt** in [[Account-Lifecycle]] applies.

**Words.** A *business day* is a day on which the bank that must act is open. As a local choice Saturdays, Sundays and legal holidays of its country are none. A *calendar day* is every day. The *closed days* of a country are its Saturdays, Sundays and legal holidays.

| Rule | Condition | Proposed decision |
|---|---|---|
| PER-01 | A rule names a period and does not say which days count | Count as **Which days count** says. |
| PER-02 | A person must answer, object or report by a last day, and that day is closed | Follow **The last day is closed**. |
| PER-03 | Something happens while the period of a person runs | Follow **Something happens during the period**. |
| PER-04 | Two periods concern the same step | Follow **Two periods for one step**. |

## Which days count

- *Kind of day.* Where a rule says only “days”, calendar days count.
- *First day.* The day of the event or the delivery does not count. Day 1 is the next day of the kind that counts. A period for an answer starts only when the question was delivered as INF-09 in [[Customer-Information]] says.
- *Last day.* It is included until it ends in the time zone of the bank.
- *Months and years.* They end on the day with the same number as the day of the event. If the last month has no such day, they end on its last day.
- *Months at MA.* The law there takes a month as 30 days and a year as 365 days if the agreement says nothing. The contract of the Moroccan bank therefore says that months and years end on the same number, and every letter names the last day as a date. If neither does, a right of the person and a waiting time end on the later of the two days. A step that the bank must take by a last day is due on the earlier one.
- *A date in the letter.* Every question or notice of the bank with a period names the last day as a date. If that date is later than the period, the date counts. If it is earlier, the period counts.

These are the main periods in which a person must answer.

| What the person decides | Period | Days |
|---|---|---|
| A debit after a payment succeeded late, UNF-06 | 14 days | Calendar days |
| Giving back a payment, EXC-06, EXC-12 and WAP-06 | Until day 14 | Business days. The day is T2 for a request between banks, as those rules say |
| A debt to the bank on an account, ACC-24 | At least 14 days | Calendar days |
| The end of a power by the bank, MND-03 | 30 days | Calendar days |
| The end of a basic account, and the closing of a joint account that one holder asked for, END-03 and END-01 | Ten days | Business days |
| An old instruction on where money goes, FHM-01 | One month | Same number |

## The last day is closed

If the last day for an answer, an objection or a report of a person is a closed day in the country of the bank, the person has until the end of the next business day. The law at BE says so for every period without another rule. At FR the text on court periods says the same, and the highest court applied it to a period that protects a buyer. At MA the law says so for legal holidays. That it also holds there for Saturday and Sunday is a local choice.

- *A change of the contract.* Under INF-02 a rejection on that next business day counts from the start of the change.
- *Never shorter.* This rule only gives a person more time. It moves no step that the bank must take, and no scheme period between banks.
- *The bank's own step.* If the bank must act at the latest on a closed day, it acts on the last business day before it. If the bank may act only after a period has passed, it waits until the whole period has ended and until the time of the person under this part has ended too. It can then act from the next business day on, unless its own rule names another day.
- *The 13 months.* This is about EXC-07, and about WAP-02, WAP-05 and LGN-08, which use the same period. EXC-07 does not say what a closed last day changes. A report on the next business day goes to REVIEW on that day, with this question and the possible refund deadline recorded, and REVIEW decides before that deadline. It treats it as in time at BE, and at FR as a cautious reading. No ruling on this period was found. The approved text of EXC-07 agrees with this but does not say that the possible refund deadline is recorded. It should get one sentence on that when it is next opened for another reason.

## Something happens during the period

The rule that sets the period comes first. If it says nothing, this holds.

| What happens | What follows |
|---|---|
| The person dies, loses control or becomes insolvent | The period ends for this person without a no. The bank asks the verified representative, office holder or heirs, who get the full period again. It does not wait without limit. If nobody was asked by the old last day, the next step of the bank follows, and a later answer counts as long as it can still be carried out |
| The bank freezes or stops the money by mistake | The days of the freeze or stop do not count. On the day on which it ends the bank says how many days are left and names the new last day. The days that are left run from the delivery of this message |
| An illness or a similar reason makes an answer impossible | If the bank learns of it during the period, it waits, and REVIEW looks at the case every month. The full period starts when the person can answer or when somebody who may act for the person is asked. If the bank learns of it only later, REVIEW decides how to put the person back, and point 4 of **If the ending is disputed** in [[Ending-Accounts]] applies to an account that has ended. A bare statement is enough to start the check. If neither the person, nor somebody who may act for them, nor a doctor or hospital has confirmed the illness within ten business days after the bank asked, the period counts as if it had never waited. A period that a law or a scheme sets does not move, nor does the notice of an ending for illegal use |
| The person cannot come to a branch and has no working login | Point 5 of **A person who cannot come** in [[Branch-Orders]]. The row on illness comes first while the person cannot answer at all |
| The person cannot use the text in the form in which it came | **More time** in [[Accessible-Service]] |
| A freeze or a stop that is no mistake | The period runs on. The rule of the restriction decides whether an answer can be carried out |
| The login is blocked | Point 6 of **The block** in [[Lost-Logins]] |
| The text of the bank was wrong or left something out that matters for the answer | The full period starts again with the corrected text. An answer given before it does not count unless the person repeats it. If money was already debited on that answer and the person repeats it, the first debit stands and nothing more is debited. Otherwise the bank restores the account once, as point 4 of **Other requests and agreements** in [[Lost-Logins]] says, and the case goes on as if there had been no agreement |
| The person complains | The period runs on. If the bank finds that the complaint is right, the text was wrong and the line above applies |

A period that a law or a scheme sets for the bank never stops because of these events.

## Two periods for one step

- *The bank must do something for the person*, such as pay, answer or refund. The earliest day counts.
- *The person would lose money, access or a right.* The latest day counts, unless a law forbids the bank to wait.
- *One period only starts when another ends.* Then they never overlap. EXC-13 after a question to the payer is an example.
- *Different steps.* Each keeps its own period. A complaint that is still open does not stop the end of an account, see [[Ending-Accounts]].

## Choices for the owner

| Choice | Suggestion | Alternative |
|---|---|---|
| Closed last day | Next business day at all three banks, also after a Saturday or Sunday at MA | At MA only after a legal holiday. A person whose bank is closed then has less time |
| “Days” without more | Calendar days | Business days. Everybody has more time, and money stays open longer |
| Death during a period | The full period again for the heirs | Only the days that were left |
