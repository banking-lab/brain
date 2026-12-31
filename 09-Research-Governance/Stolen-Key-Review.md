# Stolen key review

31 December 2026. Scope is STK-01 in [[Stolen-Key-Stop]] with [[Stolen-Key-Cases]]. This is a documentary review by agents. Nothing was executed. The review gives no owner approval, legal conclusion or builder release.

## Why this rule

The first release only has to recognise the events of 42 rules and stop safely. For a stolen key an approved rule said what the bank does. No approved rule said what the clearing service does, or what becomes of messages from before the report. Two approved notes also seemed to differ: [[Signing-Keys]] isolates a message that a stolen key signed, and [[Handed-Over-Cases]] lets one settle that already waits. The rule changes no approved note. It builds on approved rules only and reaches no open gap.

## Method

Three readers who did not write the text read it without editing. One first listed the situations from the approved notes alone, then walked the rule and recomputed every balance in the cases. The second opened the sources and compared the legal statements with them. The third read the full difference, the links and the approved passages that the text uses. The text was corrected after each reading until all three passed the same commit.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| The two notes | They seemed to contradict each other | They do not. [[Signing-Keys]] isolates only as long as no rule on theft is approved, and a message that has passed keeps its result. The time of the report divides the two |
| Repeat of a genuine message | A thief sends a genuine payment a second time. Found valid, it would have settled twice | The service first looks for the same item, and a repeat has no effect |
| Cancellation by a message ID | A forged item with the ID of a genuine one would have cancelled the genuine one | The bank names it by its time of receipt |
| List for the owner | It left out ended items, so a sign of the theft could have stayed hidden | It names every item of the run |
| Requests while the service is down | They would have been lost before a late pass | They are written down with their time and entered first |
| Statement of midnight | Nothing said how the bank gets it while the key of the service is stopped | It is read out by the second path |
| False rejection that settles after all | The bank would have booked the exposure twice. One reader had proposed this and passed it, and another found it | The line of SCT-18 for a false rejection applies |
| Money of the thief | Nothing said that the news is a sign of crime money | CHK-12 applies at once |
| Limit of a source | The text read as if S632 protected everything before the report | It protects what was held before the theft, and the note says so |
| Legal risks | Six were missing or sounded smaller than they are | They are named |

## Result

All three readers found nothing that must be fixed at commit 4ca2f81.

| Reader | Readings |
|---|---|
| Situations, cases and balances | Found points at d667185, c52cff1 and 0a76b7b, passed 4ca2f81 |
| Sources and law | Found points at d667185, passed c52cff1, 0a76b7b and 4ca2f81 |
| Full difference and links | Found points at d667185 and c52cff1, passed 0a76b7b by mistake, see above, and passed 4ca2f81 |

```text
STK-01 4373e87e4bf79c730a9ce2d6e942acaddefbe78af5efa7176b76310bb89bc2f6
```

`python3 -B scripts/research.py --ready STK-01` prints the current revision. If it differs, this result no longer applies.

## What the owner should know

- **Forged payments from before the report.** One that the service received before the report settles unless the bank finds it on the list and has it cancelled before the next window. The money is then gone. The advice of NIST protects more. Whether such a settlement is final in law is open. This is a legal risk.
- **No new key.** The law asks a bank to have a way to replace a stolen key. This release has none. The bank whose key was stolen sends nothing more until the end of the run. If the key of the service was stolen, the bank on that link sends nothing more either, although it did nothing wrong. This is a legal risk.
- **Orders that end unpaid.** That happens to orders held during the stop, to a genuine payment that nobody confirms in time, and to one that a forged message cancelled or rejected. The payer's bank must answer for them, so this is a legal risk.
- **False report.** One word without proof is enough for the stop. A false one stops the bank's sending until the bank has shown that the key was safe, and for the rest of the run if it cannot. The payer's bank then answers for the unpaid orders too, so this is a legal risk.
- **Payee waits.** If the key of the service is stolen, money that has settled is credited only after a confirmation by telephone or another second path. The law wants it available at once, so this is a legal risk.
- **Who bears the loss.** A payee can keep money that no customer sent, and can use it until compliance has recorded a suspicion. A payer can keep money that was given back although the payment settled. A bank is short of it, also one that did nothing wrong if the key of the service was stolen. The other bank always refuses to give it back. The law gives a bank a claim in some of these cases, and the rule does not carry it out. Question 83 in [[Owner-Choices]] stays open. This is a legal risk.
- **No report to an authority.** The law asks a real bank to report a major incident and to tell its customers if it touches their money. The release only records the theft. This is a legal risk.
- **Personal data.** Account numbers of payees and names of payers are read out over the second path. The law on personal data was not compared, so this is a legal risk.
- **Value.** 30 minutes for the list and for each call after a pass is a proposed value.

## Limits

- Two keys that are reported at the same time on both links were not followed in detail.
- Which law binds the service itself, and whether it is an intermediary under S077 Article 92(1), was not checked. National law, the rules of the scheme on a forged item and later changes to S613 and S614 were not read.
- Instant payments, payments with MA, the link for name checks and a new key are outside this rule.
