# Experiment plans

| Experiment | Gap | Hypotheses | Study | Setup | Steps | Observe | Forbidden | Inconclusive if | State | Run date | Evidence note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| X001 | G002 | H001 H002 H003 H004 | I003 | Reset the fictional snapshot below per branch. Use the independent cash and limit controls in [[Sepa-Instant-Country-Review]] for attribution | Delay the original outcome and probe each time boundary below | Capture separate balance, consumed usage, exposure, admission reason and journals | No duplicate, new debit on late success, implicit authorization or contact with live banks | Cannot reproduce timeout, isolate the reason or inspect every relevant history | planned | - | - |

## Shared protocol for X001

The comparison design is recorded in [[Decision-Log]]. Execution still requires an authorized isolated simulator. Run each profile in [[Bank-Configuration]] from a clean snapshot and repeat after swapping only the pending variant. No software capability is assumed. Record the build, policy, account zone, clock resolution and starting snapshot. Use [[Delayed-Confirmation]] and a €1,000 user limit with €950 consumed, €200 booked and a fresh €50 order. Disable unrelated limits and fees. First run a timely success and a definitive rejection as controls.

1. Withhold the interbank result while the payer client remains connected. Verify the bank lacks confirmation, the original hold is released at 10,000 ms and the unknown notice is sent. A client-only delay does not exercise the target condition.
2. From identical clean snapshots request another €50 with a new identity through a different channel immediately after restoration and at 59,999, 60,000 and 60,001 ms after restoration. Repeat after restart and across local midnight. Record the pre-consent decision as well as any execution. A displayed counter alone cannot establish admission.
3. In separate branches deliver late success, definitive failure or continued silence. Exercise a same-time result before the timer. Replay the result. Reconcile original-day usage, exposure, new-day usage, messages and each journal leg. Record a confirmed forbidden effect as a failure of that candidate.
4. Compare all four predictions in [[Competing-Hypotheses]] analytically. Only H001 and H002 are selectable in the fictional profiles. An authorized external sandbox must have its own study and run record. Establish equivalent product, clock, ability to withhold the **bank** result, visibility of admission reasons and permission for synthetic orders before running. If it only simulates a UI delay or cannot reproduce the target condition, record an inconclusive result. No real funds or production accounts.
