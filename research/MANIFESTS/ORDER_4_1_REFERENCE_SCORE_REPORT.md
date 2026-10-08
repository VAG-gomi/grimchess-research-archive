# GRIMCHESS — ORDER 4.1: Frozen B0/B1 Reference Score Delta

## Objective and frozen intervention

This continuation measures the depth-16 reference evaluation of the actual B0 and B1 selected moves on the same frozen 75-position population. B1 remains **B1-FROZEN-001** (`af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0`). No selector weights, parser, snapshots, Stockfish assets, decision parameters, App wiring, dependencies, or lockfiles were modified.

## Reference procedure

For each selected move, an isolated fresh Stockfish 16 browser worker ran `position fen <FEN>` followed by `go depth 16 searchmoves <MOVE>`. Configuration: classical evaluation, Threads=1, MultiPV=1, depth=16. Each B0 and B1 selected-move evaluation was run twice with fresh workers: 300 raw records total. `searchmoves` was supported by all 300 records. The reference worker was evaluation-only and outside the B1 selection path.

Stockfish UCI scores are recorded from the **side-to-move perspective**. Since B0 and B1 use the same FEN, the same perspective applies. CP/CP pairs use `referenceDelta = score(B1) - score(B0)`. Mate scores are never converted to CP; mate comparisons use the explicit ordering recorded in the summary JSON.

## Stability

- Raw records: **300/300**
- B0 score stable: **75/75**
- B1 score stable: **75/75**
- B0 bestmove/search result stable: **75/75**
- B1 bestmove/search result stable: **75/75**
- All searches reached observed depth 16 and returned the requested move as bestmove.

## Primary CP metrics

Mate-involving positions are excluded from numerical CP aggregates rather than assigned an invented conversion. The denominator below is therefore the number of CP/CP pairs, while the full 75-position population remains present in the JSONL and categorical counts.

| Population | Positions | CP/CP pairs | Mean Δ cp | Median Δ cp | Min Δ cp | Max Δ cp |
|---|---:|---:|---:|---:|---:|---:|
| All | 75 | 69 | -14.53623188405797 | 0 | -304 | 107 |
| B1 changed | 24 | 21 | -47.76190476190476 | -27 | -304 | 107 |
| B1 unchanged control | 51 | 48 | 0.0 | 0.0 | 0 | 0 |

For the 24 changed positions, CP/CP delta counts are positive=4, zero=2, negative=15. Mate-order counts are gain=4, loss=18, neutral=2.

## Changed-position classifications

| Classification | Count |
|---|---:|
| B1_REFERENCE_SCORE_GAIN | 4 |
| B1_REFERENCE_SCORE_LOSS | 18 |
| B1_REFERENCE_SCORE_NEUTRAL | 2 |

The prior Order 4 top-move-alignment classification is preserved separately in each result record; it is not assumed to equal the score classification.

## Relationship to Order 4

Order 4 remains unchanged: B0 top-move agreement was **60/75 (80.0%)** and B1 top-move agreement was **49/75 (65.3%)**. Order 4 measures bestmove identity; Order 4.1 measures evaluation of the two actual selected moves under `searchmoves`. These are distinct observations.

## Interpretation boundary

A negative delta means: **under the selected depth-16 Stockfish reference procedure, the B1-selected move received a lower reference evaluation than the B0-selected move**. A positive delta means the corresponding higher-evaluation observation. Neither statement is an unqualified claim that B1 is objectively worse or better.

## Final classification

**B1_REFERENCE_SCORE_MIXED** — classification limited to this frozen 75-position panel and defined reference procedure.
