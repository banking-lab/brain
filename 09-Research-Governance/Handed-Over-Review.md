# Handed-over events review

30 December 2026. Scope is HND-01 to HND-03 in [[Handed-Over-Cases]] with their cases in [[Handed-Over-Examples]]. They build on approved rules in [[Ordinary-Transfers]], [[Payment-Entry]], [[Payment-Checks]], [[Bank-Day]], [[Clearing-Settlement]], [[Account-Change-Basics]], [[Payment-Exception-Basics]], [[Message-Contracts]] and [[Operational-Evidence]]. This is a documentary review by agents. Nothing was executed. The review gives no owner approval, legal conclusion or builder release.

## Why this set

The first release meets events that it does not handle to the end, such as a reported death, a stolen login or a complaint. The full rules for them are 26 draft rules in other notes, and one of them waits for an open legal question. These three rules say what a bank does until then. They reach only approved rules and no open gap. They name no draft rule, so a later change of a draft does not undo an approval. [[First-Release]] holds the map from each event to its draft.

## Method

Three agents who did not write the text read it four times without editing. The first followed each event, and pairs of events, through every state of a payment and recomputed the cases. The second compared the legal statements with S077, S051 and S160, which it opened itself. The third read the full difference, the links and the approved passages that the text uses. The text was corrected after each reading until none of them found anything that must be fixed.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| Debited but not yet sent | After a crash the bank would have delivered the payment of a thief, although the theft was reported | Such an instruction waits, and only a verified customer ends it by a denial |
| Event without a line | It would have stopped the whole account | It stops nothing by itself |
| Freeze | An order that ended would have freed frozen money | The money stays frozen |
| Stolen key of the service | One text credited the payee and another set the message apart | The bank credits after the service has confirmed it another way |
| Second report | An earlier time of the theft changed nothing | The stop is extended at once |
| False report | A caller could have opened a blocked login again | Only the verified holder can show that a report was false, and the login stays blocked until an approved rule opens it |
| Missing check of the payee | The refund was due also when the right person had the money | It is due only if a wrong person has it because of the missing check |
| Complaint | A holding reply had no last day | The full answer comes by the end of business day 35 |
| Wrong entry | The table and [[Bank-Day]] gave different results | [[Bank-Day]] decides |
| Legal risks | Several were not named | **Sources and choices** lists them |

## Result

All three passed the text at commit c9b00fb. Each printed the last of these revisions there, and it covers all three rules.

```text
HND-01 6e037b324bd4af92bfeb4994dc82a9f7435d14be9d3f1d4ea12a023a0d52faa2
HND-02 9e36eb79884803c0cacdaafb61a89104caa84c8e6eeb1ef3eb2367205ed651e3
HND-03 943f34f3a687bfb8e8fe56c4e40d86d2be3a2afe6edcfb82a95e33c5d097c9ef
```

`python3 -B scripts/research.py --ready HND-03` prints the current revision. If it differs, this result no longer applies.

## What the owner should know

- **Report of a death.** Anybody can report it without proof. From then on nobody can order from the account until the bank has checked it. A false report therefore stops a customer. The law allows a refusal of a valid order only if other law forbids the payment, so this is a legal risk.
- **Late payment.** An order that waits because of such a report, a reported login or a stolen key can miss its time and end unpaid. The bank answers for that, so this is a legal risk.
- **Lost login.** Only that login is blocked and not the account. It stays blocked even if the report was false, until a rule for giving a new one is approved. The law wants it back once the reason has ended, so this is a legal risk.
- **Money back.** If another bank asks for money back, the answer is always no, even if the payee agrees. The payee can order a new transfer. The rulebook of the scheme expects a yes in that case, and the law asks the banks to cooperate, so this is a legal risk.
- **Stolen key.** A payment that already waits at the service still settles. If the key of the service is stolen, a payee gets the money only after the service has confirmed it another way, which can be later than the law wants. This is a legal risk.
- **Wrong payee.** If a payer reports a wrong payee before the payment is sent, it still goes out. The law would let the bank and the payer agree to stop it.
- **People and dates.** A named person decides each case. A deputy is called one business day before a date. Who comes after the deputy is not decided, see question A2 in [[Owner-Choices]].
- **Open cases.** Money of a dead holder, for example, stays where it is until the full rule is approved.

## Limits

- The law of BE and FR was read in unofficial copies.
- Whether a payer who was deceived counts as a case of fraud for a request to another bank was not checked in the guidance on reason codes.
- Instant payments, payments with MA, joint accounts and accounts of businesses are outside this set.
