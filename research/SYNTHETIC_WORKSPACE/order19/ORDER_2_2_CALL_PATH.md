# GrimChess — Order 2.2 Application Call-Path Verification

## Classification

**APPLICATION_SOURCE_BOUNDARY_ONLY**

B1 reaches the application-source `RuntimeDecisionBoundary` module and that module calls `ChessSimulator.playMove()`. However, the real App bot-turn path still bypasses both `RuntimeDecisionBoundary` and `GrimHybridSelector`.

This is **not** `LIVE_RUNTIME_PATH_CONFIRMED` and is **not** `NOT_INTEGRATED`, because the B1 boundary exists in application source and was executed through `RuntimeDecisionBoundary.run()` against the actual `ChessSimulator.playMove()` boundary.

## Direct source evidence

### Real user-to-bot path

```text
Chessboard.onPieceDrop / onSquareClick
  → App.onDrop()                         App.tsx:469–471
  → App.commitPlayerMove()               App.tsx:450–467
  → simulator.playMove()                 App.tsx:458
  → App.handleTurnAsync()                App.tsx:465
  → ensureEngine().getBestMove()         App.tsx:293–296
  → playUciMove(simulator, immediate.move) App.tsx:302
  → simulator.playMove()                 App.tsx:27–32
  → setPosition(fenAfterBot)              App.tsx:315–325
```

The actual bot-turn selector is therefore `StockfishAdapter.getBestMove()` followed by `playUciMove()`. It is not B1.

### Existing App engine settings at this boundary

- `handleTurnAsync()` requests `getBestMove(fenAfterPlayer, requestedDepth)` at `App.tsx:293–296`.
- `requestedDepth` is capped at 8 at `App.tsx:271`.
- The immediate bot decision is a single best move, not the frozen MultiPV 3 snapshot path.
- The later `analyze(fenBefore, 8, 3)` call at `App.tsx:346` occurs after the bot move and is analysis, not the selector that controls the move.
- The later `getTopMoves()` calls at `App.tsx:390–400` update prediction state after application; they do not select the already-applied bot move.

### B1 source boundary path used in Order 2.2

```text
Order 2.2 eligible-panel driver
  → RuntimeDecisionBoundary.run(snapshot, 'B1', decisionId)
  → GrimHybridSelector.select(snapshot)
  → RuntimeDecisionBoundary selectedMove
  → ChessSimulator.playMove()
  → FEN transition
```

`RuntimeDecisionBoundary` is exported through `src/src/simulator/index.ts`, but `App.tsx:5–10` does not import `RuntimeDecisionBoundary` or `GrimHybridSelector`. An export/import surface is not evidence of reachability; the direct call graph above is the controlling evidence.

## Consequence

The current result is **APPLICATION_SOURCE_BOUNDARY_ONLY**:

> The external selector has crossed the application-source move-application boundary, but has not replaced the real App bot-turn decision path.

The next integration step, if authorized, would be real-path wiring—not richer architecture or historical module activation.
