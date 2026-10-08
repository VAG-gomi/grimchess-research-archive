# GrimChess Order 1.5 — Build Artifact Manifest

## Artifact status

No new build artifact was produced in Order 1.5 because dependency installation stopped before the test/build stages.

| Artifact | Status | SHA-256 |
|---|---|---|
| Existing frozen F1 APK `artifacts/GrimChess-Current-Forensic-F1.apk` | Present; pre-existing artifact, not produced in Order 1.5 | `77f33dc3a825c02a59d65c011b52956b85d081b01008ea82c7ef1c6b34b209dc` |
| Order 1.5 web `dist/` | Not generated | N/A |
| Order 1.5 Android debug APK | Not generated | N/A |
| Order 1.5 Android release APK | Not generated | N/A |
| Order 1.5 source map bundle | Not generated | N/A |

## Preserved active engine assets

| Asset | SHA-256 |
|---|---|
| `src/public/stockfish/stockfish-nnue-16-single.js` | `e2958bb89fc6ee0faedde87284bbb7e14da2ab224f06ca1bd82e62eaca87d00b` |
| `src/public/stockfish/stockfish-nnue-16-single.wasm` | `a7acf7f20cb81d755b39b3dd42a4bdfd6e8c8d3d203d9fbdc525e40e1f68df08` |

## Input preservation

The following tracked input hashes were unchanged during Order 1.5:

- `src/package.json`: `8dea622939b15e6913efdc02bb20dffe3c6d457bd86d6745daa6bfa48633c8af`
- `src/package-lock.json`: `7c7ee7ded25b6c43159eca1f064c00392ed9935683fd3a42aafd1322974fb0e5`
- `src/pnpm-lock.yaml`: `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748`

## Build environment records

- Node: `v22.13.0`
- npm: `10.9.2`
- pnpm probe: `9.15.5`
- installed pnpm: `11.25.0` (not used as authoritative toolchain)
- Corepack: `0.30.0`, default lookup failed signature verification
- Java: `openjdk 21.0.12.1`
- Gradle wrapper: `8.2.1` downloaded successfully
- `adb`: unavailable

## Negative artifact evidence

No `src/dist`, `src/android/app/build`, `src/node_modules`, or `build-config/node_modules` artifact tree was present after the failed installation attempts. The attempts did not alter tracked dependency declarations or lockfiles.


# Order 1.7 Addendum — Disposable Candidate Artifacts

## Public package hashes

| Artifact | SHA-256 | Purpose |
|---|---|---|
| `@capacitor/cli@6.2.2` tarball | `cf44a8dc50ad1f75768865437189d7dea03c42df0e62333100609888cdecb3b6` | Published consumer source |
| `tar@6.1.11` tarball | `653b26cf8912d7ba2a0f62a2a13cdda8d670f17fc7ef798202bcc486c43c348c` | Direct compatibility comparison |
| `tar@7.5.22` tarball | `b792c2d1c7fc770910522ca1ffc29eee02ee38de4fa3a01e7832eb705879c6c6` | Frozen upstream comparison |

## Synthetic candidate hashes

These files existed only under `/tmp/grimchess-order17-candidates` and the disposable workspace; they are not recovered repository inputs.

| File | SHA-256 | Classification |
|---|---|---|
| `naive-wrapper/index.js` | `672e22fd8b9521b6c462d4810dcfbb5a62a647bfa72f219b9e34a1aa0a0b904f` | Synthetic negative control |
| `synthetic-wrapper/index.js` | `c3c317b11115a48583324840019bebecddea43cfb74c437e7efdff00201b92d7` | Synthetic compatible candidate |
| synthetic candidate `package.json` | `71e8eab07bd7d4a391c4b6bbd21cc3e7de24f86704c74e099fc12c72e422e857` | Synthetic metadata |

## Order 1.7 artifact status

The disposable installation created only temporary `node_modules` content under `/tmp/grimchess-order17-workspace`. It produced no web bundle, APK, AAB, or source-map release artifact. The committed F1 lockfile remained at SHA-256 `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748`.
