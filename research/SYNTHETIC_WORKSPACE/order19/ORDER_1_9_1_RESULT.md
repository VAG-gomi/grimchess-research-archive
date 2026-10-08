# GrimChess — Order 1.9.1 Result

## Gate status

- **EVALUATION_MODE_LOCKED**: observed B0 uses classical evaluation.
- **E1 result**: explicit NNUE activation failed to load the named external eval file; no NNUE move baseline was produced.
- **NETWORK_IDENTITY = UNRESOLVED**.
- **STABILITY_METRICS_RECONCILED**: prior candidate-order 90/90 value was a reporting calculation defect.
- **B0-F1 preserved**: 270 decisions, 270 legal/applied, 70/90 move stability.
- **B0-EXP preserved**: 270 decisions, 270 legal/applied, 67/90 move stability, 270/270 candidate[0] invariant.
- **Corrected B0-EXP full candidate-sequence stability**: 37/90.
- **Corrected B0-EXP full score stability**: 21/90.
- **No external architecture influenced selection.**
- **No Proto-Hybrid implementation started.**

## Acceptance criteria

| Criterion | Result |
|---|---|
| Active B0 evaluation mode explicitly identified | PASS: CLASSICAL |
| Explicit NNUE experiment performed | PASS: 12-position disposable E1 |
| E1 load status recorded | PASS: NNUE FAILED TO LOAD |
| EvalFile/network identity status recorded | PASS: NETWORK_IDENTITY = UNRESOLVED |
| Candidate-order metric mathematically reconciled | PASS |
| Original B0 numbers preserved | PASS |
| Raw measurements unchanged | PASS |
| External architecture affects selection | NO |

## Cause boundary

The 1.9.1 work establishes the **cause of the reporting discrepancy**: a defective comparison expression. It does not establish the cause of the underlying observed move variation. That cause remains **UNKNOWN** and must not be described as engine randomness without a separate experiment.

## Gate

**B0 LOCK MAY PROCEED for the observed classical B0 path**, with the corrected stability definitions and unresolved network identity explicitly recorded. Order 2 remains outside this order and has not been started.
