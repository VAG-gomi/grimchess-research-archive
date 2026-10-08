# GrimChess Order 1 — Engine Configuration Report

## 1. Active asset identity

The active adapter constructor defaults to:

```text
/stockfish/stockfish-nnue-16-single.js
```

The wrapper resolves `stockfish-nnue-16-single.wasm`. The repository download script requests `stockfish@16.0.0`; the wrapper identifies as Stockfish.js 16. No separate `.nnue` file is packaged in the inspected source tree.

| Asset | SHA-256 |
|---|---|
| `stockfish-nnue-16-single.js` | `e2958bb89fc6ee0faedde87284bbb7e14da2ab224f06ca1bd82e62eaca87d00b` |
| `stockfish-nnue-16-single.wasm` | `a7acf7f20cb81d755b39b3dd42a4bdfd6e8c8d3d203d9fbdc525e40e1f68df08` |

## 2. Explicitly configured by the active adapter

| Setting | Active behavior |
|---|---|
| Worker | `stockfish-nnue-16-single.js` |
| Initialization | `uci`, then `isready` |
| MultiPV for immediate bot move | `1` |
| MultiPV for analysis/top moves | `3` |
| Search limit | `go depth N` |
| Normal reply depth | `min(selected difficulty depth, 8)` |
| Black-player opening reply depth | `min(selected difficulty depth, 10)` |
| Post-decision analysis depth | `8`, MultiPV `3`; additional best move depth `10` |
| Next-position top moves | depth `8`, top `3` |
| Command timeout | `45,000 ms` |

## 3. Not explicitly configured by the active adapter

| Setting | Status |
|---|---|
| Threads | Not set; engine default not observed |
| Hash | Not set; engine default not observed |
| Use NNUE | Not sent by active adapter; NNUE behavior inferred only from asset label, not live option output |
| EvalFile | Not set; network identity/hash not observed |
| UCI_LimitStrength/UCI_Elo | Not set |
| movetime | Not used |
| Skill Level | Not set |
| Contempt | Not set |

The alternate `engine/stockfish.ts` sends `Use NNUE true`, but no App import reaches that module in the inspected baseline.

## 4. Actual UCI command sequence

```text
uci
isready
setoption name MultiPV value 1|3
position fen <FEN>
go depth <N>
```

The adapter waits for `uciok`, `readyok`, and `bestmove`. It does not capture the initial `uci` response into a persistent configuration report yet; Order 1 therefore records the configuration source and explicitly marks engine defaults as unobserved.

## 5. Network identity limitation

The active payload is NNUE-labelled, but the inspected source provides no separate network file or verified `EvalFile` output. The exact embedded network identity/hash cannot be claimed from filenames alone.

## 6. Preservation statement

Order 1 did not modify Stockfish JS/WASM bytes, NNUE weights, UCI settings, depth policy, parser logic, or move-selection behavior.
