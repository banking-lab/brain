# Roadmap

Proposed sequence

1. Check candidate ledger capabilities against [[Bank-Adapter-Contract]] and [[Ledger-Trials]] before finalizing backend boundaries. Review [[Business-Specifications]] against [[Payment-Mesh]] and agree on the ordinary transfer rules, funding limits and evidence before builder access. Complete the banking simulator comparison in [[Research-Plan]]. Decide which components to reuse.
2. Resolve the open questions in [[Delayed-Confirmation]]. Agree on transaction history and settlement evidence before building.
3. Specify a correct execution and two faulty controls. Verify the judge can tell them apart.
4. Build one transfer between BE and FR, then add MA and exercise both directions through FR as approved in [[Decision-Log]]. Repeat it from a clean state.
5. Run one operator task with a real agent. Preserve the evidence needed to reproduce the verdict.
6. Add further interfaces, payment flows and evaluation frameworks as experiments justify them.
