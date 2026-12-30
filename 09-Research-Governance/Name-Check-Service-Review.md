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

All readers found nothing that must be fixed at commit fa20265. The text of these 13 rules has not changed since. A later correction in [[Bank-Start]] moved six of the revisions, because these rules build on it. One reader found at commit 6879b95 that it agrees with them and with the four runs. Together these revisions cover all 13 rules.

```text
NCK-03 f462668cd9a620d24f3343164d323309c16ad3e3c5a6bcfdc2791a13d5e2ce3c
NCK-04 fb9ac116e4cb7e4fb33893c99321fb1c6a7761a3abc2411784318b467372f8ee
NCK-05 41572b4cb03f9d8685f56c4322c323d509c13e8391cae2966cfa9d7804bc9355
SVC-01 02e7f3e38d1f622c010b72ae8cb14e0105ca281364b0c83e6c407c632a0d3b9c
SVC-03 11ecad1b873a113dfd53f2c970675cc442533466dd38898aee0ffab9a18d475d
SVC-05 4df7b5f0088604c9510c0d1a0403499ab51562253dec3b38eab43dee084cca54
SVC-07 9f387667beb4a2f0dec585a9875ec8c93dd860247db1887d4950577d2c5f3017
SVC-08 90d5c77765f22a2b8aebee418964eb1c7d2a6d9194747f3016038c1ad326458f
```

`python3 -B scripts/research.py --ready NCK-03` prints the current revision of that rule. If a revision differs, this result no longer applies to it.

## What the owner should know

- **No answer about a name.** Until the link for the check has started, a bank refuses orders to the other bank. The law allows that only if a law forbids the payment, or perhaps if the contract says that such payments are not offered yet. If the link fails later, payments go on, and the payer reads that the name is not verified. A closed bank gives no answer either, and neither does a bank that gets a question with a wrong signature. The law wants a check before each order. Both are legal risks.
- **Stolen key of the check.** One report ends the checks for the rest of the run, and orders go on. The law wants a check before each order, so this is a legal risk.
- **Refund after a false check.** If a check was not done as the law wants, for example because of a stolen key, and the money reached a wrong payee, the payer's bank must refund it. An operator has until the end of the next business day to decide, and the refund may take one business day more. The law wants it without delay, so this is a legal risk.
- **Names.** Only spellings that the run declares count as a match. Capitals alone can cause a warning. The law wants the payer to see the name of the holder when the entry almost matches, so this is a legal risk.
- **Too many checks.** After ten names without an order there is an alert, and nobody is stopped until a person decides. The bank that answers counts too and may read the names. This goes further than the rulebook of the scheme allows, and the law on personal data was not read. This is a legal risk.
- **Loss of the service.** If the service loses its records, the run is over. Payments under way have no proven result, and the payer's bank must still answer for them. Both banks refuse new orders to each other. This is a legal risk.
- **Statement without the payment.** The payee waits until the payment itself arrives, although the money is there. The law wants it available at once, so this is a legal risk.
- **Rejected payment.** The release causes one on purpose. FR switches off receiving after BE has sent. BE then answers to its customer for a payment that was not carried out, so this is a legal risk.
- **Stopping a bank.** The service can switch off the sending or receiving of a bank for a reason of security. Only all three sides can switch it on again, and no longest time is set. Until then new orders that need this part are refused. A payment under way can be rejected, and the payer's bank answers for it. A bank may refuse a valid order only if a law forbids the payment, a bank must be able to receive transfers from the whole Union, and the rules on access to a payment system must be fair and proportionate. This is a legal risk.
- **No answer from the service in time.** A payment whose finding comes too late ends unpaid, and the payer's bank answers for it. This is a legal risk.
- **People.** The service needs three people who work for no bank.

## Limits

- That no reason code fits a flag that is off for a time follows from S176. Two readers named, between them, pp. 3, 6, 8, 9, 14, 15 and 19 for it. The guidance does not say so in words. The entry of S176 in [[Source-Registry]] names fewer pages.
- The law for payment systems, for example on recovery and access, was not searched.
- The specification of the interface between banks, the recommendations on names and Annex II of the rulebook were not read.
- Instant payments, payments with MA, a new key and a restored store are outside this set.
