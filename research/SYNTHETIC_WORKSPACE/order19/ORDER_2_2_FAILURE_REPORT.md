# GrimChess — Order 2.2 Failure and Terminal-Position Accounting

## Terminal population

The preserved runtime classified **15/90** positions as `TERMINAL_GAME_OVER` before any move was made. All terminal reasons were `draw` under the preserved `ChessSimulator.isDraw` rule.

These positions remain in the full frozen panel. They are excluded only from the derived runtime-eligible application denominator.

| Position | Input FEN | Terminal reason | B0 selector result | B1 selector result | Application rejection |
|---|---|---|---|---|---|
| `defensive-01` | `4k3/8/8/8/8/8/4K3/8 b - - 0 1` | `draw` | `e8d7` | `e8d7` | `runtime-rejected-game-over-position` |
| `defensive-03` | `4k3/8/8/8/8/8/8/4K3 w - - 0 1` | `draw` | `e1d1` | `e1d1` | `runtime-rejected-game-over-position` |
| `defensive-04` | `4k3/8/8/8/8/8/4K3/8 b - - 0 1` | `draw` | `e8d7` | `e8d7` | `runtime-rejected-game-over-position` |
| `defensive-05` | `3k4/8/8/8/8/8/4K3/8 b - - 0 4` | `draw` | `d8c7` | `d8c7` | `runtime-rejected-game-over-position` |
| `defensive-06` | `4k3/8/8/8/8/8/8/4K3 w - - 0 1` | `draw` | `e1d1` | `e1d1` | `runtime-rejected-game-over-position` |
| `defensive-07` | `4k3/8/8/8/8/8/4K3/8 b - - 0 1` | `draw` | `e8d7` | `e8d7` | `runtime-rejected-game-over-position` |
| `defensive-09` | `4k3/8/8/8/8/8/8/4K3 w - - 0 1` | `draw` | `e1d1` | `e1d1` | `runtime-rejected-game-over-position` |
| `defensive-10` | `4k3/8/8/8/8/8/4K3/8 b - - 0 1` | `draw` | `e8d7` | `e8d7` | `runtime-rejected-game-over-position` |
| `defensive-12` | `4k3/8/8/8/8/8/8/4K3 w - - 0 1` | `draw` | `e1d1` | `e1d1` | `runtime-rejected-game-over-position` |
| `defensive-13` | `4k3/8/8/8/8/8/4K3/8 b - - 0 1` | `draw` | `e8d7` | `e8d7` | `runtime-rejected-game-over-position` |
| `defensive-14` | `2k5/8/8/8/8/8/8/4n1K1 w - - 0 4` | `draw` | `g1f1` | `g1f1` | `runtime-rejected-game-over-position` |
| `defensive-15` | `4k3/8/8/8/8/8/8/4K3 w - - 0 1` | `draw` | `e1d1` | `e1d1` | `runtime-rejected-game-over-position` |
| `endgame-03` | `7k/8/2b5/8/8/8/4B3/6K1 w - - 0 1` | `draw` | `e2d1` | `e2d3` | `runtime-rejected-game-over-position` |
| `endgame-08` | `7k/8/2b5/8/8/8/4B3/6K1 w - - 0 1` | `draw` | `e2d1` | `e2d3` | `runtime-rejected-game-over-position` |
| `endgame-13` | `7k/8/2b5/8/8/8/4B3/6K1 w - - 0 1` | `draw` | `e2d1` | `e2d3` | `runtime-rejected-game-over-position` |

## Accounting rules

- Terminal application rejection is **not** counted as a B1 selector failure.
- Terminal application rejection is **not** counted as a successful move application.
- No move was made to determine eligibility.
- No terminal move was forced through `ChessSimulator`.
- No candidate snapshot was regenerated.
- No Stockfish search was introduced.

## Production-path limitation

The eligible-panel runtime test passes, but the real App path remains outside B1:

`App.commitPlayerMove()` → `App.handleTurnAsync()` → `StockfishAdapter.getBestMove()` → `playUciMove()` → `ChessSimulator.playMove()`

B1 is not invoked by that path. The production-path classification is therefore **APPLICATION_SOURCE_BOUNDARY_ONLY**, not `LIVE_RUNTIME_PATH_CONFIRMED`.
