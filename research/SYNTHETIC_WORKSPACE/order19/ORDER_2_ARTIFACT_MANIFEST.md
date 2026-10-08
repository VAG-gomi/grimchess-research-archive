# GrimChess — Order 2 Cryptographic Artifact Manifest

## Frozen source and environment

| Artifact | SHA-256 / value |
|---|---|
| Frozen forensic source commit | `1d09c9a0efa27c0a61f97cf345ac8c909419d5fa` |
| Experimental workspace | `/home/ubuntu/grimchess-order18-synthetic` (disposable synthetic copy; no independent Git commit) |
| `GrimHybridSelector.ts` | `af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0` |
| Stockfish single JS | `e2958bb89fc6ee0faedde87284bbb7e14da2ab224f06ca1bd82e62eaca87d00b` |
| Stockfish single WASM | `a7acf7f20cb81d755b39b3dd42a4bdfd6e8c8d3d203d9fbdc525e40e1f68df08` |
| `package.json` | `8dea622939b15e6913efdc02bb20dffe3c6d457bd86d6745daa6bfa48633c8af` |
| `package-lock.json` | `7c7ee7ded25b6c43159eca1f064c00392ed9935683fd3a42aafd1322974fb0e5` |
| `pnpm-lock.yaml` | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` |
| Existing 90-position panel `positions.json` | `2b125fae5674146f2ae3d8b0ff7dd3d43932c9525c2b5f5693f77a69ba65bac3` |
| Frozen candidate snapshots `candidate_snapshots.jsonl` | `a0742f07a01d1d3008beee093a33daa7637ee374ebc03403d6e4f416c80c08ee` |
| B1 position results | `19df06f6e149c156af71f3369fff500390ce62a63b8e29b2f722c5676cc33fd9` |
| B1 selection audit | `1d51db333ecd9e756cbea61f6cbd38eeeaae1f0b9a7d8d3d79185b0bebfc5810` |
| B1 summary | `d8f7dd3972ad456f9a172ac26db533346037600c334994e7a4999db9307a8d7c` |

## Input preservation

No Stockfish JS/WASM file, NNUE asset, engine option, search depth, MultiPV setting, package dependency, lockfile, candidate parser, or candidate snapshot was modified.

## Output records

- `B1_POSITION_RESULTS.jsonl`: complete per-position B0/B1 selections, external scores, ranking, timing, and invariants.
- `B1_SELECTION_AUDIT.jsonl`: snapshot/candidate hashes, access boundary, search count, and deterministic controls.
- `B1_FAILURE_REPORT.md`: panel failures and negative-control failure behavior.
