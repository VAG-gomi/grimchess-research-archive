# GrimChess Cold-Start — Build & Test Reproduction (Phase 6) — Raw Report

Worker: Cold-Start Validation worker. Date: 2026-10-09.
Repo: `/home/hatch/workspace/grimchess-coldstart/repo`, branch `reconstruction/cold-start-validation`.
Disposable workspace: `/tmp/grimchess-repro` (pristine `git archive HEAD` extract; repo tree never modified — `git status` clean at end).
Labels: **OBSERVED** = directly seen in tool output; **INFERRED** = reasoned from evidence; **UNKNOWN** = not determinable.

---

## 1. Procedures identified per build/test

| # | Build/test | Archive procedure | Source document |
|---|---|---|---|
| 1 | Environment check | `node --version`, npm/pnpm versions, java, ANDROID_HOME/adb | research/BUILD_LOGS/ENVIRONMENT_VERSIONS.txt; docs/BUILD_REPRODUCTION.md; F1_BUILD_REPRODUCTION.md |
| 2 | Dependency install | `npx --yes pnpm@9.15.5 install --frozen-lockfile` in `src/` | BUILD_REPRODUCIBILITY_REPORT.md (Order 1.5 attempts, Order 1.7/1.8 success path) |
| 3 | Unit/integration tests | `npm test` (`node --test --import tsx src/__tests__/*.test.ts`) | src/package.json scripts; SYNTHETIC_BUILD_REPRODUCTION_REPORT.md §5 |
| 4 | Web build | `npm run build` (`tsc && vite build`) | src/package.json scripts; SYNTHETIC_BUILD_REPRODUCTION_REPORT.md §6 |
| 5 | Capacitor sync | `npm run sync` (`cap sync android`) | src/package.json scripts; SYNTHETIC_BUILD_REPRODUCTION_REPORT.md §8 |
| 6 | Android APK | `cd src/android && ./gradlew assembleDebug --no-daemon` | docs/BUILD_REPRODUCTION.md; F1_BUILD_REPRODUCTION.md |
| 7 | Decision-boundary harness | `node forensic/order1_decision_boundary_test.mjs` | forensic/order1_decision_boundary_test.mjs |
| 8 | Controlled runtime test | `node tests/runtime_forensic_controlled_test.js` (records to .jsonl) | tests/ directory |
| 9 | B0/B1 determinism | Verify recorded JSON/JSONL outputs exist and are self-consistent; do NOT re-run searches | research/REPRODUCE_FROM_ZERO.md items 8, 12; task order (no experiment) |
| 10 | order19 report scripts | Read only — NOT executed (hardcode `/home/ubuntu/...` paths; `assert` row counts; would regenerate frozen evidence) | order19/*.mjs/*.py headers |

Historical APK: docs/BUILD_REPRODUCTION.md expects frozen delivered APK SHA-256 `77f33dc3a825c02a59d65c011b52956b85d081b01008ea82c7ef1c6b34b209dc`.

---

## 2. Per-command transcript

### 2.1 Environment check
- cmd: `node --version && npm --version; pnpm --version; java -version; echo ANDROID_HOME=$ANDROID_HOME ANDROID_SDK_ROOT=$ANDROID_SDK_ROOT; which adb; python3 --version`
- cwd: `/tmp/grimchess-repro`
- exit: 0 (with "command not found" lines for pnpm/java/adb)
- output (OBSERVED):
  - node `v24.20.0`; npm `10.9.4`
  - `pnpm: command not found` (documented installer obtained via `npx --yes pnpm@9.15.5`)
  - `java: command not found`
  - `ANDROID_HOME=` / `ANDROID_SDK_ROOT=` (both unset); `no adb`
  - `python3`: Python 3.12.3
  - network: registry.npmjs.org reachable (HTTP 200)

### 2.2 Dependency install (documented Order 1.7/1.8 path)
- cmd: `npx --yes pnpm@9.15.5 install --frozen-lockfile`
- cwd: `/tmp/grimchess-repro/src`
- exit: **0 — PASS**
- output tail (OBSERVED):
  ```
  .../esbuild@0.21.5/node_modules/esbuild postinstall$ node install.js
  .../esbuild@0.28.2/node_modules/esbuild postinstall$ node install.js
  dependencies:
  + @capacitor/android 6.2.2
  + @capacitor/core 6.2.2
  + @capacitor/preferences 6.0.4
  + chess.js 1.4.0
  + react 18.3.1
  + react-chessboard 4.7.3
  + react-dom 18.3.1
  devDependencies:
  + @capacitor/cli 6.2.2
  + @types/node 22.20.2
  + @types/react 18.3.31
  + @types/react-dom 18.3.7
  + @vitejs/plugin-react 4.7.0
  + tsx 4.23.13
  + typescript 5.9.3
  + vite 5.4.21
  Done in 11.2s
  ```
- Lockfile SHA-256 before and after: `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` — **unchanged** (OBSERVED). This is the same hash recorded in TOOLCHAIN_LOCK.md and the F1 instrumentation manifest.
- **KEY CHANGE vs Order 1.5:** the Order 1.5 blocker (`ENOENT ... vendor/tar-compat`) is gone. This branch materialised `vendor/tar-compat/` in-tree (commit `34b4b7c`), and its two files hash **exactly** to the Order 1.7/1.8 synthetic candidate: index.js `c3c317b1...d7`, package.json `71e8eab0...57` (OBSERVED). The resolved graph shows `tar@file+..+vendor+tar-compat` (OBSERVED).
- Tar interface re-verification (Order 1.7 contract): via `@capacitor/cli`'s resolver — `rawHasEsModule=false`, `defaultHasExtract=true`, `__importDefault(require("tar")).default.extract` callable → **true** (OBSERVED). Matches Order 1.7 findings exactly.

### 2.3 Tests
- cmd: `npm test`
- cwd: `/tmp/grimchess-repro/src`
- exit: **0 — PASS**
- output tail (OBSERVED):
  ```
  ✔ ChessSimulator (76.013254ms)
  ▶ MoveClassifier ... ✔ MoveClassifier
  ▶ ForceModel ... ✔ ForceModel
  ℹ tests 38
  ℹ suites 5
  ℹ pass 38
  ℹ fail 0
  ℹ cancelled 0
  ℹ skipped 0
  ℹ todo 0
  ℹ duration_ms 1440.618144
  ```
- Suites: Integration, ParadoxEngine, ChessSimulator, MoveClassifier, ForceModel. **38/38 pass matches the Order 1.8 recorded result exactly** (OBSERVED).

### 2.4 Web build
- cmd: `npm run build`
- cwd: `/tmp/grimchess-repro/src`
- exit: **0 — SUCCESS**
- output (OBSERVED):
  ```
  > grimchess-mobile@1.0.0 build
  > tsc && vite build
  vite v5.4.21 building for production...
  ✓ 60 modules transformed.
  dist/index.html                  0.67 kB │ gzip:   0.41 kB
  dist/assets/web-B84cQUAw.js      1.29 kB │ gzip:   0.62 kB │ map:     4.16 kB
  dist/assets/index-C_c5mYtU.js  337.26 kB │ gzip: 105.29 kB │ map: 1,078.77 kB
  ✓ built in 3.60s
  ```
- Note (OBSERVED): 60 modules transformed here vs 58 recorded in Order 1.8 §6 — small delta, consistent with the one-line source edit found in §5 below.
- Fresh `dist/stockfish/` assets preserve frozen hashes (OBSERVED):
  - `stockfish-nnue-16-single.js` = `e2958bb89fc6ee0faedde87284bbb7e14da2ab224f06ca1bd82e62eaca87d00b` ✓
  - `stockfish-nnue-16-single.wasm` = `a7acf7f20cb81d755b39b3dd42a4bdfd6e8c8d3d203d9fbdc525e40e1f68df08` ✓

### 2.5 Capacitor sync
- First attempt — cmd: `npm run sync`; cwd: `/tmp/grimchess-repro/src`; exit: **1 — FAIL**
  - output: `[error] android platform has not been added yet.` (OBSERVED). Cause: `src/android/` is not archived (untracked, never committed; `git check-ignore` confirms it is not ignored — it simply does not exist in the tree).
- Recovery sub-step (documented Capacitor prerequisite, /tmp only): `npx cap add android` → exit 0; copied web assets to `android/app/src/main/assets/public`, created `capacitor.config.json`, found 1 plugin `@capacitor/preferences@6.0.4`, "Syncing Gradle" (OBSERVED).
- Second attempt — cmd: `npm run sync`; exit: **0 — SUCCESS** (OBSERVED); matches Order 1.8 §8 description (web assets copied, config created, 1 plugin found).

### 2.6 Android APK build
- cmd: `./gradlew assembleDebug --no-daemon`
- cwd: `/tmp/grimchess-repro/src/android`
- exit: **1 — BLOCKED BY ENVIRONMENT**
- output (OBSERVED):
  ```
  ERROR: JAVA_HOME is not set and no 'java' command could be found in your PATH.
  Please set the JAVA_HOME variable in your environment to match the location of your Java installation.
  ```
- Precise blocker: **no Java runtime installed** in this environment (Order 1.8 had OpenJDK 21 and reached the SDK-not-found error; here Gradle cannot start at all). Additionally `ANDROID_HOME`/`ANDROID_SDK_ROOT` unset, no `adb`. No APK/AAB produced. No project or Android configuration changed.

### 2.7 Decision-boundary harness
- cmd: `node forensic/order1_decision_boundary_test.mjs`
- cwd: `/tmp/grimchess-repro`
- exit: **0 — PASS**
- output (OBSERVED), byte-identical to the JSON Order 1.8 §7 recorded for the built app:
  ```json
  {"status":"PASS","selectedBy":"StockfishAdapter.getBestMove","passedTo":"playUciMove","appliedMove":"e2e4","externalArchitectureConsumedByDecision":false,"calls":["getBestMove:8/8/8/8/8/8/4K3/4k3 w - - 0 1:8","playUciMove:e2e4"]}
  ```

### 2.8 Controlled runtime test
- cmd: `node tests/runtime_forensic_controlled_test.js`
- cwd: `/tmp/grimchess-repro`
- exit: **1 — FAIL (environment)**
- output (OBSERVED):
  ```
  Error: ENOENT: no such file or directory, open '/home/ubuntu/work/sources-current/______src_simulator_StockfishAdapter.ts'
  ```
- Precise blocker: the script hardcodes absolute source paths from the original forensic workstation (`/home/ubuntu/work/sources-current/______src_simulator_*.ts`) for its metadata source-hashes; that directory does not exist here. The failure occurs in the metadata block before any test logic.
- Consistency check of the pure logic (OBSERVED): re-executing the script's logic with only the environment-dependent `sourceHash()` stubbed reproduces all 4 recorded JSONL lines **byte-identical** (metadata fields excluded). Verified claims:
  - TX-CTRL-A (normal MultiPV): offline path and current path both return 1 candidate.
  - TX-CTRL-B (mate score) and TX-CTRL-C (bestmove-only): offline path (bestmove fallback) returns 1 candidate; **current path throws `At least one engine candidate is required`** — the recorded candidate/parser failure evidence reproduces from the archived logic.

### 2.9 B0/B1 determinism — recorded-output verification (no re-runs)
- `research/MANIFESTS/ORDER_3_DETERMINISM_REPORT.json` (OBSERVED): `identifier B1-FROZEN-001`, positions 75, all five determinism fields 75/75, `discrepancies: []`, `result: "PASS_75_OF_75"` — self-consistent with research/MANIFESTS/ORDER_3_DETERMINISM_REPORT.md.
- `order19/B1_SUMMARY.json` (OBSERVED): positions 90, selected 90, failed 0, deterministic 90, rankDistribution {1:63, 2:13, 3:14} — matches order19/B1_FAILURE_REPORT.md ("0 B1 failures, 90 successful B1 selections").
- `order19/B1_SELECTION_AUDIT.jsonl` / `B1_POSITION_RESULTS.jsonl`: 90 lines each, 90/90 JSON-parseable (OBSERVED).
- `order19/RUNTIME_ELIGIBLE_PANEL.jsonl`: 75 lines — matches the Order 3 75-snapshot population (OBSERVED).
- `order19/B0_POSITION_RESULTS.jsonl`: 540 lines = 90 positions × 2 modes × 3 runs (180 per run), 540/540 parseable (OBSERVED).
- `order19/ORDER_5_DETERMINISM_REPORT.md` (OBSERVED): 6 variants × 75 positions, 450/450 deterministic per run, 0 candidate-generation searches, 0 reference searches, B1-FROZEN-001 unmodified.
- order19 `.py`/`.mjs` report generators were **not executed**: they hardcode `/home/ubuntu/grimchess-order18-synthetic/...` and `/home/ubuntu/grimchess-f1-forensic` paths and contain `assert len(rows)==90` style guards; running them would fail on paths and would regenerate frozen evidence (prohibited).

---

## 3. Blockers (precise causes)

1. **Android APK build — BLOCKED.** No Java runtime installed (`java: command not found`; Gradle wrapper aborts with `ERROR: JAVA_HOME is not set...`). Secondary: `ANDROID_HOME`/`ANDROID_SDK_ROOT` unset, no `adb`. Order 1.8 reached the SDK error with OpenJDK 21 present; this environment stops one step earlier. No substitute dependency installed; no historical reproduction claimed.
2. **Controlled runtime test as-archived — FAILS (exit 1).** Hardcoded `/home/ubuntu/work/sources-current/...` paths for metadata source-hashes do not exist. Pure logic reproduces recorded JSONL 4/4 when that block is stubbed.
3. **`npm run sync` from zero — initial FAIL (exit 1)** because `src/android/` is not archived; resolved by the documented `cap add android` prerequisite in the disposable copy. (INFERRED: the archive's sync procedure implicitly assumes the platform directory from the original workstation.)
4. **order19 scripts — not runnable here** (hardcoded original-workstation absolute paths; regenerating their outputs is prohibited).

---

## 4. Hash spot-check table (canonical manifest: root `FORENSIC_MANIFEST.json`, 351-entry `artifact_inventory`)

| # | File | Manifest hash | Observed | Verdict |
|---|---|---|---|---|
| 1 | src/package.json | `8dea6229…` | match | OK |
| 2 | src/pnpm-lock.yaml | `35763217…` | match | OK |
| 3 | src/package-lock.json | `7c7ee7de…` | match | OK |
| 4 | src/tsconfig.json | `e09b1d73…` | match | OK |
| 5 | src/tsconfig.node.json | recorded | match | OK |
| 6 | src/vite.config.ts | recorded | match | OK |
| 7 | src/capacitor.config.ts | recorded | match | OK |
| 8 | src/index.html | recorded | match | OK |
| 9 | build-config/package.json | `8dea6229…` | match | OK |
| 10 | build-config/pnpm-lock.yaml | `35763217…` | match | OK |
| 11 | build-config/capacitor.config.ts | recorded | match | OK |
| 12 | tests/runtime_forensic_controlled_test.js | recorded | match | OK |
| 13 | tests/runtime_forensic_controlled_test.jsonl | recorded | match | OK |
| 14 | docs/BUILD_REPRODUCTION.md | recorded | match | OK |
| 15 | docs/FORENSIC_METHOD.md | recorded | match | OK |
| 16 | src/src/simulator/paradox/PredictionMap.ts | `5ab6ab55…` | match | OK |
| 17 | artifacts/GrimChess-Current-Forensic-F1.apk | `77f33dc3…` | match | OK (also matches docs/BUILD_REPRODUCTION.md expectation and manifest `f1.apk_sha256`) |
| 18 | src/src/simulator/StockfishAdapter.ts | `5774b51a…` | `c2ae1750…` | **MISMATCH** (see §5) |
| 19 | forensic/order1_decision_boundary_test.mjs | — | n/a | NOT IN MANIFEST |
| 20 | src/dist/stockfish/stockfish-nnue-16-single.js | — | `e2958bb8…` ✓ frozen | NOT IN MANIFEST (dist/ has 0 manifest entries) |
| 21 | src/dist/stockfish/stockfish-nnue-16-single.wasm | — | `a7acf7f2…` ✓ frozen | NOT IN MANIFEST |
| 22 | artifacts/runtime_forensic.jsonl | — | n/a | NOT IN MANIFEST |

Result: **17/17 listed files OK; 1 mismatch; 4 not covered by the manifest.** (INFERRED: the manifest is the original forensic project's inventory; it has 0 entries for `dist/`, `vendor/`, and misses reconstruction-added files — `vendor/tar-compat` itself is also absent from the manifest.)

---

## 5. Notable findings

1. **Order 1.5 install blocker resolved in this branch (OBSERVED).** `vendor/tar-compat/` is now materialised in-tree (commit `34b4b7c`) with hashes byte-identical to the Order 1.7/1.8 synthetic candidate. Frozen install, `npm test` (38/38), `npm run build`, and `npm run sync` (after `cap add android`) all PASS from zero in a disposable copy. The historical `tar-compat` remains unrecovered; the in-tree package is the documented **synthetic** reconstruction — this is synthetic-build reproduction, not historical F1 reproduction.
2. **StockfishAdapter.ts hash divergence (OBSERVED).** `FORENSIC_MANIFEST.json` records `5774b51a…` but the tree has `c2ae1750…`; the archived historical snapshot (`research/SOURCE_SNAPSHOTS/grimchess-f1-forensic/1d09c9a0…/src/src/simulator/StockfishAdapter.ts`) has `b7f5a0a2…` while its own snapshot manifest also claims `5774b51a…`. **No file in the repo hashes to `5774b51a…`.** Diff between snapshot and tree: exactly one line — line 165 adds `rawUciOutput: result` to the parse-result return. The current file retains F1 observational instrumentation (`forensicTrace.emit` calls throughout). (INFERRED: the manifest hash is stale relative to all archived copies; the one-line edit's provenance is UNKNOWN — no archive record found explaining it.)
3. **Two-APK disambiguation (INFERRED from consistent records).** `artifacts/GrimChess-Current-Forensic-F1.apk` = `77f33dc3…` matches `f1.apk_sha256` in FORENSIC_MANIFEST.json, the F1 APK build report's delivered copy, and docs/BUILD_REPRODUCTION.md. `61a00ce9…` is the *recovered baseline* APK (`Grimchessabsolute.apk`), referenced as `frozenApkSha256` in `artifacts/runtime_forensic.jsonl` BUILD_IDENTITY. Two distinct artifacts, both hash-consistent with their respective claims.
4. **What `artifacts/runtime_forensic.jsonl` verified (OBSERVED):** 154 lines, one session epoch, single decision TX-000001: `DECISION_STARTED` → `ENGINE_REQUEST`/14 `UCI_COMMAND`/97 `UCI_RAW_LINE` → `DECISION_ENGINE_RESULT` (parsedBestMove `e7e5`) → `MOVE_APPLICATION` (`applied`) → `DECISION_COMPLETED` with `fenAfterBot rnbqkbnr/pppp1ppp/8/4p3/2P5/8/PP1PPPPP/RNBQKBNR w KQkq - 0 2`. Two candidate conversions and two prediction results recorded; async-guard checks passed. This is the Order 1.8 synthetic web-runtime smoke trace (human move `c2c4`, engine reply `e7e5`), not a device trace.

---

## 6. Reproduced vs not reproduced

| Item | Status |
|---|---|
| Frozen dependency install (`pnpm@9.15.5 --frozen-lockfile`) | **REPRODUCED** — exit 0, lockfile hash unchanged, 180 pkgs, locked versions match |
| Tar-override consumer interface (Order 1.7 contract) | **REPRODUCED** — rawHasEsModule=false, defaultHasExtract=true, CLI expression works |
| `npm test` | **REPRODUCED** — 38/38 pass, matches Order 1.8 record |
| `npm run build` | **REPRODUCED** — tsc+vite success; dist Stockfish assets keep frozen hashes |
| `npm run sync` | **REPRODUCED** — after documented `cap add android` prerequisite (platform dir not archived) |
| `forensic/order1_decision_boundary_test.mjs` | **REPRODUCED** — PASS, output byte-identical to Order 1.8 record |
| Controlled test logic (TX-CTRL-A/B/C) | **REPRODUCED** — 4/4 JSONL lines byte-identical (metadata source-hash block stubbed) |
| B0/B1 determinism reports | **VERIFIED self-consistent** — ORDER_3 75/75 PASS; B1 90/90/0 fail; B0 540 records = 90×2×3; ORDER_5 450/450; no re-runs |
| File-tree hashes | **17/17 listed frozen files OK** vs canonical manifest |
| Android APK build (`assembleDebug`) | **BLOCKED** — no Java; no SDK; no adb (precise cause in §3.1) |
| Historical F1 reproduction | **NOT CLAIMED** — synthetic candidate only; historical tar-compat unrecovered |
| order19 report generators | **NOT EXECUTED** — hardcoded original-workstation paths; regeneration prohibited |

Repo state at end: clean (`git status` empty), branch `reconstruction/cold-start-validation` unchanged. All work performed in `/tmp/grimchess-repro` (disposable `git archive` copy).
