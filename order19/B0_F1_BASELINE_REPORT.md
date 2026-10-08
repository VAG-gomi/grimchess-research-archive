# B0-F1 Baseline Report

## Classification

**Environment:** SYNTHETIC COMPATIBILITY RECONSTRUCTION. This is not historical F1 provenance.

**B0-F1** is the measured existing software-path contract:

```text
FEN → StockfishAdapter.getBestMove() → MultiPV 1 → depth 8 → bestmove → playUciMove()
```

No external architecture output enters selection. No Stockfish binary, NNUE asset, search parameter, or application source was changed.

## Environment lock

| Item | Value |
|---|---|
| Source commit | `1d09c9a0efa27c0a61f97cf345ac8c909419d5fa` |
| Node | v22.13.0 |
| pnpm | 9.15.5 |
| Browser/runtime | Sandbox Chromium, web worker Stockfish |
| Synthetic tar-compat index | `c3c317b11115a48583324840019bebecddea43cfb74c437e7efdff00201b92d7` |
| Synthetic tar-compat package | `71e8eab07bd7d4a391c4b6bbd21cc3e7de24f86704c74e099fc12c72e422e857` |
| Stockfish JS | `e2958bb89fc6ee0faedde87284bbb7e14da2ab224f06ca1bd82e62eaca87d00b` |
| Stockfish WASM | `a7acf7f20cb81d755b39b3dd42a4bdfd6e8c8d3d203d9fbdc525e40e1f68df08` |
| package-lock | `7c7ee7ded25b6c43159eca1f064c00392ed9935683fd3a42aafd1322974fb0e5` |
| pnpm-lock | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` |

## UCI option inventory

The engine was queried with `uci` before measurements. The available option list was captured as follows.

| Option | Type | Engine-reported default | Min | Max | Application/harness action |
|---|---|---:|---:|---:|---|
| Debug Log File | string |  |  |  | Not explicitly set |
| Threads | spin | 1 | 1 | 1 | Not explicitly set |
| Hash | spin | 16 | 1 | 33554432 | Not explicitly set |
| Clear Hash | button | not reported |  |  | Not explicitly set |
| Ponder | check | false |  |  | Not explicitly set |
| MultiPV | spin | 1 | 1 | 500 | Explicitly set by adapter/harness |
| Skill Level | spin | 20 | 0 | 20 | Not explicitly set |
| Move Overhead | spin | 10 | 0 | 5000 | Not explicitly set |
| Slow Mover | spin | 100 | 10 | 1000 | Not explicitly set |
| nodestime | spin | 0 | 0 | 10000 | Not explicitly set |
| UCI_Chess960 | check | false |  |  | Not explicitly set |
| UCI_AnalyseMode | check | false |  |  | Not explicitly set |
| UCI_LimitStrength | check | false |  |  | Not explicitly set |
| UCI_Elo | spin | 1320 | 1320 | 3190 | Not explicitly set |
| UCI_ShowWDL | check | false |  |  | Not explicitly set |
| Use NNUE | check | false |  |  | Not explicitly set |
| EvalFile | string | nn-5af11540bbfe.nnue |  |  | Not explicitly set |

The application path explicitly sends only `setoption name MultiPV value 1`, plus `position fen` and `go depth 8`. Threads, Hash, Use NNUE, contempt, EvalFile, and all other listed options remain at engine defaults.

## Search contract

Each of the 90 frozen positions was run three times. Each decision record includes FEN, run, requested depth, actual depth, raw UCI output, parsed bestmove, candidate fields where present, score type, score, timing, nodes/nps/seldepth where exposed, principal variation, legality, application result, and fenAfterBot. The machine-readable records are in `B0_POSITION_RESULTS.jsonl`.

| Mode | Decisions | Runs | Legal | Applied | Move-stable positions | Candidate-order stable | Score-stable | Mean response ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| B0-F1 | 270 | 3 | 270/270 | 270/270 | 70/90 | 90/90 | 29/90 | 130.44 |
| B0-EXP | 270 | 3 | 270/270 | 270/270 | 67/90 | 90/90 | 21/90 | 250.59 |

## Interpretation

B0-F1 is the closest executable representation of the current live path. It selects the parsed Stockfish bestmove directly. The external GrimChess architecture is not a selection stage in this baseline.

No Elo, accuracy, win-probability, strength-increase, or reference-move claim is made: the 90-position suite has no valid reference-move set.
