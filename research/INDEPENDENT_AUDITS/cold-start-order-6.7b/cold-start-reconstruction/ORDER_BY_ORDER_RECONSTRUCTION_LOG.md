# Order-by-Order Reconstruction Log

**Date:** 2026-10-09
**Branch:** `reconstruction/cold-start-validation` (local), derived from `grimchess-research-archive-order-6-complete` (`3328f0c`).

**Authority ordering used:** (1) exact source snapshots and commits; (2) exact preserved patches/file artifacts; (3) verified machine-readable experimental evidence; (4) existing implementation and reproduction records; (5) documented reconstruction from remaining evidence.

**Standing rule:** no intermediate state is presented as an exact historical commit. Exact per-order intermediate patches for Orders 2–5 are admitted unavailable (`research/ORDER_PATCH_AVAILABILITY.md`); the only exact machine-applicable diff is `research/PATCHES/synthetic-vs-source/synthetic-workspace.patch` (F1 snapshot -> current synthetic tree — a full snapshot diff, not a per-order history).

Per order: source state | changes applied in reconstruction | files produced | tests/builds available | evidence linking reconstructed state to the historical record | uncertainty.

---

## Order 0 — Forensic architecture reconstruction — VERIFIED

- **Source state:** preserved forensic reports and task context; exact order text not available as an exportable file.
- **Reconstruction:** no implementation. Read `FORENSIC_MANIFEST.md`, `forensic/` reports, `docs/`. Nothing to replay.
- **Files produced by order:** `forensic/` manifests and reports (preserved).
- **Tests:** forensic instrumentation manifests describe the instrumentation; no re-execution performed.
- **Evidence link:** Order 0's findings were later re-audited in Order 6 (historical module causal audit).
- **Uncertainty:** verbatim instruction text unavailable; order reconstructed from summaries.

## Order 1 — Baseline instrumentation — EXECUTED

- **Source state:** F1 forensic branch / synthetic derivative.
- **Reconstruction:** instrumentation is non-invasive tracing only. Reconstructed state = synthetic `src/src` tree as preserved; no move-selection change was made by this order, so the reconstructed tree is the current tree.
- **Tests:** `tests/runtime_forensic_controlled_test.js` and `artifacts/runtime_forensic.jsonl` preserved (see BUILD_AND_TEST_REPRODUCTION_REPORT.md for reproduction attempt).
- **Uncertainty:** verbatim instruction text unavailable (SUMMARY ONLY).

## Order 1.5 — Reproducible build environment recovery — VERIFIED

- **Source state:** synthetic compatibility reconstruction.
- **Reconstruction:** documentation-only order. Reconstructed state = preserved reports: `BUILD_REPRODUCIBILITY_REPORT.md`, `TOOLCHAIN_LOCK.md`, `ORDER_1_5_RESULT.md`.
- **Evidence link:** declares dependency break; no lockfile repair performed.

## Order 1.6 — Dependency provenance (vendor/tar-compat) — EXECUTED

- **Result:** PROVENANCE_PARTIALLY_RECOVERED — dependency reference proven; exact historical artifact not recovered (`ORDER_1_6_RESULT.md`).
- **Reconstruction:** report-only; no artifact reconstructed (none recovered historically).
- **Key evidence:** lockfile shows `@capacitor/cli@6.2.2` consumes overridden `tar` edge; no reachable Git object contains `vendor/tar-compat`; root archive commit `e7af81000b901b163a125f01d8501851e6b3eaa5` ("archive: freeze GrimChess F1 forensic source") has no parent.
- **Uncertainty:** package contents, version, author, rationale, and original build presence remain unknown.

## Order 1.7 — Synthetic compatibility recovery — EXECUTED

- **Result:** COMPATIBILITY_CONFIRMED; HISTORICAL PROVENANCE UNRESOLVED (`ORDER_1_7_RESULT.md`).
- **Reconstruction:** the synthetic `vendor/tar-compat` wrapper in `research/SYNTHETIC_WORKSPACE/vendor/tar-compat/` is the candidate package — explicitly labelled synthetic, not historical, and kept out of the forensic baseline. Reconstructed state = preserved candidate + report; no claim of historical recovery.
- **Tests:** the order's own disposable-`/tmp` install test is preserved as a report; the wrapper exists as source files (hashed in completion manifest).
- **Uncertainty:** candidate is not the historical artifact; production build not reproduced.

## Order 1.8 — Synthetic compatibility and artifact recovery — VERIFIED

- **Source state:** synthetic workspace.
- **Reconstruction:** synthetic tree preserved as-is; provenance recorded in root build reports and manifests.
- **Uncertainty:** verbatim instruction unavailable (SUMMARY ONLY).

## Order 1.9 — B0 baseline — VERIFIED

- **Source state:** immutable baseline panel.
- **Reconstruction:** raw evidence preserved: `order19/B0_POSITION_RESULTS.jsonl`, `order19/B0_STABILITY_RECONCILIATION.jsonl`, `order19/summary.json`, B0 reports. No changes to selector or substrate.
- **Evidence link:** B0 control measurements; stability reconciliation report preserved.

## Order 1.9.1 — Evaluation-mode determination — VERIFIED

- **Reconstruction:** `order19/ORDER_1_9_1_RESULT.md`, `order19/B0_EVALUATION_MODE_REPORT.md`; `research/RAW_EVIDENCE/order191_eval_measurements.json` preserved.
- **Result:** evaluation mode documented (classical/non-NNUE interpretation bounded).

## Order 1.9.2 — Immutable candidate snapshot — VERIFIED

- **Reconstruction:** `order19/candidate_snapshots.jsonl` + `order19/RUNTIME_ELIGIBLE_PANEL.jsonl` (both hashed in the Order 6 freeze manifest and completion manifest). NOT regenerated — reuse preserved files per the experimental boundary.
- **Evidence link:** panel of 75 eligible positions underpins Orders 2–5.

## Order 2 — Minimal external selector — EXECUTED

- **Source state:** frozen candidate snapshots.
- **Reconstruction:** B1 implementation `GrimHybridSelector.ts` — SHA-256 `af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0` recomputed and matched in both `src/src/simulator/` and `research/SYNTHETIC_WORKSPACE/src/src/simulator/`. Stockfish and B1 weights preserved.
- **Files:** `order19/B1_PROTO_HYBRID_SELECTOR_REPORT.md`, `order19/B1_SUMMARY.json`, `order19/ORDER_2_ARTIFACT_MANIFEST.md`, `order19/ORDER_2_RESULT.md`.
- **Uncertainty:** exact per-order source patch unavailable; the selector source is preserved only in its final state.

## Order 2.1 — Application-source boundary — EXECUTED

- **Reconstruction:** integration source (`src/src/App.tsx`, `src/src/simulator/RuntimeDecisionBoundary.ts`) preserved in synthetic tree; traces `order19/ORDER_2_1_DECISION_TRACE.jsonl`, `ORDER_2_1_POSITION_RESULTS.jsonl`; crypto manifest records selector hash.
- **Result:** integration source and traces recorded; no Stockfish modification.

## Order 2.2 — Boundary verification / real-path gap — PARTIALLY_EXECUTED

- **Reconstruction:** `order19/ORDER_2_2_*` artifacts (panel eligibility, runtime results, runtime-path report, failure report, crypto manifest).
- **Result:** real-path gap identified; status intentionally partial.

## Order 2.3 — Live runtime path confirmation — VERIFIED

- **Reconstruction:** `order19/ORDER_2_3_DECISION_TRACE.jsonl`, `ORDER_2_3_FULL_RESULTS.jsonl`, `ORDER_2_3_SMOKE_TRACE.jsonl`, live-path report; crypto manifest records selector hash.
- **Result:** `LIVE_RUNTIME_PATH_CONFIRMED`; selected move reached application. Trace fields: selected move, applied move, after-FEN, source, snapshot identity.

## Order 3 — Behavioural characterization — VERIFIED

- **Source state:** 75 eligible immutable snapshots.
- **Reconstruction:** `order19/ORDER_3_POSITION_RESULTS.jsonl`, `ORDER_3_DETERMINISM_REPORT.json/.md`, `ORDER_3_SELECTION_DISTRIBUTION.json`, `ORDER_3_SUBSTRATE_DELTA.json`, summary.
- **Result:** 24/75 B1 interventions; deterministic; behavioural shift measured, not strength.
- **Evidence link:** determinism report records B1 implementation hash `af789a...d9cb0`.

## Order 4 — Depth-16 reference agreement — VERIFIED

- **Reconstruction:** `order19/ORDER_4_REFERENCE_RESULTS.jsonl`, `ORDER_4_REFERENCE_RUNS_RAW.jsonl`, evaluation report.
- **Result:** B0 60/75, B1 49/75 bestmove agreement vs depth-16 reference.

## Order 4.1 — Reference score delta — VERIFIED

- **Reconstruction:** `order19/ORDER_4_1_REFERENCE_SCORE_RESULTS.jsonl`, `ORDER_4_1_REFERENCE_RUNS_RAW.jsonl`, `ORDER_4_1_INPUTS.json`, score-delta summary.
- **Result:** changed positions: gain 4, loss 18, neutral 2; CP/CP mean delta −47.7619. B1 reference-unfavourable in the defined procedure.

## Order 5 — Feature ablation — VERIFIED

- **Source state:** 75 frozen snapshots; six leave-one-component-out variants.
- **Reconstruction:** variants `research/VARIANTS/B1-ABL-{CAPTURE,CASTLE,CENTRAL,CHECK,DEVELOPMENT,PROMOTION}-001.js` (+ `VARIANT_REGISTRY.json`); `order19/ORDER_5_ABLATION_RESULTS.jsonl` and `ORDER_5_ABLATION_RESULTS_RUN2.jsonl` (repeat run); reference results/summary; `research/SYNTHETIC_WORKSPACE/order19/order5_variants/*.js`.
- **Result:** capture 22, check 11, central 7, development 3, promotion 0, castle 0 changed positions; deterministic; no variant ranked as superior.
- **Uncertainty:** exact per-order ablation patch unavailable; variants preserved as final-state files.

## Order 6 — Historical module causal feasibility audit — VERIFIED

- **Source state:** Old forensic snapshot (`648d2df1ae1b75323b52ad56906b4ef487307f18`), F1 forensic snapshot (`1d09c9a0efa27c0a61f97cf345ac8c909419d5fa`), version-examination snapshot (`d3cd3d3125bc726417388cc3a4aaa120f495e172`), synthetic callers.
- **Reconstruction:** audit only — no module activation. `order19/ORDER_6_HISTORICAL_MODULE_AUDIT.md`, `order19/ORDER_6_CRYPTO_MANIFEST.txt`, `research/RAW_EVIDENCE/ORDER_6_CAUSAL_STATUS.json`, `research/RAW_EVIDENCE/ORDER_6_MODULE_DEPENDENCY_MATRIX.json`.
- **Result:** PredictionMap PARTIALLY_FEASIBLE; ParadoxEngine PARTIALLY_FEASIBLE (beginPosition only); ForceModel, MoveClassifier, ContradictionDetector, MapRevisionEngine, Oracle NOT_FEASIBLE; no historical module causally shown to control the immediate move.
- **Uncertainty:** version-examination commit id had a recorded typo in Order 6.6 text; resolved to `d3cd3d3125bc726417388cc3a4aaa120f495e172` by directory, crypto manifest, provenance record, and github record.

## Order 6.5 — Freeze archival order — EXECUTED

- **Reconstruction:** verbatim order text preserved (`research/ORDERS/ORDER_6_5.md`); archival materialisation performed in commit `99c1a18`.

## Order 6.6 — Archival limitations order — EXECUTED

- **Reconstruction:** verbatim order text preserved (`research/ORDERS/ORDER_6_6.md`); limitations documented in `research/ORDER_6_6_ARCHIVAL_LIMITATIONS.md`.

## Order 7 — PredictionMap causal selector construction — NOT_EXECUTED

- **Reconstruction:** none. Order text is a status stub (`research/ORDERS/ORDER_7_NOT_EXECUTED.md`). No files produced, no evidence, no reconstruction attempted. See `NEXT_RESEARCH_ACTION.md`.

---

## Reconstruction integrity statement

- The reconstructed tree = completion tag `3328f0c` tree, byte-identical (`git diff 3328f0c HEAD -- <tree>` empty apart from the deliverables added by this validation).
- No frozen file was modified. No intermediate historical state was invented. Every order-level "change applied" above is either the preserved final state or an explicitly documented gap.
- Machine-readable per-order evidence inventory: `SOURCE_AND_EVIDENCE_CLOSURE.tsv`.
