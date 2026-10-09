# Archive File Closure Report — Order 6.7B

**Date:** 2026-10-09
**Authority:** `research/RESEARCH_FREEZE_COMPLETE_SHA256.txt` (761 entries; format `<sha256>  <path>`, double-space separator, 761 unique paths relative to `research/`).
**Method:** every entry re-hashed from working-tree bytes (Python hashlib SHA-256); the 97 recovered entries additionally cross-checked against `research/ORDER_6_7A_HASH_RECONCILIATION.tsv` on all four comparisons (computed vs manifest vs table-expected vs table-actual). Nothing was modified.
**Evidence labels:** OBSERVED / INFERRED / UNKNOWN.

## Reconciliation result

| Classification | Count |
|---|---|
| MATCH (recomputed hash == manifest digest) | **761** |
| MISMATCH (file exists, hash differs) | 0 |
| MISSING (file absent) | 0 |
| UNAVAILABLE (present but unreadable) | 0 |

**761/761 CONFIRMED.** All 664 previously-matching entries were re-hashed in this run and still match; all 97 recovered files match the original manifest digests byte-for-byte.

## The 97 recovered entries

- OBSERVED: 97/97 rows in `research/ORDER_6_7A_HASH_RECONCILIATION.tsv` have status `RECOVERED_EXACT`; computed digest == manifest digest == table `expected_sha256` == table `actual_sha256` for every row. Zero failures.
- OBSERVED group counts computed from the manifest (not from any report): **83 under `SYNTHETIC_WORKSPACE/src/android/`** (Android/Capacitor project inputs, Gradle caches) **+ 14 under `SYNTHETIC_WORKSPACE/src/dist/`** (distribution bundles: `index.html`, `assets/`, `order4/`, `order4_1/`, `order5_ref/` harness bundles). Zero rows outside those two prefixes.
- Per-row detail (97 records: path, exists, computed, manifest, table-expected, table-actual, all_match): preserved with the verification working papers for this order.

## The 4 dist/stockfish files not in the recovery set

- OBSERVED: the manifest contains 18 entries under `SYNTHETIC_WORKSPACE/src/dist/`; 14 were recovered in 6.7A. The remaining 4 — `SYNTHETIC_WORKSPACE/src/dist/stockfish/stockfish-nnue-16.js`, `stockfish-nnue-16-single.js`, `stockfish-nnue-16.wasm`, `stockfish-nnue-16-single.wasm` — exist in the working tree and hash-match the manifest. INFERRED: they were part of the original 664 present entries, never part of the 97-recovery set.

## Scope boundary

This closure covers the original completion-manifest scope only. Archival gaps outside that scope, as previously documented, remain: verbatim order instruction texts (except 6.5/6.6), per-order intermediate patches for Orders 2–5, Manus internal transcripts, standalone build/test logs, and the browser-session bundle. Those are classified UNAVAILABLE (explicitly admitted in `research/ORDER_6_6_ARCHIVAL_LIMITATIONS.md`) and are unaffected by this closure.

## Gate B implication

Mission Gate B requires: all 761 original manifest entries match, or every remaining mismatch/missing/unavailable item explicitly listed. **All 761 match; the gate's first condition is satisfied with zero exceptions.**
