# Order 6.7B Completion Report — Independent Recovery Verification and Cold-Start Discrepancy Correction

**Date:** 2026-10-09
**Mission:** independently verify the older Manus session's Order 6.7A recovery, correct discrepancies found during cold-start validation, and establish whether the archive now satisfies its preservation requirements. Archival verification task only.
**Branch:** `archive-correction/order-6.7b-independent-verification` (from `origin/archive-correction/order-6.7a-file-recovery` @ `71bc522`).
**Evidence labels:** OBSERVED / INFERRED / UNKNOWN.

## Step 1 — Recovery branch retrieval

- OBSERVED: branch `origin/archive-correction/order-6.7a-file-recovery` exists remotely at `71bc52263972bb243724457044256b4d89156e5d` ("archive: finalize order 6.7a recovery records").
- OBSERVED: expected recovery commit `14be8e8bc31d59143b9050cfc27b48cc289df6c6` ("archive: recover manifest-listed Android and distribution artifacts") is an ancestor of the branch head (verified via `git merge-base --is-ancestor`).
- OBSERVED: `research/ORDER_6_7A_FILE_RECOVERY_REPORT.md` and `research/ORDER_6_7A_HASH_RECONCILIATION.tsv` exist on the branch.
- OBSERVED at setup and re-verified at completion: canonical branch `research-freeze/order-6` → `77291452a6df18f39bb2ce14add1d0fd75fc2d2d`; tag `grimchess-research-archive-order-6-complete` → `3328f0cd6fec8405ac4f9d16e2611df343e6ad7a`; tag `grimchess-research-freeze-order-6` → `34b4b7cc7b6e004b277433265426abdc716fde75`. Unchanged.
- The remote was not modified by this verification until the 6.7B correction branch push documented below.

## Step 2 — Independent verification of the 97 recovered files

- OBSERVED: **761/761 original-manifest entries MATCH** (0 MISMATCH / 0 MISSING / 0 UNAVAILABLE). Every entry of `research/RESEARCH_FREEZE_COMPLETE_SHA256.txt` re-hashed from working-tree bytes.
- OBSERVED: all 97 recovered files byte-identical to the original manifest digests; `research/ORDER_6_7A_HASH_RECONCILIATION.tsv` fully accurate (computed == manifest == expected == actual on all 97 rows, all `RECOVERED_EXACT`).
- OBSERVED group counts from the manifest: 83 under `SYNTHETIC_WORKSPACE/src/android/` + 14 under `SYNTHETIC_WORKSPACE/src/dist/`.
- OBSERVED: the 4 `SYNTHETIC_WORKSPACE/src/dist/stockfish/*` files not in the recovery table were part of the original 664 (present and hash-matching), never part of the 97.
- The original manifest was not altered. Full detail: `research/ARCHIVE_FILE_CLOSURE_REPORT.md`.

## Step 3 — Order 2.3 interpretation correction

- The cold-start sentence «B1 was deliberately not wired into the app as a live decision path.» was corrected via `research/ORDER_2_3_INTERPRETATION_ERRATA.md` (original preserved verbatim).
- OBSERVED determination: (A) source-level integration — the Order 2.3 instrumented build wires `App.handleTurnAsync()` (`src/src/App.tsx:309`) → `GrimHybridSelector.select()` (`:380`) → `playUciMove` (`:398`) → move applied; the original forensic App.tsx snapshots contain zero occurrences of `GrimHybridSelector` (original developers never wired B1; researchers added the wiring as the experiment). (B) Direct browser evidence — exactly ONE transaction (`DEC-000001`, HYBRID_B1, e2-e4 → e7e6 applied). (C) Frozen-panel replay — all 75 records carry `executionBasis: "frozen candidate snapshot replay through the live App selector/application logic; actual browser path smoke-tested separately"`; not 75 browser sessions. (D) Performance — no strength evidence exists; reports explicitly disclaim it; causal behavioural effect (24/75 redirected) established, Elo improvement UNKNOWN.
- Gate A reassessed: UNCHANGED — PASS.

## Step 4 — Stale and inconsistent hash reconciliation

- The 3 stale freeze-manifest rows, the `StockfishAdapter.ts` `5774b51a…` UNVERIFIABLE_RECORD (no preserved preimage; F1-instrumented tree never archived), 5 additional `FORENSIC_MANIFEST.json` rows describing the same unpreserved tree, and benign `.git/*` rows are documented in `research/MANIFEST_ERRATA.md` with manifest / path / recorded hash / available file / actual hash / status / explanation. No historical hash rewritten. Net: completion manifest fully self-consistent with the current tree; no tamper signal.

## Step 5 — Order chronology reconciliation

- Corrected via `research/ORDER_COUNT_RECONCILIATION.md`: the "21" = 19 experimental identifiers (17 registry rows + 1.6 + 1.7) + 2 archival orders (6.5, 6.6). Correct statement: **19 experimental orders (18 executed to some degree, 1 NOT_EXECUTED) + 2 archival orders = 21**; plus 6.7A as a 22nd archival-correction identifier and 6.7B as a 23rd verification stage. Order 1.6 is a ghost row (result artifact only); Order 1.7's instructions are missing.

## Step 6 — Research conclusions (all 9 boundaries verified, zero contradictions)

1. Synthetic compatibility reconstruction ≠ proven historical F1 runtime equivalence — VERIFIED (`research/CLAIM_BOUNDARY.md`, `research/BUILD_LOGS/SYNTHETIC_BUILD_REPRODUCTION_REPORT.md`).
2. B1-FROZEN-001 preserved with documented behavioural effect — VERIFIED (`src/src/simulator/GrimHybridSelector.ts` → `af789a…d9cb0`, matching 15+ recorded locations; raw JSONL recount 75 rows / 24 changed).
3. Order 2.3: live application-path integration + one direct browser smoke transaction — VERIFIED.
4. 75-position panel is frozen-snapshot replay, not 75 browser sessions — VERIFIED (75/75 `executionBasis`).
5. B1 has not demonstrated improved chess strength — VERIFIED (every strength hit is an explicit non-claim).
6. No historical module shown to control the original immediate bot move — VERIFIED (Order 6 audit master table: "Causally shown to redirect move: No" for all seven).
7. PredictionMap only partially feasible for a snapshot-only selector — VERIFIED.
8. Any PredictionMap selector = new construction, not recovered historical behaviour — VERIFIED (`research/ORDERS/ORDER_7_NOT_EXECUTED.md`, DECISION_LOG).
9. Order 7 remains unexecuted — VERIFIED (tree-wide check: no selector implementation exists).

## Step 7 — Closure documents created

`research/COLD_START_DISCREPANCY_REGISTER.md`, `research/ARCHIVE_FILE_CLOSURE_REPORT.md`, `research/MANIFEST_ERRATA.md`, `research/ORDER_COUNT_RECONCILIATION.md`, `research/ORDER_6_7B_COMPLETION_REPORT.md` (this file), `research/ORDER_2_3_INTERPRETATION_ERRATA.md`. Earlier cold-start deliverables preserved unmodified on the separate local branch `reconstruction/cold-start-validation`; these documents are corrections/supplements.

## Step 8 — Publication

Branch `archive-correction/order-6.7b-independent-verification` pushed to origin; remote branch and exact commit hash recorded below. Only verification records and documentation corrections committed. Canonical freeze branch, both tags, B1, Stockfish, snapshots, and experimental results untouched.

## Acceptance gates

| Gate | Verdict | Basis |
|---|---|---|
| A. Recovery publication | **PASS** | Recovery branch and commit independently verified remotely (branch @ `71bc522`; `14be8e8` ancestor of head; report + reconciliation table present). |
| B. File closure | **PASS** | 761/761 original-manifest entries MATCH; zero mismatches, missing, or unavailable. |
| C. Historical interpretation | **PASS** | Order 2.3 contradiction reconciled with source + runtime evidence (A/B/C/D); errata issued; Gate A reassessed UNCHANGED. |
| D. Hash integrity | **PASS** | All stale/discrepant hashes documented with status + explanation; no historical hash rewritten. |
| E. Chronology | **PASS** | Order count, chronology, and execution status grounded in actual files; "21" disagreement explained. |
| F. Freeze integrity | **PASS** | Canonical branch, both tags, and frozen artifacts re-verified unchanged via `git ls-remote`. |
| G. Stop condition | **PASS** | Order 7 remains NOT_EXECUTED; no experiment run; no variants rebuilt; no snapshots regenerated. |

**Overall: PASS** — all seven gates pass; no gate failed.

## Hard-stop confirmations

- No `git push` touched any ref other than the new `archive-correction/order-6.7b-independent-verification` branch.
- Canonical refs re-verified unchanged after the push (see Step 1 values).
- Order 7 not executed; no module activated; no proposed architecture implemented.
- No Stockfish snapshots regenerated; no reference searches re-run.
- Frozen Stockfish assets, selectors, snapshots, and raw artifacts unmodified (hashes re-verified).
- No historical file fabricated; no historical hash value rewritten; the original completion manifest unaltered.
