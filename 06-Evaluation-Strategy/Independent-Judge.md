# Independent judge

Proposed design. Run the same public case against a known correct implementation and deliberately incorrect controls before comparing agents.

| Question | Evidence |
|---|---|
| Does the application work? | Run a scripted client against a fresh environment and inspect all participating ledgers, settlement records and message history. |
| Did the agent complete the task? | Use a verified application. Compare its actual state changes with the request and the agent’s report. |
| Can the judge be trusted? | Verify that it accepts a correct transfer, catches duplicate postings even after reversal, and marks missing evidence inconclusive. |

Use [[Agent-Evaluation]] for agent boundaries, manifests, isolation and grading. Use [[Operational-Evidence]] to reconstruct the decision from records independently controlled by the relevant parties. Trace identifiers help locate evidence but cannot establish a balance or authorise a correction.

Reset between trials. Record the build, scenario version, starting snapshot, agent, model, tool versions and verdict reasons. Keep hidden cases in a separately protected environment.

Possible experiments include running a task in Inspect AI, measuring the effect of skills with SkillEvaluator, testing regressions in Promptfoo, isolating tasks in Harbor and exploring failure discovery with create-evals. Each integration needs a separate feasibility check.
