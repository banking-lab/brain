# Bank keys evidence

Checked 30 December 2026. Question: how do banks and payment services create, confirm, change and withdraw the keys that prove who sent a message, and what do they ask before a new link carries payments? See [[Bank-Keys]] for the proposals and [[Bank-Keys-Cases]] for the public cases.

## Law for real banks

| Source and locator | Finding | Limit |
|---|---|---|
| S614 [Delegated Regulation (EU) 2024/1774, Articles 6(2)(d), 7 and 14(1)](https://publications.europa.eu/resource/celex/32024R1774) | A bank has requirements for the whole life of its keys, from creating and renewing to revoking and destroying. It protects them against loss, unauthorised access, disclosure and change. It has a way to replace keys that are lost, compromised or damaged. It keeps a current register of all certificates and the devices that store them, at least for what supports critical or important functions, and renews certificates promptly before they expire. Data stays authentic while it is transmitted | Original text of the Official Journal. The part read here sets no age of a key, no overlap and no way to confirm one. The lab is no bank, so it guides the proposals and obliges nobody here |

Morocco: no text on this subject was searched for in this task. [[Installation-Evidence]] notes what was opened earlier. This is not evidence that no duty exists.

## How payment services do it

| Source and locator | Finding | Limit |
|---|---|---|
| S631 [Deutsche Bundesbank, EBICS procedural rules, effective 5 October 2025, points 3 and 5.1.3](https://www.bundesbank.de/resource/blob/964236/6f3129a9aab710eae9b2939e0021a7bc/472B63F073F071307366337C94F8C870/2025-10-05-verfahrensregeln-ebics-data.pdf) | Both sides send public keys over the link and compare their hash values with signed letters or another separate channel. Only then are the keys activated. The Bundesbank creates a new key once a year and accepts the old one beside it for at most three months. A compromised key is reported without delay and revoked. A report by telephone is confirmed at once in writing with a signature. After a revocation everything signed with the key is rejected. New keys need new letters | English translation, the German text decides. One central bank and one protocol. It rejects where the lab isolates |
| S633 [TIPS User Testing Terms of Reference, version 1.2 of 11 October 2023, points 2.1 and 2.2](https://bundesbank.de/resource/blob/770100/7f3977a88fabc07e969f8d43c59b1ab6/472B63F073F071307366337C94F8C870/tips-user-testing-terms-of-reference-data.pdf) | A participant first shows that it can communicate at all. It then runs named certification cases in a separate test environment. A national central bank checks the evidence before the participant can use the functions in production | Instant payments at one service. A later version was not looked for |
| S634 [TIPS certification test cases, version 1.3.00 of 30 June 2025, sections 1 and 2.1](https://www.ecb.europa.eu/paym/target/target-professional-use-documents-links/tips/shared/pdf/tips_certification_test_cases_participant.pdf) | Cases cover sending a payment, accepting one, a recall and its answer, and an investigation. A participant can certify for receiving first and for sending later. The set does not claim to be complete | The section read names no case with a wrong key |

## General advice on keys

| Source and locator | Finding | Limit |
|---|---|---|
| S632 [NIST SP 800-57 Part 1 Revision 5, sections 5.3.6, 5.5, 7.4, 7.5 and 8.3.5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf) | A key that signs is used for about one to three years at most and destroyed at its end. The public part can check older signatures for longer. Anybody who suspects a compromise should report it. A compromised key signs nothing more. A signature made before the compromise can still have value if the receiver has kept the message since before that time. The notice names the key, the time and the reason, and the receivers then decide how to treat older messages | Guidance for federal agencies of the United States. No rule for banks |

## What the comparison shows

- A second path for fingerprints, a dated change with an overlap and new confirmation after a theft are established practice in S631. KEY-02, KEY-04 and KEY-05 follow it.
- S631 rejects what a revoked key has signed. KEY-05 isolates instead, because a rejection at a clearing service is a result: the payer gets the money back, and the payment cannot go on if the report was false.
- S632 explains why the receipt time decides after a theft. Only the receiver's own record shows that a message existed before the thief had the key.
- S633 and S634 test in a separate environment before production, and the parts are certified on their own. KEY-07 follows this. The step with a wrong key and the check after each change are additions of the lab.
- The sources read here do not say what a bank does with a payer's money after a forged rejection. KEY-06 joins the existing rules of the lab for that.

## Independent challenge

A reader who had seen no proposal followed one payment of €50 from BE to FR through the keys on 30 December 2026, at commit `ef8ef56`. The reader named 14 situations and seven gaps in the older text. The most harmful were a false rejection signed with the key of a service, a restored copy that revives a stolen key, a thief who reports the theft and offers a new key, and a repeat that is held as isolated because its first copy came too late. The rules and cases answer each of them, except the loss between the banks, which is question 83, and the approved clearing rules, which do not mention a stolen key.

A second reader then walked the first draft, commit `466c4d4`, through its cases and 14 situations of its own. It confirmed the sources. It found three serious faults, which are corrected. A restored copy could make a stolen key valid again. The end of one side's key stopped the messages of the other side as well. A forged message could keep the message ID of a genuine one. The same reader then read the corrected text and found that a denied report still stopped the bank from signing, that a restore could renew a pause that had ended, and that a false booking by FR led to rules that did not fit. These are corrected too.
