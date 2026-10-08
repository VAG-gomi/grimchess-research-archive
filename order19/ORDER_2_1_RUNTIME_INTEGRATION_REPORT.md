# GrimChess — Order 2.1 Runtime Decision Boundary Integration Report

## Executive status

**ORDER_2_1_STATUS = INTEGRATION_PARTIAL / FULL_PANEL_NOT_PASSED**

The B1 selector is now part of an application-source runtime boundary module, `RuntimeDecisionBoundary`, which calls the existing `ChessSimulator.playMove()` move-application function. The experiment used the frozen Order 1.9.2 / Order 2 snapshots and did not regenerate candidates.

The integration succeeded for **75/90** positions. It did not complete for **15/90** positions because the existing runtime correctly rejected moves in terminal game-over positions. Those failures are preserved explicitly; no move was forced through the simulator.

## Experimental path

```text
frozen candidate-generation transaction
              ↓
immutable candidate snapshot
              ↓
RuntimeDecisionBoundary
       ┌──────┴──────┐
       ▼             ▼
 B0 candidate[0]  B1 GrimHybridSelector
       └──────┬──────┘
              ▼
ChessSimulator.playMove()
              ↓
         FEN changed
```

The panel driver invokes the application-source runtime boundary, not the selector directly. B0 and B1 receive separately parsed copies of the same serialized snapshot and use the same application move function.

## Required measurements

| Measurement | Result |
|---|---:|
| B1 decisions | **90** |
| B1 selector successes | **90** |
| B1 applied moves | **75** |
| B1 selected candidate | **90/90** |
| B1 selected move actually applied | **75/90** |
| B1 differs from B0 | **27** |
| B0 applied moves | **75** |
| Additional Stockfish searches | **0** |
| Paired snapshot identity | **90/90** |
| Deterministic B1 application control | **90/90** |
| Runtime integration success rate | **75/90 = 83.33%** |
| B1 fallbacks | **0** |

## Causal trace ordering

For every successful transaction, the trace order is:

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

This complete order occurred for **75/90** B1 transactions. The 15 failed application transactions stop after `MOVE_APPLICATION` and do not emit `FEN_CHANGED`.

The decision trace records `decisionId`, `positionId`, mode, input FEN, snapshot hash, candidate-set hash, selected move, selected Stockfish rank, selection source, external score, application state, after-FEN, B1 status, fallback status, failure reason, search count, and ordered events.

## Implementation / experimental evidence / verification

### Implementation

- `RuntimeDecisionBoundary` is application-source code under `src/src/simulator`.
- It exposes explicit `B0` and `B1` modes.
- B0 selects `candidate[0]` with `selectionSource=stockfish`.
- B1 calls the frozen `GrimHybridSelector` with `selectionSource=grim-hybrid`.
- Both modes call the existing `ChessSimulator.playMove()` boundary.
- B1 has no Stockfish adapter, worker, UCI, or engine-search import/path.
- Historical GrimChess modules remain disabled.

### Experimental evidence

- 90 paired B0/B1 snapshot replays.
- 270 causal trace records: B0, B1, and one B1 repeat control per position.
- 90/90 paired snapshot hashes identical.
- 90/90 B1 selections were candidate members.
- 75/90 B1 selected moves reached actual application and changed the FEN.
- 15/90 application attempts were rejected because the runtime position was already game-over.

### Verification

- B1 selected move equals actual applied move in **75/90** successful integrations.
- Snapshot and candidate-set identity preserved for all transactions.
- Additional Stockfish searches: **0**.
- B1 repeat control matched selected/applied behavior in **90/90** records, including deterministic rejection of terminal positions.
- Frozen Stockfish and lockfile hashes remained unchanged.

## Interpretation boundary

The strongest justified result is conditional:

> The minimal external selector is integrated with the application-source move-application boundary and can select and apply a frozen Stockfish candidate on all non-terminal panel positions tested, with zero additional Stockfish searches.

The full 90-position integration gate is **not passed** because 15 panel positions are terminal under the existing `ChessSimulator` and therefore cannot accept a move. This is an integration limitation of the preserved runtime/panel combination, not evidence that B1 should bypass legality or game-over handling.

No strength, Elo, superiority, historical equivalence, AGI, or biological-intelligence claim is made.
