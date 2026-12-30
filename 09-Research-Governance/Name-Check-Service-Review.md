# Name check and service review

30 December 2026. Scope is NCK-01 to NCK-05 in [[Name-Check-Link]] with [[Name-Check-Cases]] and SVC-01 to SVC-08 in [[Service-Setup]] with [[Service-Setup-Cases]]. They build on approved rules and on LAU-01 to LAU-06 in [[Bank-Start]]. NCK-03 and SVC-07 also build on HND-01 and HND-02 in [[Handed-Over-Cases]]. This is a documentary review by agents. Nothing was executed. The review gives no owner approval, legal conclusion or builder release.

## Why this set

The first release needs to know how one bank asks the other whether a name fits an account number, and how the simulated clearing service is set up, opened, restarted and closed. No rule said this. The sets for opening a bank and for the service name each other, so they were read together. They reach only approved rules, each other, INF-01, HND-01 and HND-02, and no open gap. INF-01, HND-01 and HND-02 are decided first or together with this set.

## Method

Readers who did not write the text read it without editing. One followed the rehearsal and the four runs of [[First-Run-Values]] through every step and recomputed all balances. The second opened the sources and compared the legal and scheme statements with them. The third read the full difference, the links and the approved passages that the text uses. The text was corrected after each reading until none of them found anything that must be fixed.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| Two starts at once | Both could take the same number and run the same pass | Every start takes a new number outside first, and only the newest start counts |
| Store that cannot be read for a moment | It counted as lost, and the run was over | The service waits and tries again. Two people record a loss |
| First statement | It could not show the opening position | It begins at zero and shows the position as a change |
| Rejection without a code | The bank could have set the notice apart, and the payer would have waited | The notice has a fixed content, and the bank uses it at once |
| Loss of the service | No rule closed the way at the banks | Both banks count the link as off |
| Test questions | No rule caused them, and a closed bank could not have asked | They are named, need no entry and count for nothing |
| Count of checks | The answering bank cannot know whether an order followed | It counts every question for one account number |
| Second answer | One with a wrong signature could have cancelled a good match | Only an answer that passes the test counts |
| Decision after a false check | Its time had no beginning | It begins when the bank learns that a wrong payee has the money |

## Result

All readers found nothing that must be fixed at commit fa20265. Together these revisions cover all 13 rules.

```text
NCK-03 e7fca82eb6bcba78ac496a18edb290510817930c14f54bc9c36436ffc5de700e
NCK-04 e240e80ecd394b41c4db12c8c324cb3a3d79a1c3bf6d8fac4afb3766ff616849
NCK-05 3649f23961538b77c14b2bc09468a7fb8aeda28676b946d5798f6f598ae3257d
SVC-01 523d4b6bf7ebdca826dd4a7bf792efd5e16b7ff42f4f5e394b4d21b4ff79da60
SVC-03 11ecad1b873a113dfd53f2c970675cc442533466dd38898aee0ffab9a18d475d
SVC-05 29c78a81624d71cfff5f59c1c231dc6131819c372ef139a4eebd7e55e16ca708
SVC-07 9f387667beb4a2f0dec585a9875ec8c93dd860247db1887d4950577d2c5f3017
SVC-08 878ff16d344f9e4eb58e607e3af0d0aead31ae739e70cc401a41a54d5e78a0d0
```

`python3 -B scripts/research.py --ready NCK-03` prints the current revision of that rule. If a revision differs, this result no longer applies to it.

## What the owner should know

- **No answer about a name.** Until the link for the check has started, a bank cannot send a payment to the other bank. If it fails later, payments go on, and the payer reads that the name is not verified. A closed bank gives no answer either.
- **Stolen key of the check.** One report ends the checks for the rest of the run, and orders go on. The law wants a check before each order, so this is a legal risk.
- **Refund after a false check.** If a stolen key led to a wrong payee, an operator has until the end of the next business day to decide, and the refund may take one business day more. The law wants it without delay, so this is a legal risk.
- **Names.** Only spellings that the run declares count as a match. Capitals alone can cause a warning. The law wants the payer to see the name of the holder when the entry almost matches, so this is a legal risk.
- **Too many checks.** After ten names without an order there is an alert, and nobody is stopped until a person decides. The bank that answers counts too and may read the names. This goes further than the rulebook of the scheme allows, and the law on personal data was not read. This is a legal risk.
- **Loss of the service.** If the service loses its records, the run is over. Payments under way have no proven result, and both banks refuse new orders to each other. This is a legal risk.
- **Statement without the payment.** The payee waits until the payment itself arrives, although the money is there. The law wants it available at once, so this is a legal risk.
- **Rejected payment.** The release causes one on purpose. FR switches off receiving after BE has sent. BE then answers to its customer for a payment that was not carried out, so this is a legal risk.
- **Stopping a bank.** The service can switch off the sending or receiving of a bank for a reason of security. Only all three sides can switch it on again. When a service may do this was not researched.
- **People.** The service needs three people who work for no bank.

## Limits

- That no reason code fits a flag that is off for a time follows from S176. Two readers named, between them, pp. 3, 6, 8, 9, 14, 15 and 19 for it. The guidance does not say so in words. The entry of S176 in [[Source-Registry]] names fewer pages.
- The law for payment systems, for example on recovery and access, was not searched.
- The specification of the interface between banks, the recommendations on names and Annex II of the rulebook were not read.
- Instant payments, payments with MA, a new key and a restored store are outside this set.
