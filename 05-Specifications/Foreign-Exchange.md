# Foreign exchange quotes and journals

Draft for owner review · 2026-12-28 · Apply the shared evidence and failure rules in [[Business-Specifications]].

Proposed fixed-rate simulation for R3 and R4 only. MA supplies a positive exact decimal rate in MAD per EUR. The customer specifies the EUR principal. Inbound conversion credits MAD and outbound conversion debits MAD. No spread, fees, live feed or treasury hedging. Preserve [[Operational-Evidence]] for quotes, failures, customer access, conversion and any subsequent recovery.

| Rule | Condition | Result |
|---|---|---|
| FX-01 | Positive EUR principal and rate available | Quote both amounts, currency direction, rate, quote ID, issue time and expiration. Missing or nonpositive rate blocks quotation. |
| FX-02 | Conversion required | Multiply EUR by the rate exactly and round once to the nearest MAD centime, ties upward. A zero result is invalid. No binary floating point. |
| FX-03 | Authorization within 60,000 ms of issue, including issue but excluding expiry | Bind quote to one order, parties, principal and direction. Preserve the agreed rate through delayed settlement. |
| FX-04 | Expired, already used by another order or terms changed | Require a new quote and consent. A retry of the original order reads its previous result. |
| FX-05 | FR booking confirmed, evidence matched and current authority permits application | Post both currency pairs atomically at MA. Substitute existing suspense or unresolved outflow under [[Moroccan-Exchange-Controls]]. A failure between the two entries commits neither. |

| Direction | EUR journal at MA | MAD journal at MA |
|---|---|---|
| Into MA | Debit FR nostro, credit EUR FX position | Debit MAD FX position, credit customer deposit |
| Out of MA | Debit EUR FX position, credit FR nostro | Debit customer deposit, credit MAD FX position |

For €100 at 10.80 the debit or credit is MAD 1,080. For €1 at 10.8049, 10.8050 and 10.8051 the results are MAD 10.80, 10.81 and 10.81. Authorization after 59,999 ms succeeds and at 60,000 ms requires requoting. Save unrounded value, rounded amount, rate and journal references. A post-settlement return involving FX opens a case. No rate for a reverse exchange is assumed.
