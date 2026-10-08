# GrimChess — Order 2 Result

## Final status

**B1_PROTO_HYBRID_SELECTOR = IMPLEMENTED_AND_MEASURED**

## Acceptance gate

| Requirement | Result |
|---|---|
| B1 consumes immutable candidate snapshot | PASS; 90/90 snapshot hashes preserved |
| B1 performs zero additional Stockfish searches | PASS; 0 |
| Successful B1 moves belong to frozen candidate set | PASS; 90/90 |
| Successful B1 moves are legal | PASS; 90/90 |
| B0 remains unchanged | PASS; B0 is candidate[0] from the same snapshot |
| Stockfish assets byte-identical | PASS |
| Candidate snapshots byte-identical | PASS |
| B1 scoring deterministic | PASS; 90/90 |
| B1 failures explicitly represented | PASS; 0 panel failures; negative controls exercised |
| Ranks 2/3 measurable | PASS; rank 2=13, rank 3=14 |
| Elo/strength claim made | NO |

## Primary measurements

- Selection changed: **27/90**
- Selection retained: **63/90**
- Rank 1 selections: **63**
- Rank 2 selections: **13**
- Rank 3 selections: **14**
- Failure rate: **0/90**
- External architecture selected from existing candidates only: **YES**

## Interpretation

This order establishes a narrow implementation result:

> An external deterministic selector can re-rank a fixed Stockfish candidate set while preserving candidate legality and without modifying Stockfish.

It does **not** establish stronger chess performance, Elo, historical F1 equivalence, or superiority over Stockfish. The experiment does not run games against opponents.

## Module boundary

The first intervention intentionally does not activate `PredictionMap`, `ParadoxEngine`, `ForceModel`, `MoveClassifier`, `ContradictionDetector`, `MapRevisionEngine`, or Oracle-like historical components. They remain outside the B1 causal path until their exact snapshot-only inputs and decision effects can be demonstrated separately.
