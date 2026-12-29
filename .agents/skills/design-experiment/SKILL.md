---
name: design-experiment
description: Design a reproducible Banking Lab comparison or assess whether an observation is conclusive.
---

# Design experiment

Read [shared instructions](../../../AGENTS.md) and [blocker resolution](../../../09-Research-Governance/Blocker-Resolution.md). Work only on the requested scope.

Create an Experiment-Plans entry linked to a study and hypotheses. Hold initial conditions fixed, isolate one fault and include a control, equality, replay, failure and unavailable evidence. Describe observables, forbidden effects and stopping criteria. Do not infer authority to execute. An unavailable injection or hidden result is inconclusive. Record actual runs separately from plans.

Run `python3 -B scripts/research.py --experiments GAP` with the real gap ID or follow the manual checks in the workflow. Report evidence, limits and the next warranted step. For edits update the handoff and run the vault checks.
