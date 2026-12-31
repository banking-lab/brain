# Release origin evidence

Checked 31 December 2026 for [[Release-Origin]]. The question was what proves that a piece of software comes from its vendor, also the first time, what this proof cannot show, and how payment services change their software while payments wait. The cases are in [[Release-Origin-Cases]].

## What proves the origin

| Source and locator | Finding | Limit |
|---|---|---|
| S894 [The Update Framework, specification 1.0.37 of 8 October 2026](https://theupdateframework.github.io/specification/latest/), non-goals 1.4, goals 1.5.2, root role 2.1.1 and step 5.2 | It does not secure the first installation. People must check a file that they fetch by hand in another way. It protects against a false file, an older file and an old list that is presented as new. If enough of the main keys are stolen, new ones must come by another way, and it is safest to assume that attackers have taken over the machines | A design for software updates of any kind. It asks for several keys with a threshold. The lab proposes one key and a comparison between parties |
| S895 [SLSA 1.2, verifying artifacts](https://slsa.dev/spec/v1.2/verifying-artifacts), introduction and steps 1 and 2 | A statement on how a file was built does nothing unless somebody inspects it against what they expected | About how a file was built. S223 is another page of the same standard |
| S896 [NIST SP 800-218, version 1.1, practices PS.2 and PS.3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf) | A vendor should give those who acquire its software the means to check it, for example check values on a well secured site and signatures. It should keep each release and its check data, for example in separate places | Advice to vendors in the United States |
| S897 [CISA advisory AA20-352A, last revised 15 April 2021](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a), supply chain part and mitigations | Attackers put a harmful file into the software of a vendor before it was signed. It was then signed with the vendor's genuine certificate. The advice is to rebuild from trusted sources, to treat every credential that the software used or stored as known to the attacker, and to remember that not every customer with the file was attacked further | One case from 2020, in an archived page |

## What a law adds

- S614 is the delegated regulation on the systems of EU banks. Its Article 16(7) asks for controls that protect the integrity of source code that a provider delivers. Its Article 16(8) asks that software of a provider, and where feasible its source code and code from open-source projects, is analysed and tested before real use. It names no signature and no comparison.
- S614, Article 17(1), asks that whoever approves a change is independent of those who request it and carry it out, that there is a way back, and that an urgent change is assessed again afterwards. The draft asks for this later look, and for one checker who neither requested nor fetched the release. The other checker may have done so, which is weaker than this text. [[Installation-Evidence]] holds more of it. The row of S614 in [[Source-Registry]] does not name Article 16, because approved rules rest on that row.
- S724 is the regulation on products with digital elements. Its Annex I, Part II, point 7 asks a manufacturer for a way to distribute updates securely. Article 71 lets most of it apply from 11 December 2027. Whether it covers the vendor of the lab was not examined. Its Article 14 has applied since 11 September 2026. [[System-Fault-Evidence]] holds what a maker has to report and to tell its users.
- S613, Article 9(4)(e), asks a bank to test, approve and verify changes. [[Installation-Evidence]] holds it.
- S613, Articles 28 to 30, on providers and contracts with them, was not examined. Its Article 19 on reports of a failure is in [[Data-Leak-Evidence]].
- For Morocco no text on this subject was searched for. This is no evidence that no duty exists.

The lab is no bank, so none of these obliges anybody here. No text that was read says that a bank must compare a release with another bank. That is a proposal.

## How payment services change their software

| Source and locator | Finding | Limit |
|---|---|---|
| S706, sections 2.1 and 2.4, and table 4 | The plan for June 2026. T2 and T2S were to change after the end of Friday's business day, with a message to the public at each step. Because message formats changed, T2 was to take no payment dated beyond the change. TIPS, the instant service, was to change step by step from Monday to Friday and to go on settling. During two hours on the Friday evening its users could meet minor rejections. Moving money between TIPS and T2 was to stop from Friday 18:00 until about noon on Saturday | A plan from before the change. How it went was not read. It does not say how the records are compared |
| S703, as [[Outside-Change-Evidence]] reports it | Instant payments were planned to pause for everybody for 30 minutes at night when a message version changed in 2024 | A plan. A change of messages and not of the software of one service |
| S770 [Regulation (EU) 2024/886, Article 1(3), new Article 11(1c)](http://publications.europa.eu/resource/celex/32024R0886) | It lifts the penalty for accounts that cannot be reached for instant payments, if planned maintenance is foreseeable and short, or if the whole scheme is down as planned. Customers must have been told in advance | It speaks of penalties and only of being reachable. It does not name the duty to offer sending, and it gives no number of minutes. A pause that runs over and an urgent one without notice are not named |

## What follows for the rules

- The first trust cannot come from the release (S894), so REL-01 needs a way outside it.
- A list with a number and a last day is taken from S894. It answers the old file and the old list.
- A signature can cover a harmful file (S897). REL-02 adds the comparison, which finds a file made for one bank only. It would not have found the file in S897, because many customers received the same one. REL-05 is for that case.
- S897 supports the clean copy and the new keys in REL-05. That an entry of the false release proves nothing by itself follows from the design of the lab, where the release writes the store and feeds the outside record.
- Closed days for the ordinary service follow the way of T2 in S706. Unlike T2 the lab lets waiting items cross the change, because the message version stays the same.
- The pause of the instant service is weaker than what TIPS planned. It is simpler to test and has a legal risk for a real service. The question is with the owner as number 161.

## Not found or not used

A draft paper of the EU agency for cybersecurity on update mechanisms, marked version 0.1 of May 2026, was opened. It is a draft and supports the same points, so no rule rests on it. How a payment service proves to its banks that its records are the same after a change was not found in a public text. The two lists in REL-08 are taken from SYS-06.
