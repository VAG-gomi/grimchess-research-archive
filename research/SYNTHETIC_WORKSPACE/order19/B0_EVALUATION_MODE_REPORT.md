# GrimChess — B0 Evaluation Mode Report (Order 1.9.1)

## Status

**EVALUATION_MODE_LOCKED** for the observed B0 path: **CLASSICAL**.

**NETWORK_IDENTITY = UNRESOLVED**.

All measurements were performed in the disposable synthetic experimental environment. The frozen Stockfish JS/WASM assets were not replaced or modified.

## B0 UCI defaults

The bundled worker reported 17 UCI options. Relevant defaults:

| Option | Reported default | B0 action |
|---|---:|---|
| Threads | `1` | Not explicitly set |
| Hash | `16` | Not explicitly set |
| MultiPV | `1` | Explicitly set by B0 |
| Use NNUE | `false` | Not set by B0 |
| EvalFile | `nn-5af11540bbfe.nnue` | Not set by B0 |

B0 search commands were restricted to the existing contract: `setoption name MultiPV value 1`, `position fen ...`, and `go depth 8`.

## Evaluation-mode experiment

A fixed 12-position subset of the existing 90-position panel was used. Each condition used the same FENs, depth 8, MultiPV 1, bundled worker, JS/WASM assets, Threads default, Hash default, and browser runtime.

### E0 — observed baseline

- `Use NNUE` was not set.
- Reported default: `false`.
- `EvalFile`: `nn-5af11540bbfe.nnue`.
- Results: **12/12 bestmoves**, actual depth 8 in 12/12.
- Observable evaluator evidence: `info string classical evaluation enabled.` in **12/12** records.

**E0 = CLASSICAL.**

This is direct engine output, not an inference from the asset filename.

### E1 — explicit NNUE

The disposable harness additionally sent `setoption name Use NNUE value true`, while keeping the same FENs, MultiPV, depth, Threads, Hash, and assets.

- Results: **0/12 bestmoves**.
- Results: **0/12 completed depth-8 searches**.
- The engine emitted `Failed to download eval file.` for all 12 positions.
- A bounded one-position diagnostic additionally emitted: `NNUE evaluation used, but the network file was not loaded successfully.`

**E1 = NNUE FAILED TO LOAD.**

The explicit NNUE condition therefore does not provide a valid alternative move/evaluation baseline in this environment.

## Network identity and loading status

The engine-reported `EvalFile` value is treated as a filename, not proof of active network weights.

| Question | Finding |
|---|---|
| Named network string exists in the engine artifacts? | The filename is present as a string reference in the bundled single-engine WASM; this establishes a reference, not the weights’ identity. |
| Separate `.nnue` file present beside the bundled assets? | **No.** The directory contains JS/WASM engine files but no separate `nn-5af11540bbfe.nnue` file. |
| Network externally loaded during E1? | The engine attempted loading and reported `Failed to download eval file.` |
| Network embedded and usable for B0? | **Not established.** E0 explicitly reports classical evaluation. |
| Cryptographic identity of exact NNUE weights | **Not established.** |

Therefore: **NETWORK_IDENTITY = UNRESOLVED**. No network was downloaded, replaced, or modified.

## Frozen asset hashes

| Asset | SHA-256 |
|---|---|
| `stockfish-nnue-16-single.js` | `e2958bb89fc6ee0faedde87284bbb7e14da2ab224f06ca1bd82e62eaca87d00b` |
| `stockfish-nnue-16-single.wasm` | `a7acf7f20cb81d755b39b3dd42a4bdfd6e8c8d3d203d9fbdc525e40e1f68df08` |
| E0/E1 raw measurement export | `9b8d1ff9969ceb1109d0899859c9e7ff852a3aad4f80198e2bae3655f165e5d1` |

## Raw measurements

The complete E0/E1 records, including raw UCI output, FEN, bestmove, score, PV, nodes, timing, evaluator evidence, and failure output, are in `order191_eval_measurements.json`.

No application source, adapter, Stockfish setting, NNUE asset, candidate-ranking logic, or external architecture was changed.
