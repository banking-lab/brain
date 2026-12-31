# An order with a dead holder's login

Draft for owner review · 2026-12-31 · This rule covers a payment from an account at BE or FR that somebody ordered with the login of a dead holder before the bank knew of the death. Whether the bank must give the money back is an open question of law, Q050 in G020, see [[Dead-Holder-Login-Law]]. Every sentence here is a proposal. The shared evidence and failure rules are in [[Business-Specifications]], the public examples in [[Dead-Holder-Login-Cases]].

| Rule | Condition | Result |
|---|---|---|
| DLG-01 | A bank at BE or FR learns that the only holder of an account has died, and a payment was ordered with that person's login after the death and before the bank knew of it | Record the times named below, stop the login and look through the payments since the death. Ask the payee's bank for the money. Until the owner has picked a result for the lab, the last decision maker decides whether the money goes back to the account, writes down the ground and calls it no statement about the law. Nothing is booked before that decision, and nothing twice. |

## What the bank does in every case

1. *Record four times:* the death, the moment at which the bank learned of it and how, the arrival of the order, and the debit. Record too whether the order passed strong authentication.
2. *Stop the login* as ACC-15 says as soon as a death is reported.
3. *Look through the payments* since the death, once it is proven. List each one that was ordered with the login after it. A payment that the holder ordered before belongs to ACC-17.
4. *Ask for the money.* EXC-10 says how the bank asks the payee's bank.
5. *Keep apart what comes back.* ACC-30 credits it once and keeps it for the estate.
6. *Decide.* The last decision maker, as **When the rules leave a doubt** in [[Account-Lifecycle]] names that person, decides by the end of the next business day after the death is proven or records why that was not possible.

## Limits

- An order under a recorded power stays with ACC-17 and G016. So does every such payment at MA.
- An account with several holders stays with the rules in [[Joint-Account-Events]].
- [[Account-Holder-Events]] has an older draft that gives the money back at all three banks as a local choice. For BE and FR number 167 in [[Owner-Choices]] asks the owner for the result. The answer replaces the decision in this rule.
