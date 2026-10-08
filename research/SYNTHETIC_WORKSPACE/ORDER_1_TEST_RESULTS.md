# GrimChess Order 1 — Test Results

## 1. Branch isolation

- Branch: `order-1-baseline-instrumentation`
- Parent baseline: `f7cd9a89e8c4f6366c7ed7a778ae3acf0b89e180`
- No other repository was modified.
- No Stockfish asset was modified.

## 2. Reproducibility tests

| Command | Result | Evidence |
|---|---|---|
| `npm ci --ignore-scripts` | **FAIL before install** | npm lock/package mismatch: `@types/node` and `undici-types` |
| `pnpm install --frozen-lockfile --ignore-scripts` | **FAIL before install** | `ERR_PNPM_LOCKFILE_CONFIG_MISMATCH`; package-level override not accepted by pnpm 11.25.0 |
| `npm test` | **FAIL before test execution** | `tsx` unavailable because install did not complete; 3 test files failed module resolution |
| `npm run build` | **FAIL before successful compile** | React, chess.js, Capacitor, type packages, and JSX runtime unavailable |
| `src/android/gradlew --version` | **PASS** | Gradle 8.2.1 downloaded and reported successfully |
| Android APK build | **NOT RUN** | No installed web dependencies / no generated `dist`; `adb` unavailable |

No lockfile or manifest was edited to resolve these failures.

## 3. Controlled decision-boundary test

Command:

```bash
node forensic/order1_decision_boundary_test.mjs
```

Result:

```json
{
  "status": "PASS",
  "selectedBy": "StockfishAdapter.getBestMove",
  "passedTo": "playUciMove",
  "appliedMove": "e2e4",
  "externalArchitectureConsumedByDecision": false,
  "calls": [
    "getBestMove:8/8/8/8/8/8/4K3/4k3 w - - 0 1:8",
    "playUciMove:e2e4"
  ]
}
```

This is a controlled injected-collaborator test of the source-defined call contract. It is not a physical Android execution and does not claim to reproduce Stockfish search output.

## 4. Instrumentation review

`git diff --check` passed. The Order 1 diff:

- adds `decisionId` to the trace context;
- emits `DECISION_STARTED` before the existing `getBestMove()` call;
- emits `ENGINE_RESPONSE` with the existing raw UCI response, parser fields, depth, MultiPV, and timing;
- emits `DECISION_ENGINE_RESULT` immediately before the existing `playUciMove()` call;
- emits `DECISION_COMPLETED` after the existing application result;
- emits `DECISION_STALE_REJECTED` when the existing epoch guard rejects the move.

No UCI command, engine parameter, parser rule, candidate conversion, prediction output, or move-selection statement was changed.

## 5. Required final statement

**A. Baseline build status:** not reproducible in the current sandbox because both committed lockfile routes reject installation; tests/build therefore fail from missing dependencies. No dependency files were changed.

**B. Exact Stockfish configuration actually observed:** Stockfish 16.0.0 package/wrapper, active single-threaded NNUE-labelled JS/WASM assets, MultiPV 1 for immediate moves, depth command with normal reply capped at 8, and 45-second timeout. Threads, Hash, EvalFile, and engine defaults were not observed from a live `uci` transcript.

**C. Exact move-selection path:** `fenAfterPlayer → getBestMove() → parsed bestmove → playUciMove() → fenAfterBot`.

**D. Whether instrumentation changed gameplay behavior:** no source-level decision behavior changed; the instrumentation only emits trace events. Device-level behavior was not tested because no APK was generated and no device was attached.

**E. Exact evidence for candidate/parser failure path:** preserved TX-CTRL-B/C records show `bestMove` with empty `topMoves`; current top-move conversion returns zero candidates; `PredictionMap.predict([])` throws the exact recorded error. This remains controlled source-logic evidence, not live-device causality.

**F. What remains unknown:** actual engine `uci` defaults, network identity/hash, live F1 runtime output, APK provenance for this branch, physical-device behavior, and whether the historical failure occurred at the reconstructed point.

Proto-Hybrid and candidate re-ranking were not implemented. Elo and chess-strength claims were not made.
