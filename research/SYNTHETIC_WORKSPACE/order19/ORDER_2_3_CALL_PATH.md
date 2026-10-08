# GrimChess — Order 2.3 Live App Call Path

## Classification

**LIVE_RUNTIME_PATH_CONFIRMED** for the browser smoke decision, based on direct source inspection plus exported runtime telemetry.

## Direct source chain

```text
Chessboard.onPieceDrop / onSquareClick
  → App.onDrop()                         App.tsx:469–471
  → App.commitPlayerMove()               App.tsx:450–467
  → App.handleTurnAsync()                App.tsx:309–484
  → decisionMode branch                  App.tsx:349–430
```

### LEGACY_B0

```text
handleTurnAsync()
  → StockfishAdapter.getBestMove(fen, requestedDepth)  App.tsx:366–369
  → legacy stockfish selection                         App.tsx:371–374
  → playUciMove(simulator, selectedMove)               App.tsx:402
  → ChessSimulator.playMove()                          App.tsx:27–32
  → setPosition(fenAfterBot)                           App.tsx:430
```

### HYBRID_B0

```text
handleTurnAsync()
  → StockfishAdapter.analyze(fen, 8, 3)                 App.tsx:377–378
  → snapshotFromAnalysis()                             App.tsx:385
  → immutable snapshot / SNAPSHOT_LOCKED              App.tsx:387–389
  → snapshot.candidates[0]                             App.tsx:399–402
  → playUciMove(simulator, selectedMove)               App.tsx:402
  → ChessSimulator.playMove()                          App.tsx:27–32
  → setPosition(fenAfterBot)                           App.tsx:430
```

### HYBRID_B1

```text
handleTurnAsync()
  → StockfishAdapter.analyze(fen, 8, 3)                 App.tsx:377–378
  → snapshotFromAnalysis()                             App.tsx:385
  → immutable snapshot / SNAPSHOT_LOCKED              App.tsx:387–389
  → GrimHybridSelector.select(snapshot)                App.tsx:394
  → selected candidate / fallback if selector fails    App.tsx:395–399
  → playUciMove(simulator, selectedMove)               App.tsx:402
  → ChessSimulator.playMove()                          App.tsx:27–32
  → setPosition(fenAfterBot)                           App.tsx:430
```

`GrimHybridSelector` receives the immutable snapshot only. It receives no adapter, worker, UCI sender, search function, or mutable engine state.

## Runtime evidence

The exported browser smoke trace records one actual App decision in `HYBRID_B1` with the exact event sequence:

```text
BOT_TURN_STARTED
ENGINE_SEARCH_STARTED
ENGINE_SEARCH_COMPLETED
SNAPSHOT_LOCKED
B1_SELECTION_STARTED
B1_SELECTION_COMPLETED
MOVE_APPLICATION_STARTED
MOVE_APPLIED
FEN_CHANGED
```

The smoke decision selected `e7e6` with `selectionSource=grim-hybrid`, `b1Status=SELECTED`, `b1FallbackUsed=false`, `searchCount=1`, `applicationStatus=APPLIED`, and `appliedMove=e7e6`.

## Scope boundary

The browser smoke is direct live-App evidence. The 75-position full-panel result file is a frozen-snapshot replay of the same source selector/application logic, used to avoid regenerating Stockfish candidates and to preserve the established panel lock. It is not relabeled as 75 independent browser sessions.
