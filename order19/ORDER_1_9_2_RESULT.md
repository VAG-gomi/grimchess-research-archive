# GrimChess — Order 1.9.2 Result

## Gate status

- **CANDIDATE_SNAPSHOT_LOCKED**: one stored B0-EXP search transaction per position was serialized and hashed.
- **B0_COMPARATOR_VALID = YES**: baseline selector and null selector consumed identical serialized snapshots and returned the same candidate[0] for 90/90 positions.
- **MULTIPV_RELATIONSHIP = MULTIPV_EQUIVALENT 79/90; MULTIPV_BASELINE_SHIFT 11/90**.
- **SEARCH_STATE_EFFECT = OBSERVED; CAUSE = UNRESOLVED**: tested cross-condition output differences are recorded; causal explanation remains unresolved.
- **Clear Hash supported**: yes; H0/H1 observations recorded without changing B0.
- B0 evaluation remains **CLASSICAL**; NNUE remains **NOT ACTIVE**; network identity remains **UNRESOLVED**.
- Historical F1 remains **NOT PROVEN**.
- No Stockfish parameter, evaluator setting, asset, adapter, candidate-ranking logic, or external architecture was changed.
- No Proto-Hybrid logic was implemented.

## Acceptance conditions

| Condition | Result |
|---|---|
| Immutable candidate snapshot captured | PASS; 90/90 |
| B0 and null selector consume identical snapshot | PASS; 90/90 |
| Null selector reproduces B0 exactly | PASS; 90/90 |
| MultiPV 1 vs MultiPV 3 measured | PASS; 79 equivalent, 11 baseline shifts |
| Search-state diagnostics measured | PASS; 720 searches |
| Clear Hash support checked | PASS; supported and tested diagnostically |
| Engine parameters/assets altered | NO |
| External architecture introduced | NO |

## Final control principle

The eventual Proto-Hybrid experiment must use:

```text
one Stockfish search → immutable candidate snapshot → B0 selector / B1 selector
```

Any additional Stockfish search must be separately recorded as an experimental variable. Order 2 may begin only after review of these controls.
