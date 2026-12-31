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
| Legal risks | The refusal of orders while a flag is off or before the check link works, and the power of the service to stop a bank, were not named | They are named |
| Decision after a false check | Its time had no beginning | It begins when the bank learns that a wrong payee has the money |

## Result

All three readers found nothing that must be fixed in the rules at commit efad830. Together the revisions below cover all 13 rules.

| Reader | Commits that were read last |
|---|---|
| Run, balances and the four runs | Passed 4525eaa, fa20265, 6879b95 and efad830 |
| Sources and law | Passed 4525eaa and fa20265, then found two missing legal risks in the version before efad830, passed efad830 |
| Full difference and links | Passed 4525eaa, fa20265 and efad830 |

No action of these 13 rules has changed since fa20265. A correction in [[Bank-Start]] and the added statements on legal risks moved the revisions. The owner chose to approve on 30 December 2026 at 23:39:54 UTC, before these risks were named. That choice is not recorded as an approval of the present text.

```text
NCK-03 b0e295ab2be5b43d68ac45aa1a67d3dc6ae60c4912bd4807d66d2c39f9d87404
NCK-04 e320e5da66148b60d61a18fafbad55215009b2d8dbe1d3a0101bf2a1855c0d66
NCK-05 ff0f049457365f7df94cbe036e3c1c29aa96414673289983e831b53667eb1944
SVC-01 bc5a31ff55883756a7c1a2ccf902aefb9eb1134cc4a63ca08ebf20173ff0012e
SVC-03 b322c48e2810045dc24bd562a47d31d0e9d45ca12880e55b236d73ac6c8771a5
SVC-05 e601852ea6f9cde3d502e41a06adb0f2cf96d95c308cddd3f0acfc49b50fe932
SVC-07 854a358e7a348df0344b5d0ef23ac45c06782035b93f89aa24ba8df310ffeb0e
SVC-08 cb8399cc85e76f71a39eb32d62e38c4b338c36a99039ae5c3d50cd631ef70e0b
```

`python3 -B scripts/research.py --ready NCK-03` prints the current revision of that rule. If a revision differs, this result no longer applies to it.

## What the owner should know

- **No answer about a name.** Until the link for the check has started, a bank refuses orders to the other bank. The law allows that only if a law forbids the payment, or perhaps if the contract says that such payments are not offered yet. If the link fails later, payments go on, and the payer reads that the name is not verified. A closed bank gives no answer either, and neither does a bank that gets a question with a wrong signature. The law wants a check before each order, and the rulebook of the scheme expects a reason where a bank can give one. Both are legal risks.
- **Stolen key of the check.** One report ends the checks for the rest of the run, and orders go on. The law wants a check before each order, so this is a legal risk.
- **Refund after a false check.** If a check was not done as the law wants, for example because of a stolen key, and the money reached a wrong payee, the payer's bank must refund it. An operator has until the end of the next business day to decide, and the refund may take one business day more. The law wants it without delay, so this is a legal risk.
- **Names.** Only spellings that the run declares count as a match. Capitals alone can cause a warning. The law wants the payer to see the name of the holder when the entry almost matches, so this is a legal risk.
- **Too many checks.** After ten names without an order there is an alert, and nobody is stopped until a person decides. The bank that answers counts too and may read the names. This goes further than the rulebook of the scheme allows, and the law on personal data was not read. This is a legal risk. Whether a bank may stop the checks of a login is not settled.
- **Loss of the service.** If the service loses its records, the run is over. Payments under way have no proven result, and the payer's bank must still answer for them. Both banks refuse new orders to each other. This is a legal risk.
- **Statement without the payment.** The payee waits until the payment itself arrives, although the money is there. The law wants it available at once, so this is a legal risk.
- **Rejected payment.** The release causes one on purpose. FR switches off receiving after BE has sent. BE then answers to its customer for a payment that was not carried out, so this is a legal risk. Until FR receives again, BE also refuses new orders to FR, and no longest time is set. A bank may refuse a valid order only if a law forbids the payment, and a bank must be able to receive transfers from the whole Union. This is a legal risk too.
- **Stopping a bank.** The service can switch off the sending or receiving of a bank for a reason of security. Only all three sides can switch it on again, and no longest time is set. Until then new orders that need this part are refused. A payment under way can be rejected, and the payer's bank answers for it. A bank may refuse a valid order only if a law forbids the payment, a bank must be able to receive transfers from the whole Union, and the rules on access to a payment system must be fair and proportionate. This is a legal risk.
- **No answer from the service in time.** A payment whose finding comes too late ends unpaid. The same can happen while the service is closed because its records cannot be read. The payer's bank answers for it, so this is a legal risk.
- **People.** The service needs three people who work for no bank.

## Limits

- That no reason code fits a flag that is off for a time follows from S176. Two readers named, between them, pp. 3, 6, 8, 9, 10, 14, 15 and 19 for it. The guidance does not say so in words. The entry of S176 in [[Source-Registry]] names fewer pages.
- The law for payment systems, for example on recovery and access, was not searched. Only S077 Article 35(1) on access was read, without its exceptions.
- The specification of the interface between banks, the recommendations on names and Annex II of the rulebook were not read.
- Instant payments, payments with MA, a new key and a restored store are outside this set.
