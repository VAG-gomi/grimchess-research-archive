# GrimChess — Order 2.3 Failure Report

## Live smoke

The direct browser `HYBRID_B1` smoke transaction completed successfully:

- `b1Status=SELECTED`
- `b1FallbackUsed=false`
- `selectionSource=grim-hybrid`
- `searchCount=1`
- `applicationStatus=APPLIED`
- `selectedMove == appliedMove`
- `FEN_CHANGED` recorded

No live smoke failure occurred.

## Full eligible-panel replay

- HYBRID_B1 selector failures: **0/75**.
- B1 fallbacks: **0/75**.
- B1 application rejections: **0/75**.
- Additional selector searches: **0**.

## Terminal positions

The 15 `TERMINAL_GAME_OVER` positions from Order 2.2 remain excluded from the runtime-eligible panel. They were not forced through application and are not counted as B1 selector failures or successes. Their detailed accounting remains in `ORDER_2_2_FAILURE_REPORT.md`.

## Known evidence limitation

The full 75-position output is explicitly labelled as frozen-snapshot replay. It demonstrates the live selector/application logic and paired-mode invariants without regenerating Stockfish candidates, but it is not a claim that all 75 positions were separately driven through the browser UI.

## Historical modules

PredictionMap, ParadoxEngine, ForceModel, MoveClassifier, ContradictionDetector, MapRevisionEngine, and Oracle remain outside the live causal decision path. Existing post-move analysis remains analysis-only.
