# GrimChess Order 1 — Baseline Runtime Report

## A. Baseline build status

The baseline is pinned on parent commit `f7cd9a89e8c4f6366c7ed7a778ae3acf0b89e180`; Order 1 work is isolated on branch `order-1-baseline-instrumentation`.

The clean install/build sequence is **not reproducible in this environment as checked out**:

- `npm ci --ignore-scripts` fails because the npm lockfile is inconsistent with the package metadata resolution (`@types/node` and `undici-types` mismatches).
- `pnpm install --frozen-lockfile --ignore-scripts` fails with a lockfile/config mismatch because the package-level `pnpm.overrides` is ignored by the installed pnpm 11.25.0.
- Tests fail before execution because `tsx` is unavailable.
- Build fails before compilation can resolve application dependencies because `react`, `chess.js`, Capacitor packages, and type packages are unavailable.
- Gradle wrapper 8.2.1 is available/downloadable, but no APK was generated because no `dist` exists.

No dependency or manifest was changed to force success. No APK artifact exists from this run.

## B. Instrumentation behavior

The Order 1 changes add only observation at the existing decision boundary:

```text
fenAfterPlayer
  -> existing getBestMove(fen, depth)
  -> existing StockfishAdapter UCI request/parser
  -> existing playUciMove(simulator, immediate.move)
  -> existing fenAfterBot
```

New trace events aggregate the existing data; they do not alter commands, settings, parser behavior, candidate conversion, prediction, or move application.

## C. Exact move-selection path

The active App source performs:

```text
const immediate = await runEngine(() => engineInstance.getBestMove(
  fenAfterPlayer,
  Math.min(DIFFICULTY[difficulty].depth, 8),
));
const immediateMove = playUciMove(simulator, immediate.move);
```

`getBestMove()` calls `analyze(fen, depth, 1)`. The adapter sends the existing `setoption name MultiPV value 1`, `position fen`, and `go depth` commands, parses `bestmove`, and returns it. The external Paradox/Prediction/Force outputs are called only later by the queued optional analysis block.

## D. Candidate/parser failure evidence

The preserved controlled records show:

- TX-CTRL-A: centipawn info line → `bestMove` and one `topMove`.
- TX-CTRL-B: mate score → `bestMove` present, `topMoves=[]` because the top-move loop accepts only `score cp`.
- TX-CTRL-C: bestmove-only → `bestMove` present, `topMoves=[]`.
- Current `candidatesFromTopMoves([])` returns `[]`.
- Current `PredictionMap.predict([])` throws `At least one engine candidate is required`.
- `candidatesFromAnalysis()` has a best-move fallback, but this is not the current top-move conversion path.

This remains controlled source-logic evidence, not a physical-device runtime trace.

## E. Runtime evidence still missing

- Android device/emulator execution of the Order 1 branch.
- A genuine exported `runtime_forensic.jsonl` trace.
- Actual UCI `uci` response and option defaults from the active worker.
- A production APK hash for the Order 1 branch.
- A reproduction of the historical failing FEN.

## F. Required final statement

**A. Baseline build status:** clean install/test/build is blocked by committed lockfile/config inconsistencies and missing installed dependencies; no source or dependency files were changed.

**B. Exact Stockfish configuration actually observed:** active adapter uses the single-threaded Stockfish 16 NNUE-labelled JS/WASM assets, `MultiPV=1` for immediate move selection, `go depth` with normal reply depth capped at 8, and a 45-second timeout. Threads, Hash, EvalFile, and actual engine defaults were not observed.

**C. Exact move-selection path:** `fenAfterPlayer → StockfishAdapter.getBestMove() → parsed bestmove → playUciMove() → fenAfterBot`.

**D. Whether instrumentation changed gameplay behavior:** source inspection shows no changed UCI command, search setting, parser, candidate path, or move-selection call. Runtime behavior was not device-tested because no APK was generated and no device was attached.

**E. Exact evidence for candidate/parser failure:** controlled TX-CTRL-B/C demonstrate `bestMove` with empty `topMoves`, and current `candidatesFromTopMoves([])` followed by `PredictionMap.predict([])` throws the recorded message.

**F. What remains unknown:** live causality, actual engine defaults, NNUE network identity/hash, production build provenance, and physical-device behavior.
