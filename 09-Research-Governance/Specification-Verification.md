# Specification verification

Use [[Message-Audit]] for evidence scope, issuer authority, release transitions and the updated verification record.

Local research method and public regression record, 29 December 2026. The review unit is a named business outcome. Tags identify topics. They cannot show whether an exact-balance replay, a lost advice or a retry after compensation still has an example.

The sample below records the original review. See [[History-Review]] for the extended model, interaction leads, current counts and limitations.

## Before drafting

Give an independent reader the primary material and scope without the proposed rules, draft examples or code. Record the actor, duty, trigger, exceptions, contrary example and limits before comparison. If unavailable mark the comparison pending. Repeat on material changes and obtain separate full-diff review at the final commit. Neither step grants qualified legal advice.

An independent agent read primary evidence first on 29 December. Compared with [[Verification-Model]] and [[Public-Traces]], the findings give these checks and exclusions. IDs refer to [[Source-Registry]].

- S051, Regulation 2024/886 inserting Article 5a(3)–(5). A credit at second eight and confirmation at second eleven can coexist with required restoration. Test both clocks from applicable statutory receipt, retain exposure and forbid automatic re-debit. Missing logs cannot prove silence. Check special receipt rules, free immediate notices and applicable initiator separately. Daily use remains open.
- S160, EPC125-05 2025 v1.2 §§4.2–4.3. A Reject before settlement and Return after settlement have distinct clocks. Check original funds with the Return and a new instruction for voluntary repayment. Review original references, reason codes, same-day recommendation and contract terms separately. S077 Articles 83 and 87 distinguish bank credit and availability. The supplied early remedy exercises accounting only.
- S066, IGOC 2026 Articles 22 and 95–98. Full repatriation runs from performance. Receipt starts a separate sale clock. A timely partial collection or invoice alone cannot prove timely full performance of the obligation. Check immediate availability, retention, factoring, disputes, insolvency and staged performance separately.
- S066 Articles 13–14. Contrast outbound partial cancellation with unused incoming funds. The latter test measures from original receipt, never the request. Confirm notices, original amount, account, non-use and distinct statutory grounds manually. S270 intermediary checks reuse [[Moroccan-Vigilance]] and still need scope review. See [[Corridor-Audit]] for remaining dependencies.

## Repeat the review

Run from the root with Python 3.10 or newer. Omit the rule on the first two commands to test all modeled sets.

```sh
python3 -B scripts/research.py --invariants MAD-10
python3 -B scripts/research.py --mutations MAD-10
python3 -B scripts/research.py --impact S066
python3 -B scripts/research.py --controls MAD-10
python3 -B scripts/research.py --status MAD-10
python3 -B scripts/research.py --ready MAD-10
```

Read the counts alongside [[Definition-Of-Ready]]. An explicit unmodeled invariant request, dirty baseline, survivor or incomplete result cannot pass. Structural errors stop inspection. With no Python do the following by hand, record omissions and leave automated results unverified.

1. Match each Path against a unique rule and trigger. Check expected, forbidden and inconclusive fields together at each Fault boundary. Legacy walkthroughs have only outcomes. Use the additional structured cases for independent proof. Suppress telemetry or agent access and check retained decisions, privacy, recovery and missing evidence against [[Observability-Research]].
2. Walk each Sequence against the supplied Trace in order. Compare every payer snapshot and reservation, including unrelated holds. Reconcile exact role counts and journal direction by event, bank and currency. Pair both FX legs at the supplied quote. Reject balanced duplicates and missing legs. These are ordered witnesses, with no claim of exhaustive interleavings, solvency or distributed atomicity.
3. Expand each Gate over its declared axes, last axis fastest. Require one matching Branch and compare with the independently stated Oracle vector. Exhaustiveness stops at the declared values. Probe both sides, equality and uncertain bounds of each Clock. Supply calendar and legal trigger independently.
4. Check each Link against both rule owners and each Claim against indexed evidence, exact case locator, wording and registry state. Re-read the actual edition. Text matching and fingerprints can flag drift but cannot discover an external amendment, prove entailment or find every contradiction. Check effective dates, historical transactions, local scope and conflicting authority before changing any decision.
5. Delete each selected example, remove each signal, replace locators and linked phrases, reset origins, suppress uncertainty, reorder events, change snapshots, remove or replay journal pairs and introduce holes, overlaps or wrong outcomes. Each independent copy must fail at the expected target for the intended reason. A fingerprint warning alone earns no credit. Preserve survivors as counterexamples and fix the reusable check before the draft.

Technical basis checked 29 December 2026 in S300–S302. SCXML supplies event and transition concepts. Hypothesis illustrates preconditions and invariants after steps. PIT distinguishes detection and survival. We use finite Markdown data and deterministic local copies. No library dependency, generated production traffic, bytecode mutation or claim of standards conformance.

## Updating review inputs

Keep expectations and observations separate. Use unique keys within each table and the existing column order. Reconcile any new axis with the full vector. Extend the scope mapping and regression tests for a new root. Run impact before an edition update and again after it. Check claims, linked examples, dependencies, gaps, clocks and attestations. A superseded, due or changed source requires renewed review. Age reminders alone do not break the offline unit suite.

[Reviewed scope](Reviewed-Scope.json) lists required keys by set. Compare actual changes with the independent reading before editing this inventory. The invariant report shows candidate model and binding fingerprints on drift. Impact shows the current source fingerprint. Copy only reviewed values, document the evidence and repeat independent review. The model covers the full expectation file. Each binding covers selected owner rows, matched observations and opening fixtures. The source digest covers the full local registry row. Changing both sides can defeat these checks. Reviewers must inspect the diff. The release digest additionally includes all shared fixtures, so a change can invalidate several release reviews.

## Observed baseline

On the merged #7 inputs at `6de23cd` with these checks, all selected examples passed. Counts are finite public observations. MAD-10 combines C and X. Counts below separate them to avoid double counting.

| Set and root | Paths | Histories | Decisions | Clocks | Claims | Links | Faults | Mutations detected |
|---|---|---|---|---|---|---|---|---|
| I REC-02 | 9 | 3 | 8 | 2 | 2 | 2 | 3 | 58/58 |
| O SCT-20 | 10 | 3 | 6 | 3 | 4 | 3 | 4 | 66/66 |
| C COR-06 | 7 | 4 | 12 | 1 | unmodeled | 2 | 3 | 59/59 |
| X MAD-10 additional | 11 | 1 | 8 | 3 | 3 | 2 | 4 | 48/48 |

Removing either exact balance or the credited replay independently left 61/61 rules covered. Removing the lost-span case still left all aggregate controls covered. All three deletions failed the new named checks. Stop extending the sample until a changed source, new boundary, surviving mutation or counterexample provides a reason. Prioritize dispatch versus cancellation in the next boundary audit.

All four assessment records remain conditional for specification, design only for simulation and legally open in their respective scopes. Release remains blocked. Prior challenge warnings for G002 and G014 remain. No profile chosen, execution observed, owner decision inferred or private evaluation accessed.
