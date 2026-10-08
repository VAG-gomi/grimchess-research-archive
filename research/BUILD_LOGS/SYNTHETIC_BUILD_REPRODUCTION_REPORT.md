# GrimChess — Order 1.8 Synthetic Build and Runtime Reproduction Report

## Executive classification

| Field | Status |
|---|---|
| **Baseline type** | **Synthetic Compatibility Reconstruction** |
| Historical `tar-compat` | **NOT RECOVERED** |
| Synthetic `tar-compat` | **CONFIRMED COMPATIBLE FOR TESTED INTERFACE** |
| Historical F1 build | **NOT REPRODUCED** |
| Synthetic web build | **SUCCESS** |
| Capacitor synchronization | **SUCCESS** |
| Android debug build | **BLOCKED BY ENVIRONMENT** |
| Web runtime smoke test | **SUCCESS** |
| Order 1 decision boundary | **PRESERVED** |
| Proto-Hybrid logic | **NOT IMPLEMENTED** |

Every result in this report refers to the disposable workspace `/home/ubuntu/grimchess-order18-synthetic`. It must not be represented as the historical F1 environment.

## 1. Source and synthetic dependency identity

The disposable workspace was created from the accepted Order 1.7 source commit:

```text
1d09c9a0efa27c0a61f97cf345ac8c909419d5fa
Document Order 1.7 synthetic dependency compatibility experiment
```

The only supplied dependency artifact was the already-tested synthetic candidate at `vendor/tar-compat`:

| File | SHA-256 |
|---|---|
| `vendor/tar-compat/index.js` | `c3c317b11115a48583324840019bebecddea43cfb74c437e7efdff00201b92d7` |
| `vendor/tar-compat/package.json` | `71e8eab07bd7d4a391c4b6bbd21cc3e7de24f86704c74e099fc12c72e422e857` |

The candidate was copied byte-for-byte from the previously tested Order 1.7 candidate. It was not regenerated or modified.

## 2. Environment

| Item | Observed value |
|---|---|
| Node | `v22.13.0` |
| npm | `10.9.2` |
| pnpm used for install | `9.15.5` via `npx --yes pnpm@9.15.5` |
| Java | OpenJDK `21.0.12.1` |
| Android SDK variables | `ANDROID_HOME` unset; `ANDROID_SDK_ROOT` unset |
| `adb` | Not available on PATH |
| Build source | Order 1.7 commit above |

## 3. Frozen dependency installation

Command executed from `src/`:

```text
npx --yes pnpm@9.15.5 install --frozen-lockfile
```

Result: **PASS**.

The lockfile was accepted as frozen and pnpm reported 180 packages installed. No dependency update or lockfile regeneration occurred.

| Measurement | Value |
|---|---|
| Lockfile SHA-256 before | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` |
| Lockfile SHA-256 after | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` |
| Package count | 180 |
| Download/reuse | 0 downloaded, 180 reused |
| Postinstall | `esbuild@0.28.2` ran `node install.js`; completed successfully |
| Install warnings | None reported |

## 4. Dependency graph verification

The resolved graph was:

```text
@capacitor/cli 6.2.2
└─ tar file:../vendor/tar-compat
   └─ tar-upstream → tar 7.5.22
```

The runtime resolver confirmed that Capacitor’s `tar` request resolved to the local synthetic package. The synthetic package exposed a default-compatible object with a callable `.extract` method.

Locked versions verified after installation:

| Package | Version |
|---|---:|
| `@capacitor/cli` | 6.2.2 |
| `@capacitor/core` | 6.2.2 |
| `@capacitor/android` | 6.2.2 |
| `@capacitor/preferences` | 6.0.4 |
| `typescript` | 5.9.3 |
| `vite` | 5.4.21 |
| `react` | 18.3.1 |
| `react-dom` | 18.3.1 |
| `chess.js` | 1.4.0 |

No unexpected tar version entered the graph and no dependency upgrade occurred.

## 5. Repository tests

The declared command was run exactly:

```text
npm test
```

Result: **PASS**.

The test report recorded:

```text
# tests 38
# pass 38
# fail 0
# cancelled 0
# skipped 0
# todo 0
```

The suites included Integration, ParadoxEngine, ChessSimulator, MoveClassifier, and ForceModel. No source repair was needed.

## 6. Web build

The existing command was run exactly:

```text
npm run build
```

Result: **SUCCESS**. Vite `5.4.21` transformed 58 modules and generated `src/dist`. Source maps were present for both JavaScript bundles.

The complete artifact list and hashes are in [SYNTHETIC_ARTIFACT_MANIFEST.md](./SYNTHETIC_ARTIFACT_MANIFEST.md).

The active single-NNUE Stockfish assets copied into `dist` retained their frozen hashes:

```text
e2958bb89fc6ee0faedde87284bbb7e14da2ab224f06ca1bd82e62eaca87d00b  dist/stockfish/stockfish-nnue-16-single.js
a7acf7f20cb81d755b39b3dd42a4bdfd6e8c8d3d203d9fbdc525e40e1f68df08  dist/stockfish/stockfish-nnue-16-single.wasm
```

## 7. Order 1 instrumentation validation

The source path remains:

```text
fenAfterPlayer
  → StockfishAdapter.getBestMove()
  → parsed bestmove
  → playUciMove()
  → fenAfterBot
```

The built `index` source map retains `fenAfterPlayer`, `getBestMove`, and `playUciMove`. The dependency-free controlled boundary test returned:

```json
{
  "status":"PASS",
  "selectedBy":"StockfishAdapter.getBestMove",
  "passedTo":"playUciMove",
  "appliedMove":"e2e4",
  "externalArchitectureConsumedByDecision":false,
  "calls":[
    "getBestMove:8/8/8/8/8/8/4K3/4k3 w - - 0 1:8",
    "playUciMove:e2e4"
  ]
}
```

The synthetic dependency does not enter immediate move selection. External architecture remains analysis-only in this path.

## 8. Capacitor synchronization

The existing command was run exactly:

```text
npm run sync
```

Result: **SUCCESS**.

Capacitor copied the web assets, created `capacitor.config.json`, updated Android plugins, and found one plugin: `@capacitor/preferences@6.0.4`.

Generated Android dependency configuration retained the locked `.pnpm` paths:

```text
@capacitor/android@6.2.2_@capacitor/core@6.2.2
@capacitor/preferences@6.0.4_@capacitor/core@6.2.2
```

Generated-file hashes are recorded in the artifact manifest.

## 9. Android build

The existing Gradle debug build was attempted without changing Android configuration:

```text
cd android
./gradlew assembleDebug
```

Result: **ANDROID_BUILD_BLOCKED_BY_ENVIRONMENT**.

Gradle configuration began and emitted only the existing `flatDir` warnings before the first actionable failure:

```text
Could not determine the dependencies of task ':app:compileDebugJavaWithJavac'.
> Could not determine the dependencies of null.
   > SDK location not found. Define a valid SDK location with an ANDROID_HOME environment variable or by setting the sdk.dir path in .../android/local.properties.
```

`ANDROID_HOME` and `ANDROID_SDK_ROOT` were unset, and no `adb` executable was available. No APK or AAB was produced. No project declaration or Android configuration was changed to bypass this environment obstruction.

## 10. Runtime smoke test

Because a runnable web build was produced, a minimal web smoke test was performed against the disposable `dist` directory served locally.

Observed sequence:

1. Application started and displayed the GrimChess interface.
2. Chessboard loaded.
3. A legal human move was submitted: `c2c4`.
4. Engine response occurred: `e7e5`.
5. The selected bot move was applied and the move history displayed `1. c4 e5`.
6. The exported forensic trace contained 154 events, including `DECISION_STARTED`, `DECISION_ENGINE_RESULT`, and `DECISION_COMPLETED`.
7. The transaction recorded `parsedBestMove: e7e5`, `moveApplicationResult: applied`, and the resulting `fenAfterBot`.
8. The application remained responsive after the move.

The exported trace is at `Downloads/runtime_forensic.jsonl` with SHA-256:

```text
5f6c0899627d5a55944e1821c5af0d5c23fc12c2295d3399565c87c92bed2079
```

The trace’s decision evidence included:

```text
DECISION_STARTED: fenAfterPlayerMove = .../2P5/8/PP1PPPPP/... b ...
DECISION_ENGINE_RESULT: parsedBestMove = e7e5
DECISION_COMPLETED: moveApplicationResult = applied
```

No external architecture output was consumed by immediate move selection.

## 11. Historical interpretation

This order demonstrates a functional synthetic build and web runtime boundary. It does **not** demonstrate historical F1 reproduction. The historical `tar-compat` artifact remains unrecovered, and the historical package-manager/build environment remains unproven.

The result is therefore **synthetic build/runtime reconstruction**, not historical provenance, not an Elo result, and not evidence of Proto-Hybrid effectiveness.
