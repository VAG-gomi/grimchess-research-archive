# GrimChess — Order 2.1 Runtime Integration Failure Report

## Overall result

**FULL_PANEL_INTEGRATION = NOT PASSED**

- B1 selections produced: 90/90
- B1 move applications succeeded: **75/90**
- B1 move applications rejected: **15/90**
- Additional Stockfish searches: 0
- No fallback was silently counted as B1 success.

## Failure cause

All 15 failures have the explicit reason:

`runtime-rejected-game-over-position`

The existing `ChessSimulator.playMove()` implementation returns no move when `game.isGameOver()` is true. The selector still returned a candidate, but the actual runtime correctly refused to apply a move to a terminal position. The FEN was not changed.

| Position | Input FEN | B0 move | B1 move | B0 applied | B1 applied |
|---|---|---|---|---|---|
| `defensive-01` | `4k3/8/8/8/8/8/4K3/8 b - - 0 1` | `e8d7` | `e8d7` | False | False |
| `defensive-03` | `4k3/8/8/8/8/8/8/4K3 w - - 0 1` | `e1d1` | `e1d1` | False | False |
| `defensive-04` | `4k3/8/8/8/8/8/4K3/8 b - - 0 1` | `e8d7` | `e8d7` | False | False |
| `defensive-05` | `3k4/8/8/8/8/8/4K3/8 b - - 0 4` | `d8c7` | `d8c7` | False | False |
| `defensive-06` | `4k3/8/8/8/8/8/8/4K3 w - - 0 1` | `e1d1` | `e1d1` | False | False |
| `defensive-07` | `4k3/8/8/8/8/8/4K3/8 b - - 0 1` | `e8d7` | `e8d7` | False | False |
| `defensive-09` | `4k3/8/8/8/8/8/8/4K3 w - - 0 1` | `e1d1` | `e1d1` | False | False |
| `defensive-10` | `4k3/8/8/8/8/8/4K3/8 b - - 0 1` | `e8d7` | `e8d7` | False | False |
| `defensive-12` | `4k3/8/8/8/8/8/8/4K3 w - - 0 1` | `e1d1` | `e1d1` | False | False |
| `defensive-13` | `4k3/8/8/8/8/8/4K3/8 b - - 0 1` | `e8d7` | `e8d7` | False | False |
| `defensive-14` | `2k5/8/8/8/8/8/8/4n1K1 w - - 0 4` | `g1f1` | `g1f1` | False | False |
| `defensive-15` | `4k3/8/8/8/8/8/8/4K3 w - - 0 1` | `e1d1` | `e1d1` | False | False |
| `endgame-03` | `7k/8/2b5/8/8/8/4B3/6K1 w - - 0 1` | `e2d1` | `e2d3` | False | False |
| `endgame-08` | `7k/8/2b5/8/8/8/4B3/6K1 w - - 0 1` | `e2d1` | `e2d3` | False | False |
| `endgame-13` | `7k/8/2b5/8/8/8/4B3/6K1 w - - 0 1` | `e2d1` | `e2d3` | False | False |

## What was not done

- No terminal-position move was forced through the simulator.
- No candidate was regenerated.
- No Stockfish setting was changed.
- No fallback was invented.
- No failure was relabeled as a successful hybrid application.
- Historical GrimChess modules were not activated.

## Failure-policy status

The B1 selector itself did not fail: each failed runtime transaction had `b1Status=SELECTED`, because the candidate was valid and legal according to the snapshot FEN. The subsequent application boundary rejected the move due to the simulator's terminal-position guard. This distinction is preserved in the position records and traces.

The result is therefore an **integration failure for those positions**, not a selector failure.
