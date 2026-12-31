# Customer side review

30 December 2026. Scope is NTC-01 to NTC-06 in [[Payment-Notices]], SEE-01 to SEE-06 in [[Payment-View]], CUS-01 to CUS-06 in [[First-Customers]] and INF-01 in [[Account-Contract]], with their cases in [[Customer-Side-Cases]] and [[Bank-Setup-Cases]]. These are 19 rules. This is a documentary review by agents. Nothing was executed. The review itself gives no owner approval, legal conclusion or builder release.

## Why this set

[[First-Release]] needs what these rules say, in its steps 4 to 6. The longer drafts cover every product, joint accounts, agents and businesses, and many of their rules build on more than a hundred others. These short rules build only on approved rules and on each other. INF-01 was approved before, but the French order that sets the content of a contract could not be read then. The owner supplied it, and the list grew.

## Method

One reader followed each event of a payment through the notices and the view and recomputed the cases. A second one compared the claims about the law with their sources and the French order, item by item, before seeing the comparison of the author. A third one read the full difference and the links to approved text. All worked without editing. They read the text twice and then confirmed the last corrections.

## Main findings

| Subject | Problem | Correction |
|---|---|---|
| Money that waits | A payee was told nothing about money in suspense, although an approved rule asks for it | One notice by the end of the day, without a reason |
| After money was given back | A later result could announce a second credit | A row of its own for each later result |
| Never sent | A payment that was debited and never left had no text | It did not take place, and the money is back |
| Withdrawal | A request after the sending was told that the order waits | Only an order that can still be withdrawn waits |
| Hidden reason | Some texts let the customer guess that a check was behind a refusal | One text for every check, block and restriction |
| Wrong attempt | The words after a refused right let a payer order twice | The text asks to check first |
| Wrong block | A block without a good ground lasted until a visit | Two people end it at once |
| Contract at FR | Powers, death, secrecy, joint accounts, cheques, overdraft, personal data, mediator and the right to an account were missing | **More at FR** in [[Account-Contract]] |

## Result

The three readers passed the text at commit 22c9ebf. The reader and the reviewer of the full difference read these revisions. The reviewer of sources passed the sources at the same commit. A later merge of main did not move them. The first five cover the 18 new rules.

```text
NTC-01 1487acb420f8d083ed61e45e2f7b1103f2b1e0c2a68f8bcf3ffd3d0a3f5dac49
NTC-04 526a789df30f269ff59efc8a4335c6654b3fb2a9ddcb5b9ed2a85ec1e5443da2
NTC-06 dbf5ad27ecc7306381e52d4c4d1dd0e5f8b08731e6d1d8d4829b04dbd99c8d54
SEE-05 b075cc7a0bb39fbc6fa969e803028ce221143f112f7bc6afb3323d64c240bb99
SEE-06 343980330dfdc37af19f20e66dc02a612025edf1254cac686650b4f167623665
INF-01 031822b3a6911ca5761320ffb49e05c53ba4aebe6ffcff1db8d28fc556a8ce13
```

`python3 -B scripts/research.py --ready NTC-06` prints the current revision, and the same works for the others. If one differs, this result no longer applies to it.

## What the owner should know

- **One neutral text.** A customer whose order or account is blocked does not read the true reason. The law asks for the reason unless other law forbids it, so this is a legal risk.
- **The name as typed.** The bank names the payee as the payer entered the name. A court asked, for cards, for facts that identify who was really paid. This is a legal risk if the name was wrong.
- **A stolen login.** Orders given since then wait. If one was real and misses its last window, the bank may owe the loss.
- **Not for real people.** Only invented people get an account, and no other provider can look at an account or start a payment. A real bank could do neither.
- **Never “credited”.** The payer reads that the bank of the payee has the money, because no message proves more.
- **Locked out.** A login is handed over in person only. Without one the holder cannot order until the next visit.
- **Wrong attempts.** Five block the login for one hour, and five more until a visit.

## Limits

- A Moroccan account, every other product and a customer who cannot read a text are drafts in other notes.
- The French order for people who act professionally was not compared, and no rule covers the brochure on the rights of consumers.
- Later changes of the Belgian law on tax residence were not read.
