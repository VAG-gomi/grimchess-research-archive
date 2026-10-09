# Order Count Reconciliation — Order 6.7B

**Date:** 2026-10-09
**Question:** the Order 6.7 cold-start report described "21 experimental orders". What do the archived files actually contain?
**Evidence labels:** OBSERVED / INFERRED / UNKNOWN.
**Policy:** no missing order instruction is invented; reconstructed summaries are never labelled verbatim (per `research/ORDER_TEXT_PROVENANCE.md`'s own classification).

## 1. Enumerations from actual files

### 1a. `research/ORDERS/*.md` — 19 files (all OBSERVED present)

`ORDER_0.md`, `ORDER_1.md`, `ORDER_1_5.md`, `ORDER_1_8.md`, `ORDER_1_9.md`, `ORDER_1_9_1.md`, `ORDER_1_9_2.md`, `ORDER_2.md`, `ORDER_2_1.md`, `ORDER_2_2.md`, `ORDER_2_3.md`, `ORDER_3.md`, `ORDER_4.md`, `ORDER_4_1.md`, `ORDER_5.md`, `ORDER_6.md`, `ORDER_6_5.md`, `ORDER_6_6.md`, `ORDER_7_NOT_EXECUTED.md`.

- Orders 0–6 (except 6.5/6.6): provenance-pointer template ("not a claim of verbatim preservation"); no status field in the file itself.
- `ORDER_6_5.md`: VERBATIM text; "FREEZE ORDER. This is NOT an experiment."
- `ORDER_6_6.md`: VERBATIM text; "FINAL ARCHIVAL ORDER. NO EXPERIMENT."
- `ORDER_7_NOT_EXECUTED.md`: "**STATUS: NOT EXECUTED.**"
- ABSENT: `ORDER_1_6.md` and `ORDER_1_7.md` — instruction texts missing for 1.6 and 1.7 (OBSERVED).

### 1b. `research/EXPERIMENT_REGISTRY.md` — 17 rows

| ID | Status |
|---|---|
| ORDER_0 | VERIFIED |
| ORDER_1 | EXECUTED |
| ORDER_1_5 | VERIFIED |
| ORDER_1_8 | VERIFIED |
| ORDER_1_9 | VERIFIED |
| ORDER_1_9_1 | VERIFIED |
| ORDER_1_9_2 | VERIFIED |
| ORDER_2 | EXECUTED |
| ORDER_2_1 | EXECUTED |
| ORDER_2_2 | PARTIALLY_EXECUTED |
| ORDER_2_3 | VERIFIED |
| ORDER_3 | VERIFIED |
| ORDER_4 | VERIFIED |
| ORDER_4_1 | VERIFIED |
| ORDER_5 | VERIFIED |
| ORDER_6 | VERIFIED |
| ORDER_7_NOT_EXECUTED | NOT_EXECUTED |

Counts: VERIFIED 12, EXECUTED 3, PARTIALLY_EXECUTED 1, NOT_EXECUTED 1. No registry row for 1.6, 1.7, 6.5, 6.6, or 6.7A (OBSERVED).

### 1c. `research/RESEARCH_TIMELINE.md`

Names in sequence: Order 0 → Order 1 → "Orders 1.5–1.8" (group label; 1.6/1.7 not named individually) → Order 1.9 → 1.9.1 → 1.9.2 → 2 → 2.1 → 2.2 → 2.3 → 3 → 4 → 4.1 → 5 → 6 → CURRENT FREEZE. Archival orders 6.5/6.6 and Order 7 are not in the experimental chain (OBSERVED).

### 1d. `research/ORDER_TEXT_PROVENANCE.md` — 20 rows

- SUMMARY ONLY (verbatim: "No entry classified as SUMMARY ONLY is claimed to be the verbatim historical instruction."): 0, 1, 1.5, 1.7, 1.8, 1.9, 1.9.1, 1.9.2, 2, 2.1, 2.2, 2.3, 3, 4, 4.1, 5, 6, 7 NOT EXECUTED.
- VERBATIM: 6.5, 6.6.
- **Order 1.6: NO ROW — absent entirely** (OBSERVED).

### 1e. Result evidence per order (OBSERVED)

- Order 0 → `FORENSIC_MANIFEST.md`, `forensic/`, `docs/`
- Order 1 → `ORDER_1_TEST_RESULTS.md` (environment-blocked: npm/pnpm install FAILs, APK build NOT RUN)
- Order 1.5 → `ORDER_1_5_RESULT.md`
- **Order 1.6 → `ORDER_1_6_RESULT.md`** (result: PROVENANCE_PARTIALLY_RECOVERED)
- **Order 1.7 → `ORDER_1_7_RESULT.md`** (result: COMPATIBILITY_CONFIRMED; HISTORICAL PROVENANCE UNRESOLVED)
- Order 1.8 → `ORDER_1_8_RESULT.md`
- Orders 1.9/1.9.1/1.9.2 → `order19/ORDER_1_9*_RESULT.md` + B0 artifacts
- Orders 2/2.1/2.2/2.3 → `order19/ORDER_2*_RESULT.md`, `ORDER_2_1_*`, `ORDER_2_2_*`, `ORDER_2_3_*`
- Orders 3/4/4.1/5 → `order19/ORDER_3_*`, `ORDER_4_*`, `ORDER_4_1_*`, `ORDER_5_*`
- Order 6 → `order19/ORDER_6_*`
- Per-order patches for Orders 2–5: explicitly unavailable (`research/ORDER_PATCH_AVAILABILITY.md`); only the full baseline→synthetic diff `research/PATCHES/synthetic-vs-source/synthetic-workspace.patch` exists.

## 2. Categorized chronology

| Order | Category | Status | Result evidence |
|---|---|---|---|
| 0 — Forensic architecture reconstruction | Experimental (forensic) | VERIFIED (registry) | forensic reports |
| 1 — Baseline instrumentation | Experimental | EXECUTED (registry) | `ORDER_1_TEST_RESULTS.md` (env-blocked items) |
| 1.5 — Reproducible build env recovery | Experimental (suborder) | VERIFIED | `ORDER_1_5_RESULT.md` |
| 1.6 — tar-compat provenance recovery | Experimental (suborder) | Executed, partial — registry/provenance/ORDERS silent; result says PROVENANCE_PARTIALLY_RECOVERED | `ORDER_1_6_RESULT.md` |
| 1.7 — Synthetic compatibility confirmation | Experimental (suborder) | Executed — registry/ORDERS silent; provenance SUMMARY ONLY; result COMPATIBILITY_CONFIRMED; HISTORICAL PROVENANCE UNRESOLVED | `ORDER_1_7_RESULT.md` |
| 1.8 — Synthetic compatibility & artifact recovery | Experimental (suborder) | VERIFIED | `ORDER_1_8_RESULT.md` |
| 1.9 / 1.9.1 / 1.9.2 — B0 baseline, evaluation-mode, immutable candidate snapshot | Experimental (suborders) | VERIFIED ×3 | `order19/ORDER_1_9*_RESULT.md` |
| 2 — Minimal external selector | Experimental | EXECUTED | `order19/ORDER_2_RESULT.md` |
| 2.1 — Application-source boundary | Experimental (suborder / verification stage) | EXECUTED | `order19/ORDER_2_1_*` |
| 2.2 — Boundary verification / real-path gap | Experimental (suborder / verification stage) | PARTIALLY_EXECUTED ("Status intentionally partial") | `order19/ORDER_2_2_*` |
| 2.3 — Live runtime path confirmation | Experimental (suborder / verification stage) | VERIFIED | `order19/ORDER_2_3_*` |
| 3 — Behavioural characterization | Experimental | VERIFIED | `order19/ORDER_3_*` (24/75 interventions) |
| 4 — Depth-16 reference agreement | Experimental (verification stage) | VERIFIED | `order19/ORDER_4_*` |
| 4.1 — Reference score delta | Experimental (suborder / verification stage) | VERIFIED | `order19/ORDER_4_1_*` |
| 5 — Feature ablation | Experimental | VERIFIED | `order19/ORDER_5_*` (6 variants) |
| 6 — Historical module causal feasibility audit | Experimental (verification stage / audit) | VERIFIED | `order19/ORDER_6_*` (PredictionMap PARTIALLY_FEASIBLE) |
| 6.5 — Research freeze & GitHub archive bootstrap | **Archival — NOT an experiment (own text)** | Executed as archival work (VERBATIM preserved) | Created the `research/` corpus |
| 6.6 — Complete research materialisation & GitHub preservation | **Archival — "FINAL ARCHIVAL ORDER. NO EXPERIMENT."** | Executed as archival work (VERBATIM preserved) | Materialised archive; freeze tag `34b4b7c`; completion tag `3328f0c` |
| 6.7A — File recovery (97 missing files restored byte-for-byte) | **Archival correction — "Archival recovery only. No experiment was run"** | Executed | `research/ORDER_6_7A_FILE_RECOVERY_REPORT.md`; branch `archive-correction/order-6.7a-file-recovery`, commit `14be8e8` |
| 6.7B — Independent recovery verification (this task) | Verification stage (audit of the archive itself) | In progress | this document set |
| 7 — PredictionMap causal selector construction | **Proposed, NOT EXECUTED** (hard stop) | NOT_EXECUTED | `research/ORDERS/ORDER_7_NOT_EXECUTED.md` marker only |

Environment-blocked items (OBSERVED): Order 1 — APK build NOT RUN (no SDK), npm/pnpm install failures pre-test; Order 6.6 preserved "Android build blocked by missing Android SDK".

## 3. Reconciled count (counting rule stated)

**Rule:** count every distinct order identifier appearing anywhere in the archival record, reported in three buckets: (A) experimental orders incl. suborders, with Order 7 as proposed-but-unexecuted; (B) archival orders (6.5, 6.6, 6.7A — each declares itself not an experiment); (C) verification stage 6.7B, excluded from the historical tally.

**Result:** (A) **19 experimental entries** — 18 executed to some degree (1.6 partial, 2.2 partial, 1.7 provenance-unresolved) + 1 NOT_EXECUTED (Order 7); (B) **3 archival orders**; (C) 6.7B excluded. **Total order-like identifiers in the record: 22** (23 counting this verification).

## 4. Source of the disagreement with "21"

The cold-start "21" (13 VERIFIED / 5 EXECUTED / 2 PARTIALLY_EXECUTED / 1 NOT_EXECUTED) is exactly explained by OBSERVED arithmetic: 17 registry rows (12/3/1/1) + Order 1.6 counted PARTIAL (its result file states PROVENANCE_PARTIALLY_RECOVERED) + Order 1.7 counted VERIFIED (its result states COMPATIBILITY_CONFIRMED) + archival orders 6.5 and 6.6 counted EXECUTED (each is VERBATIM-preserved work actually performed). 12+1=13; 3+2=5; 1+1=2; 1 — total 21. The label "experimental orders" was therefore inaccurate on the archive's own terms:

1. **6.5 and 6.6 are not experiments** (each order's own text says so).
2. **Order 1.6 is a ghost row**: result artifact exists, but no registry row, no provenance row, no ORDERS/ file — skipped even by Order 6.6 §14's own enumeration of preserved order instructions.
3. **Order 1.7's instructions are missing** (`research/ORDERS/ORDER_1_7.md` absent); counted via its result file and SUMMARY ONLY provenance row.
4. The "21" predates 6.7A, which adds a 22nd order-like identifier.
5. Suborders are counted separately in both figures; counting only top-level experiments (0–7) the figure would be 8 proposed / 7 executed.

**Corrected statement:** 19 experimental orders (18 executed to some degree, 1 not executed) + 2 archival orders = 21 identifiers at cold-start time — not "21 experimental orders".
