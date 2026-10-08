# GrimChess — Order 1.9 Artifact Manifest

## Environment

- **Label:** `SYNTHETIC COMPATIBILITY RECONSTRUCTION`
- **Source commit:** `1d09c9a0efa27c0a61f97cf345ac8c909419d5fa`
- **Node:** `v22.13.0`
- **pnpm:** `9.15.5`
- **Runtime:** Sandbox Chromium web worker
- **Panel:** 90 positions from the unchanged `CHALLENGE_POSITIONS` suite
- **Panel SHA-256:** `2b125fae5674146f2ae3d8b0ff7dd3d43932c9525c2b5f5693f77a69ba65bac3`

## Protected inputs

| Artifact | SHA-256 |
|---|---|
| `src/package.json` | `8dea622939b15e6913efdc02bb20dffe3c6d457bd86d6745daa6bfa48633c8af` |
| `src/package-lock.json` | `7c7ee7ded25b6c43159eca1f064c00392ed9935683fd3a42aafd1322974fb0e5` |
| `src/pnpm-lock.yaml` | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` |
| `stockfish-nnue-16-single.js` | `e2958bb89fc6ee0faedde87284bbb7e14da2ab224f06ca1bd82e62eaca87d00b` |
| `stockfish-nnue-16-single.wasm` | `a7acf7f20cb81d755b39b3dd42a4bdfd6e8c8d3d203d9fbdc525e40e1f68df08` |
| `vendor/tar-compat/index.js` | `c3c317b11115a48583324840019bebecddea43cfb74c437e7efdff00201b92d7` |
| `vendor/tar-compat/package.json` | `71e8eab07bd7d4a391c4b6bbd21cc3e7de24f86704c74e099fc12c72e422e857` |

## Order 1.9 outputs

| File | SHA-256 | Description |
|---|---|---|
| `B0_F1_BASELINE_REPORT.md` | `b4b420ca9d1322f0c2829f343b738418f790d3e1025ca0dab8ea2672236360b8` | Existing MultiPV 1 baseline |
| `B0_EXP_CANDIDATE_BASELINE.md` | `f3aad7b4071642e3b9bae3b5ed9d1f03df2280b84b8b91757d75e83ce1932abb` | MultiPV 3 candidate contract |
| `B0_DETERMINISM_REPORT.md` | `e88d07b9ea0a5708cac3ada357635b2ece6d3b3eaa1846aa1012ea8f691a0b16` | Three-run stability results |
| `B0_POSITION_RESULTS.jsonl` | `46f827a88968838c1655a8f6959d8319ff2d2e9d041eba7b706cb8c0a25c1ae9` | 540 validated per-decision records |
| `ORDER_1_9_RESULT.md` | `738b2abf9e7751ff9e1bd71cc05f59b1386d4eb783febc9472dda2144757aa0f` | Formal order result and gate |
| `order19_raw_measurements.json` | `160a7bfba3f01c00eb8b0196e98d4f8c544511ccbd3467cc055721e63971f7e8` | Raw UCI outputs and 540 measurements |
| `stability.json` | `cd4ca67dd81ea655d3b4bb151e2c87f3f6a193074260fb95f121776c86379f30` | Per-position repeated-run comparison |
| `summary.json` | `1543bd90571610e09d80393ec18d2c234cc607fb36ba2e08a64355171ea1a9ed` | Machine-readable aggregate summary |

## Measured headline

- B0-F1: 270 decisions, 270 legal/applied, move identity stable for 70/90 positions.
- B0-EXP: 270 decisions, 270 legal/applied, `candidate[0] == bestmove` for 270/270, move identity stable for 67/90 positions.
- Candidate ordering stable for 90/90 positions in both modes.
- Parser states: 510 `NORMAL MULTIPV`, 30 `MATE SCORE`; no bestmove-only or empty-candidate state occurred in this panel.
- No external architecture influenced selection.
- No Elo, accuracy, or strength claim was made.
