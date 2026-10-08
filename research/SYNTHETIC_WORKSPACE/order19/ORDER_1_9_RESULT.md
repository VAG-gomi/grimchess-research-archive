# GrimChess — Order 1.9 Result

## Final state

- **B0-F1 LOCKED**: measured existing MultiPV 1 / depth 8 path
- **B0-EXP LOCKED**: measured frozen MultiPV 3 / depth 8 candidate path
- **CANDIDATE CONTRACT LOCKED**: rank, UCI, legality, score, score type, and PV fields defined
- **RESOURCE BUDGET LOCKED**: B0-EXP uses 270 engine invocations across 90 positions × 3 runs
- **DETERMINISM STATUS**: see the exact per-dimension counts below; the engine is not described as deterministic unless the relevant dimension is stable across all 90 positions

## Acceptance criteria

| Criterion | Result |
|---|---|
| B0-F1 reproducibly measured | PASS; 270 records |
| B0-EXP reproducibly measured | PASS; 270 records |
| Candidate-generation contract explicit | PASS |
| Mate/bestmove-only/empty behavior explicit | PASS; deterministic policies documented |
| 90-position panel frozen | PASS; positions hash `2b125fae5674146f2ae3d8b0ff7dd3d43932c9525c2b5f5693f77a69ba65bac3` |
| Repeated-run behavior measured | PASS; three runs per mode |
| Stockfish resource budget documented | PASS |
| Stockfish JS/WASM byte-identical | PASS; hashes recorded |
| External architecture affects move selection | NO; selectionSource is Stockfish |
| Elo/strength claim made | NO |

## Determinism summary

| Mode | Move identity | Candidate ordering | Score | Parser |
|---|---:|---:|---:|---:|
| B0-F1 | 70/90 | 90/90 | 29/90 | 90/90 |
| B0-EXP | 67/90 | 90/90 | 21/90 | 90/90 |

## Unresolved cases

The source parser used by the application only exposes cp-scored top moves in its legacy `topMoves` type. The disposable B0-EXP parser preserves mate scores explicitly and records bestmove-only and empty-candidate states rather than silently dropping or manufacturing values. Any divergence between the legacy application parser and this measurement contract must be resolved before B1.

No external architecture was used. No Stockfish or NNUE parameter was changed. No Proto-Hybrid code was implemented.

## Gate to Order 2

Order 2 remains **HOLD** until this report, the per-position JSONL, and the determinism report are reviewed. The later B1 experiment must reuse the exact B0-EXP candidate-generation call, retain a B0 bypass mode, and allow external architecture to alter only ranking/selection of the already-generated legal candidates.
