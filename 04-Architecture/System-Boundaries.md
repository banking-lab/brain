# System boundaries

See [[Decision-Log]] for the shared product and deployment decisions.

| Boundary | Proposed responsibility |
|---|---|
| Product | Build the CLI, SDK, UI and backend once. Supply branding and authentication through deployment settings and adapters. |
| Each bank | Operate its own services, identity system, sessions and ledger. Access only its own database. |
| Simulated network | Exchange messages between bank endpoints. Record delivery attempts and simulate delays. Define settlement separately. |
| Judge | Use separate read-only observations to reconstruct what happened. Keep its expectations outside the builder’s workspace. |

A deployment test should run both banks from the same version, switch banks in the client and verify that identities and cached data stay separate. No technology stack or repository split beyond this vault has been selected.
