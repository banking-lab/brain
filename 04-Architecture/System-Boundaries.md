# System boundaries

The vendor decision in [[Decision-Log]] governs deployment. Use [[Product-Coverage]] to test a new installation and a change at one bank.

| Boundary | Proposed responsibility |
|---|---|
| Product | Distribute the same CLI, SDK, UI and backend artifacts to every bank on a given release. Supply branding and authentication through deployment settings and adapters. |
| Each bank | Operate its own services, identity system, sessions and ledger. Access only its own database. |
| Simulated network | Exchange messages between bank endpoints. Record delivery attempts and simulate delays. Define settlement separately. |
| Judge | Use separate read-only observations to reconstruct what happened. Keep its expectations outside the builder’s workspace. |

See [[Payment-Mesh]] for the proposed division between clearing, settlement and message delivery. Under the approved topology in [[Decision-Log]], FR operates its retail and correspondent accounts inside the same French bank boundary. BE and MA receive statements for their respective accounts only.

## Proposed checks for the approved core boundary

- Start all three banks with blockchain components absent and no blockchain configuration. Exercise sign-in, account lookup, local transfers, SEPA transfers and both directions through FR as each service becomes available. Verify balances, statements, inquiries and recovery without calls to blockchain services.
- Repeat conventional orders with an optional adapter installed but unavailable. Compare outcomes with the first run. No conventional order may wait for blockchain readiness or incur an extra posting.
- Keep an explicitly coordinated order tied to its original identity during an outage. Optional integration does not authorize silent rerouting or a second dispatch. See [[Ledger-Coordination]].
- Compare startup, dependency calls, dispatch history and bank journals. Missing evidence makes the affected check inconclusive. A demonstrated unwanted dependency or duplicate movement fails.

See [[Decision-Log]] for the decision and [[Ledger-Integration]] for one proposed adapter design.

See [[Bank-Installation]] for the proposed life of one installation. A deployment test should run all three banks from the same version, switch banks in the client and verify that identities and cached data stay separate. It does not replace the test of an upgrade at one bank. No technology stack or repository split beyond this vault has been selected.
