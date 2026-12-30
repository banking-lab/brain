# Vision

Can an agent distinguish a delayed payment from a failed one? Can we tell whether its fix worked even if its report sounds convincing?

Banking Lab gives those questions observable answers. Three fictional banks install and configure the same vendor software independently. See the vendor decision in [[Decision-Log]] and the proposed tests in [[Product-Coverage]]. Transfers cross a boundary that neither bank controls. The judge can inspect every participating bank and the simulated intermediaries.

Study three questions separately.

1. Did the builder implement the specification?
2. Can an operator complete the task using the available interfaces?
3. Does the evaluator detect a plausible but incorrect result?

See [[Independent-Judge]] for the proposed controls.
