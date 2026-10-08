# GrimChess — Order 1.8 Synthetic Artifact Manifest

## Classification

| Field | Value |
|---|---|
| Baseline type | **Synthetic Compatibility Reconstruction** |
| Historical `tar-compat` | **NOT RECOVERED** |
| Synthetic `tar-compat` | **CONFIRMED COMPATIBLE FOR TESTED INTERFACE** |
| Historical F1 build | **NOT REPRODUCED** |
| Source commit | `1d09c9a0efa27c0a61f97cf345ac8c909419d5fa` |
| Node | `v22.13.0` |
| pnpm | `9.15.5` |
| Synthetic candidate index hash | `c3c317b11115a48583324840019bebecddea43cfb74c437e7efdff00201b92d7` |
| Synthetic candidate package hash | `71e8eab07bd7d4a391c4b6bbd21cc3e7de24f86704c74e099fc12c72e422e857` |

All artifacts below were produced in or from the disposable Order 1.8 workspace. None should be treated as a historical F1 artifact.

## Frozen input hashes

| Input | SHA-256 |
|---|---|
| `src/package.json` | `8dea622939b15e6913efdc02bb20dffe3c6d457bd86d6745daa6bfa48633c8af` |
| `src/package-lock.json` | `7c7ee7ded25b6c43159eca1f064c00392ed9935683fd3a42aafd1322974fb0e5` |
| `src/pnpm-lock.yaml` | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` |
| `build-config/package.json` | `8dea622939b15e6913efdc02bb20dffe3c6d457bd86d6745daa6bfa48633c8af` |
| `build-config/package-lock.json` | `7c7ee7ded25b6c43159eca1f064c00392ed9935683fd3a42aafd1322974fb0e5` |
| `build-config/pnpm-lock.yaml` | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` |
| `src/public/stockfish/stockfish-nnue-16-single.js` | `e2958bb89fc6ee0faedde87284bbb7e14da2ab224f06ca1bd82e62eaca87d00b` |
| `src/public/stockfish/stockfish-nnue-16-single.wasm` | `a7acf7f20cb81d755b39b3dd42a4bdfd6e8c8d3d203d9fbdc525e40e1f68df08` |

## Web build artifacts

Build command: `npm run build`.

| Artifact | Size (bytes) | SHA-256 | Source/map status |
|---|---:|---|---|
| `src/dist/index.html` | 674 | `51a4b6d68c0d30b9dbefec118d5b2b6acf6c603e4af384569947a99990c67b0e` | Entry HTML |
| `src/dist/assets/index-BYk5OTA2.js` | 330679 | `51e9f3fda6b698a56704f3b9aec41dd8c904c84c74a374dedcf31f3cee041ef3` | Main bundle |
| `src/dist/assets/index-BYk5OTA2.js.map` | 1057694 | `83905a27a4282ad8f24b428d174b478fb83f821eba4341ac9082cc25512be290` | Source map present |
| `src/dist/assets/web-C19qFbsr.js` | 1286 | `0a1fc20286da603ea193befec9941995d763dec6ace357e768783dcf215360f2` | Web bundle |
| `src/dist/assets/web-C19qFbsr.js.map` | 4163 | `a52e8625b5bec4ab738afeefea6478b5e20fde8704b2c436f190767c5c6d055a` | Source map present |
| `src/dist/stockfish/stockfish-nnue-16-single.js` | 25594 | `e2958bb89fc6ee0faedde87284bbb7e14da2ab224f06ca1bd82e62eaca87d00b` | Active asset; unchanged |
| `src/dist/stockfish/stockfish-nnue-16-single.wasm` | 575029 | `a7acf7f20cb81d755b39b3dd42a4bdfd6e8c8d3d203d9fbdc525e40e1f68df08` | Active asset; unchanged |
| `src/dist/stockfish/stockfish-nnue-16.js` | 41125 | `a4323fce1dd227135d2a4f00687bdb503a37f3a14f0ecc8199b37ea50fd4ab9e` | Copied repository asset |
| `src/dist/stockfish/stockfish-nnue-16.wasm` | 708419 | `6dee4e00888ec42efd1f74a8c605b600a59f5de79f7cbfdb432dff4f1e078bf5` | Copied repository asset |

## Capacitor synchronization artifacts

Command: `npm run sync`.

| Artifact | Size (bytes) | SHA-256 |
|---|---:|---|
| `src/android/capacitor.settings.gradle` | 483 | `f0ec980729226ff36e02d3f3331743c2fc5867f3f8eb86571175dc059a3ff7e3` |
| `src/android/app/capacitor.build.gradle` | 422 | `4d276243789e3a048e7a360f222572e17672dfdffa1c9e05f18529c935c51f9f` |
| `src/android/app/src/main/assets/capacitor.config.json` | 139 | `c7520d21645c1372dc0fd626c17868e0c33f040df58afc63ce9f9eb98c135386` |
| `src/android/app/src/main/assets/capacitor.plugins.json` | 116 | `ed787691c4bad8126026f181a2c5fb5c5cd50d1541d864730f6ec639f5fdce90` |

Capacitor copied the web build into `src/android/app/src/main/assets/public`; those copies are synthetic generated assets and retain the corresponding web-build content. Locked `.pnpm` paths in `capacitor.settings.gradle` reference Capacitor Android `6.2.2` and Preferences `6.0.4`.

## Runtime trace artifact

| Artifact | Path | Size (bytes) | SHA-256 |
|---|---|---:|---|
| Exported forensic trace | `/home/ubuntu/Downloads/runtime_forensic.jsonl` | 63801 | `5f6c0899627d5a55944e1821c5af0d5c23fc12c2295d3399565c87c92bed2079` |

The trace contains 154 JSONL events and records the smoke-test transaction: human `c2c4`, engine `e7e5`, applied move, and resulting `fenAfterBot`.

## Android artifact status

| Artifact | Status |
|---|---|
| Debug APK | **Not produced** — Android SDK location unavailable |
| Release APK | Not attempted; debug build was blocked first |
| AAB | Not produced |

The Gradle failure was environmental: `ANDROID_HOME` and `ANDROID_SDK_ROOT` were unset and no `android/local.properties` SDK path existed. No project configuration was changed.
