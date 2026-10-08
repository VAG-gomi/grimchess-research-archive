# GrimChess — Order 2.2 Runtime Path Verification and Eligible-Panel Lock

## Final classification

# **APPLICATION_SOURCE_BOUNDARY_ONLY**

The B1 selector is present in application source and reaches the existing `ChessSimulator.playMove()` boundary through `RuntimeDecisionBoundary`. The real App bot-turn path still uses `StockfishAdapter.getBestMove()` and `playUciMove()` directly, so B1 is not live in the production App decision path.

## IMPLEMENTATION

- The original 90-position panel remains untouched.
- Eligibility is determined before any move is made using `new ChessSimulator(fen)` and its preserved `isGameOver`, `isCheckmate`, and `isDraw` rules.
- A derived 75-position `RUNTIME_ELIGIBLE_PANEL` was created without changing the original snapshots.
- B0 and B1 were run through `RuntimeDecisionBoundary` and the existing `ChessSimulator.playMove()` function.
- B1 scoring and tie-breaking were not changed.
- Historical modules remain disabled.
- No Stockfish search was introduced.

## EXPERIMENTAL EVIDENCE — full frozen panel

| Metric | Result |
|---|---:|
| Positions | 90 |
| Selector successes | 90 |
| Selector failures | 0 |
| Candidate membership | 90/90 |
| Legality under selector validation | 90/90 |
| Determinism | 90/90 |
| Snapshot unchanged | 90/90 |
| Candidate set unchanged | 90/90 |

These are full-panel selector metrics and retain the 90-position denominator.

## EXPERIMENTAL EVIDENCE — eligibility split

| Classification | Count |
|---|---:|
| `RUNTIME_ELIGIBLE` | **75** |
| `TERMINAL_GAME_OVER` | **15** |
| Total | **90** |

The expected **75/15** split was verified exactly. The 15 terminal positions are retained in the original evidence and separately listed in `ORDER_2_2_FAILURE_REPORT.md`.

## EXPERIMENTAL EVIDENCE — runtime-eligible panel

| Metric | Result |
|---|---:|
| Runtime-eligible positions | 75 |
| B0 applied | 75/75 |
| B1 selected | 75/75 |
| B1 applied | 75/75 |
| B1 selected == B0 | 51/75 |
| B1 selected != B0 | **24/75 = 32.00%** |
| B1 selected rank 1 | 51 |
| B1 selected rank 2 | 13 |
| B1 selected rank 3 | 11 |
| B1 selected == actually applied | 75/75 |
| FEN changed | 75/75 |
| Additional Stockfish searches | **0** |
| Snapshot hash pairs identical | 75/75 |
| Candidate-set hash pairs identical | 75/75 |
| Deterministic repeat | 75/75 |

The runtime-eligible move-change rate is **24/75 = 32.00%**. The full-panel 27/90 figure is not used as the runtime-eligible rate.

## VERIFICATION — causal trace

For every successful eligible B1 transaction, the trace ordering is:

```text
ENGINE_SEARCH_COMPLETED
        ↓
SNAPSHOT_LOCKED
        ↓
B0_OR_B1_SELECTION
        ↓
SELECTION_RETURNED
        ↓
MOVE_APPLICATION
        ↓
FEN_CHANGED
```

The eligible trace records include `decisionId`, `positionId`, mode, input FEN, snapshot hash, candidate-set hash, selected move, selected rank, selection source, application status, applied move, after-FEN, B1 status, fallback state, failure reason, search count, ordered events, entry point, and call path.

Verification results:

- B0 and B1 snapshot hashes identical: **75/75**.
- B0 and B1 candidate-set hashes identical: **75/75**.
- B1 selected candidates: **75/75**.
- B1 selected moves legally applied: **75/75**.
- B1 selected move equals actual applied move: **75/75**.
- FEN changed according to the applied move: **75/75**.
- Additional searches: **0**.
- Repeat control: **75/75**.

## INTERPRETATION

The eligible-panel runtime boundary gate passes. The production-path gate is classified as **APPLICATION_SOURCE_BOUNDARY_ONLY**, because direct source inspection proves that `App.handleTurnAsync()` still calls `StockfishAdapter.getBestMove()` and `playUciMove()` rather than B1.

The justified statement is:

> The minimal external selector is verified at the application-source move-application boundary for all 75 runtime-eligible positions, but it has not replaced the real App bot-turn decision path.

No strength, Elo, intelligence, historical-equivalence, AGI, or biological-intelligence claim is made.
