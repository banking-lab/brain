# Installation evidence

Checked 30 December 2026. Question: how does a bank start an empty installation, upgrade it and come back from a backup without losing or repeating a payment? See [[Bank-Installation]] for the proposals and [[Installation-Cases]] for the public cases.

## Law for real banks

These acts apply to banks in the EU. The lab is no bank, so they guide the proposals and oblige nobody here.

| Source and locator | Finding | Limit |
|---|---|---|
| S613 [Regulation (EU) 2022/2554, Articles 9(4)(c) and (e), 11(8) and 12](https://publications.europa.eu/resource/celex/32022R2554) | Access is limited to approved functions. Every change to systems is recorded, tested, assessed, approved, carried out and verified in a controlled manner. Records of activity before and during a disruption stay accessible. Restores are tested periodically. After an incident the bank makes the checks and reconciliations needed for the highest data integrity, also when it rebuilds data from others, so that data agrees between systems | Original text of the Official Journal. Later changes were not checked. No method is prescribed |
| S614 [Delegated Regulation (EU) 2024/1774, Articles 17(1), 20(2) and 21](https://publications.europa.eu/resource/celex/32024R1774) | The function that approves a change is independent of those that request and carry it out. There are fall-back procedures for a change that fails, and emergency changes are assessed afterwards. Each member of staff, also of a provider, has one identity with one account. Duties are separated so that combined rights cannot get around controls. Shared accounts are limited. Emergency and administrator access is given when needed. Rights are looked through at least once a year, and every six months for critical functions | Original text of the Official Journal. Leaves the technical form open. The registry also lists a later consolidated text of this act, which other notes use |

Neither text says what a bank must tell others while its records are incomplete. SYS-08 is a local choice that carries out the idea of Article 12(7).

Morocco: the pages of Bank Al-Maghrib that were opened name no circular on information systems. The collection of its texts was not searched further. This is not evidence that no duty exists.

## How existing products do it

| Source and locator | Finding | Limit |
|---|---|---|
| S615 [Keycloak guide, Bootstrapping and recovering an admin account](https://www.keycloak.org/server/bootstrap-admin-recovery) | The first administrator is temporary and created at the first start or by a command. It must be removed by hand after a permanent one exists. The same command recovers lost access, with all nodes stopped | Living page. The documented version was not shown. One product, not a rule |
| S616 [OpenID Connect Core 1.0, Section 5.7](https://openid.net/specs/openid-connect-core-1_0.html) | Only issuer and subject together identify a user for certain. Email, telephone and name must not be used as unique identifiers | Assumes that a provider never gives a subject to somebody else |
| S617 [Kubernetes version skew policy](https://kubernetes.io/releases/version-skew-policy/index.html) | Mixed versions work only in a published range and order. A server does not skip a minor version | Parts of one system, not independent banks. Used as a comparison only |
| S618 [PostgreSQL 18, Continuous archiving, section on timelines](https://www.postgresql.org/docs/18/continuous-archiving.html) | After a recovery to a point in time the database starts a new timeline, so that later records do not overwrite those of the first history | Protects the log of the database. It says nothing about payments that other banks have already seen |
| S619 [PostgreSQL 18, pg_upgrade, step on reverting](https://www.postgresql.org/docs/18/pgupgrade.html) | Whether the old cluster can start again depends on the mode. In link mode it cannot be used once the new one has started | One product. No technology is selected |

**What the comparison shows.** Products mark a break in history or a point after which going back is unsafe. None of those read here can know that another bank has settled a payment in the lost interval. That needs facts from outside, which is why SYS-08 does not follow from the choice of a database.

## Independent challenge

A reader who had seen no proposal followed an empty bank to its end at commit `453978e` and wrote 25 counterexamples and ten things that look wrong but must be allowed. The most harmful were restored copies. An older copy looks healthy, so rules that act on unreadable history do not notice it.

| Subject | Where it went |
|---|---|
| Older copy at the payer, payee and FR, revived rights, reused numbers | SYS-08 |
| First stranger becomes administrator, one person acts as two, last administrator lost | SYS-01, SYS-02, SYS-05 |
| Same identifier at another provider, failure of the provider | SYS-04 |
| Two releases send, half-finished migration, changed meaning of the same order, going back too late | SYS-06, SYS-07 |
| First money, two different opening balances, false address or key, early listing | SYS-03, SYS-09 |
| Access by the vendor and dependence on it | SYS-10 |
| A bank that leaves, and its evidence | Open, question 75 in [[Owner-Choices]] |

## What a second reader changed

A reviewer walked through the first draft with times and amounts and found seven serious gaps. All are corrected and have a case.

- With one administrator left nobody could approve a successor, and a change of provider locked everybody out.
- No money could reach an account after the opening, so a bank could not join later.
- After a restore a payment inside the bank was lost in silence, because no other bank knows of it. A withdrawn order was sent again.
- The repeated order key was expected to find the first order, although no other bank ever sees the key. The rules would have paid twice.
- A closed bank owed refunds that it was not allowed to book.
- Going back to the old release revived a login that had been blocked during the upgrade.

A second reading found four more in the corrected text. Holds could stay for ever after a restore. Without a record of keys nobody could order again. A refund during an upgrade kept the bank closed. An administrator who suspended the other one first could not be stopped.

## What a fresh reader found after the merge

A reader who had seen none of the earlier work followed seven dated lives through all rules at commit `0291994` and reported 17 points. All are corrected, and each serious one has a case.

- Two other notes read a missing order in a restored system as proof that nothing had happened. Following them would have paid twice. SYS-08 now comes first for every such rule.
- An order that looks unsent had no end if nobody could prove that it had not been sent. Returns and payouts were not covered at all.
- A payment proven while its hold still stood went to the wrong rule, and a proven debit could exceed the balance because a credit was missing.
- A first administrator could enter an accomplice as reserve approver. A provider lost for good locked the bank out.
- No rule said how a customer gets a first login, what a closed bank does with money on its way, or what happens to payments booked with a stolen key.

[[Installation-Cases]] also answers the first journeys on the public list of Banking Lab evals, which was written before the coverage map was seen: the empty installation, the first configuration, the first administrator, staff, internal accounts and opening balances, joining a service, keys, a new release and a restore. Prices, a yearly close, customers taken over from an older system and a bank that leaves are not covered here.
