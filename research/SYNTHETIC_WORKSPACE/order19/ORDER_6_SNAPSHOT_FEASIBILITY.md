# ORDER 6 — Snapshot-Only Feasibility Assessment

## Fixed snapshot definition

The relevant fixed boundary is the existing Stockfish candidate snapshot: FEN, candidate UCI moves, Stockfish evaluations/ranks, and immutable candidate metadata. No new Stockfish search, candidate regeneration, or historical-state fabrication is permitted in this order.

## Results

| Module | Snapshot input sufficient? | Missing or post-decision dependency | Snapshot-only result |
|---|---|---|---|
| PredictionMap | FEN and candidate list are present; features can be derived; pattern priors are not guaranteed | Historical priors/map version; undocumented probability calibration | **PARTIALLY_FEASIBLE** |
| ParadoxEngine | Only `beginPosition()` subset can consume FEN/features/candidates | Observed move, before/after evals, contradiction history, validation metrics, sequential map state | **PARTIALLY_FEASIBLE** for prediction only |
| ForceModel | No candidate-level input contract | Post-move MoveClassifier output and sequential force history | **NOT_FEASIBLE** |
| MoveClassifier | Candidate moves alone are insufficient | Actual move, after-state eval, best-move context | **NOT_FEASIBLE** |
| ContradictionDetector | Candidate predictions alone are insufficient | Observed move and after-state evaluation | **NOT_FEASIBLE** |
| MapRevisionEngine | Candidate snapshot has no contradiction or validation outcome | ContradictionEvent, prior history, trigger/related/retention/distractor metrics | **NOT_FEASIBLE** |
| Oracle | FEN alone is insufficient for its narrative contract | Move history, classification, forces, stage, body type, external API | **NOT_FEASIBLE** |

## PredictionMap-specific feasibility

A defensible future experiment could provide `PredictionMap.predict()` with:

1. the frozen FEN;
2. the frozen candidate set and its already recorded `evalCp` values;
3. features deterministically derived from that FEN using the preserved `featuresFromFen()` contract; and
4. an explicitly declared empty or separately hashed pattern-record state.

That would preserve the source input contract. It would **not** establish historical probability semantics, because the source only defines a numeric blend of engine-derived exponential weights and optional priors. It would also require a new adapter that consumes the returned probabilities to rank candidates. That adapter is not present in the historical source and must not be silently treated as historical behavior.

## Missing-input labels

- **MISSING_INPUT:** historical PatternRecord priors and complete map state for the benchmark are not established as preserved inputs.
- **MISSING_INPUT:** MapRevisionEngine validation metrics are not in the immutable snapshot.
- **MISSING_INPUT:** contradiction detector's observed move and after-evaluation are unavailable before a decision.
- **UNRESOLVED_SEMANTICS:** `probability` is a source-level numeric field; no calibration or probabilistic interpretation is documented.
- **UNRESOLVED_SEMANTICS:** no historical rule says how to resolve equal probabilities or whether probabilities should replace Stockfish ordering.

## Boundary conclusion

The only candidate with a plausible snapshot-only route is PredictionMap, and even that route is partial. A genuine experiment would need to declare the missing priors/state policy and a new candidate-ranking adapter before execution. This order does not implement either.
