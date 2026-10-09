# Cold-Start Research Reconstruction — GrimChess Proto-Hybrid Archive

**Date:** 2026-10-09
**Reconstruction branch:** `reconstruction/cold-start-validation` (local only), derived from completion tag `grimchess-research-archive-order-6-complete` (`3328f0c`)
**Method:** repository-only; no conversation history consulted. Evidence labels: OBSERVED (directly read), INFERRED (from preserved evidence, cited), UNKNOWN.

## 1. What the project is

A frozen research archive of the GrimChess "proto-hybrid" chess experiment. The research hypothesis (OBSERVED, `research/MASTER_RESEARCH_STATE.md`): *external architectures surrounding a fixed capable substrate may produce measurable behavioural changes without modifying base-model parameters* — explicitly a hypothesis, not a claim of superior intelligence.

The computational demonstration (OBSERVED): a fixed Stockfish substrate, an immutable candidate boundary (frozen candidate snapshots), an external selector (B1-FROZEN-001, `GrimHybridSelector.ts`), and an actual App decision path in which the external selector redirected the applied move. This is a causal demonstration of **move-selection redirection**, not improved chess strength.

## 2. Entry points and source-of-truth hierarchy

The archive declares its own hierarchy (`research/SOURCE_OF_TRUTH.md`, OBSERVED):
1. Actual source files and repository commits
2. Raw machine-readable experimental evidence
3. Cryptographic manifests
4. Build, test, and runtime records
5. Analytical reports
6. Research summaries
7. Conversation memory

This validation honored that hierarchy: report claims were checked against source files, raw JSON/JSONL evidence, and hashes.

## 3. Chronological reconstruction (summary)

Full per-order detail: `ORDER_CHRONOLOGY.tsv`. Reconstruction log with per-order source states: `ORDER_BY_ORDER_RECONSTRUCTION_LOG.md`.

| Order | Objective | Status | Key result (evidence) |
|---|---|---|---|
| 0 | Forensic architecture reconstruction | VERIFIED | Decision boundary was Stockfish-driven; historical modules were analysis/state paths (`FORENSIC_MANIFEST.md`, `forensic/`) |
| 1 | Baseline instrumentation | EXECUTED | Decision chain instrumented, non-invasive |
| 1.5 | Reproducible build environment recovery | VERIFIED | Dependency break and synthetic tar-compat documented |
| 1.6 | Dependency provenance (`vendor/tar-compat`) | PARTIALLY_EXECUTED | PROVENANCE_PARTIALLY_RECOVERED: dependency reference proven; exact historical artifact not recovered (`ORDER_1_6_RESULT.md`) |
| 1.7 | Synthetic compatibility recovery for the missing vendor package | EXECUTED | COMPATIBILITY_CONFIRMED; HISTORICAL PROVENANCE UNRESOLVED: synthetic wrapper satisfies frozen lock in disposable `/tmp` copy; not the historical artifact (`ORDER_1_7_RESULT.md`) |
| 1.8 | Synthetic compatibility and artifact recovery | VERIFIED | Synthetic build artifacts and provenance recorded |
| 1.9 | B0 baseline | VERIFIED | B0 measurements and stability records (`order19/B0_*`) |
| 1.9.1 | Evaluation-mode determination | VERIFIED | Evaluation mode documented (classical/non-NNUE interpretation bounded) |
| 1.9.2 | Immutable candidate snapshot | VERIFIED | `candidate_snapshots.jsonl` + `RUNTIME_ELIGIBLE_PANEL.jsonl` frozen |
| 2 | Minimal external selector | EXECUTED | B1 selector implemented outside substrate |
| 2.1 | Application-source boundary | EXECUTED | Integration source and traces recorded |
| 2.2 | Boundary verification / real-path gap | PARTIALLY_EXECUTED | Real-path gap identified (status intentionally partial) |
| 2.3 | Live runtime path confirmation | VERIFIED (bounded) | `LIVE_RUNTIME_PATH_CONFIRMED`: selected move reached application. Caveat: direct live-browser evidence is n=1 (`ORDER_2_3_SMOKE_TRACE.jsonl`, 15 lines); the 75/75 selected==applied rows are frozen-snapshot replay through live App selector/application logic (`executionBasis` field), not 75 browser sessions |
| 3 | Behavioural characterization | VERIFIED | 24/75 B1 interventions; deterministic |
| 4 | Depth-16 reference agreement | VERIFIED | B0 60/75, B1 49/75 agreement |
| 4.1 | Reference score delta | VERIFIED | Changed positions: gain 4, loss 18, neutral 2; mean CP/CP −47.7619 |
| 5 | Feature ablation | VERIFIED | Capture 22, check 11, central 7, development 3, promotion 0, castle 0; deterministic; no variant ranked superior |
| 6 | Historical module causal feasibility audit | VERIFIED | PredictionMap PARTIALLY_FEASIBLE; all others NOT_FEASIBLE; no module shown to control the immediate move |
| 6.5 | Freeze archival order | EXECUTED | Archive materialisation (verbatim order text preserved) |
| 6.6 | Archival limitations order | EXECUTED | Admitted gaps documented (verbatim order text preserved) |
| 7 | PredictionMap causal selector construction | **NOT_EXECUTED** | Next proposed experiment only |

## 4. How the archive was built (commit sequence)

OBSERVED from `git log --all`:

1. `34b4b7c` (2026-10-08 16:42 UTC) "research: freeze after order 6 and archive proto-hybrid state" — 264 tracked files; reports, docs, manifests, order texts. Tag: `grimchess-research-freeze-order-6`.
2. `99c1a18` (2026-10-08 18:20 UTC) "research: materialize order 6 source and evidence archive" — +633 files (357,491 insertions); adds `SOURCE_SNAPSHOTS/` (3 historical source trees), `SYNTHETIC_WORKSPACE/` (synthetic copy), `RAW_EVIDENCE/`, `VARIANTS/`, `RUNTIME_PROOF/`, `PATCHES/`, order19 evidence. Total 894 files.
3. `3328f0c` (2026-10-08 18:21 UTC) "research: complete github archive publication metadata" — completion manifest corrections + github record. Tag: `grimchess-research-archive-order-6-complete`.
4. `3b8b980`, `df78df7`, `7729145` (remote branch tip; metadata-only; verification date 2026-10-09) — "Publication status: complete; remote branch and both tags independently verified". Read-only inspection of `origin/research-freeze/order-6` confirms these touch only metadata files; the freeze and completion tags remain immutable at `34b4b7c` and `3328f0c`. The local checkout HEAD (`3328f0c`) therefore carries the older "FINAL COMPLETION TAG PENDING" report text — superseded by the remote metadata, not evidence of incompleteness.

Note the verification boundary: the **freeze tag does not contain the source snapshots** (0 files under `research/SOURCE_SNAPSHOTS/` at `34b4b7c`); the full evidence archive exists only from the materialisation commit onward. Validation must therefore be performed against the completion tag, not the freeze tag alone.

## 5. What was verified directly (OBSERVED)

- **Branch/tag/commit integrity:** `research-freeze/order-6` -> `7729145`; tags resolve to `34b4b7c` and `3328f0c` exactly as recorded in `research/RESEARCH_FREEZE_GITHUB_RECORD.md`. Remote refs confirmed read-only via `git ls-remote`; no remote writes were made.
- **B1 frozen identity:** `GrimHybridSelector.ts` SHA-256 `af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0` recomputed independently and matched in both `src/src/simulator/` and `research/SYNTHETIC_WORKSPACE/src/src/simulator/`; the same hash is recorded in Order 2/2.1/2.2 crypto manifests, the Order 2 artifact manifest, the Order 3 determinism report JSON, and selection-distribution JSON.
- **Completion manifest:** 761 entries; 664 files recomputed byte-identical (0 mismatches); 97 listed files absent from the git-cloned tree (see §6).
- **Parent-manifest chain:** `RESEARCH_FREEZE_COMPLETE_PARENT_SHA256.txt` records `b394dd7276b42875a3587b76be38d63687327139104a42862b2aec104e956f84` for the completion manifest — recomputed SHA-256 of the file matches exactly.
- **Raw evidence presence:** `research/RAW_EVIDENCE/` contains JSONL panels, snapshots, decision traces, and result files for Orders 1.9–5; Order 6 audit artifacts (`ORDER_6_CAUSAL_STATUS.json`, `ORDER_6_MODULE_DEPENDENCY_MATRIX.json`) present.
- **Claim-boundary discipline honored by the archive itself:** `research/CLAIM_BOUNDARY.md` separates VERIFIED (B1 external, immutable candidates, no additional search, deterministic redirection, live-path reach, move application) from OBSERVED (rates/deltas) from NOT ESTABLISHED (Elo, strength, AGI, biological equivalence, game-level performance). The archive's non-claims are explicit.

## 6. What was found missing or inconsistent

1. **97/761 completion-manifest files absent from the git clone** — `SYNTHETIC_WORKSPACE/src/android/` (83) and `SYNTHETIC_WORKSPACE/src/dist/` (14) excluded by `.gitignore` after manifest generation. Hashes recorded but unrecoverable from the archive. See `UNRESOLVED_ARCHIVAL_GAPS.md` §B.7.
2. **Version-examination commit typo conflict** — order text and limitations doc contain corrupted variants (`...4173cc...`, `...4173cc4a...`); the archived directory, crypto manifest, provenance record, and github record all agree on `d3cd3d3125bc726417388cc3a4aaa120f495e172`. Resolved against actual evidence.
3. **No per-order intermediate patches for Orders 2–5** — explicitly admitted (`ORDER_PATCH_AVAILABILITY.md`); only a whole-tree `synthetic-vs-source` diff exists. Order-level source changes cannot be replayed exactly.
4. **Order instruction texts are summaries, not verbatim** for all orders except 6.5/6.6 (`ORDER_TEXT_PROVENANCE.md`); Order 1.6 has no provenance-table row at all.
5. **Manus internal transcripts and standalone build/test logs** — admitted missing.
6. **Completion report stale**: says "FINAL COMPLETION TAG PENDING" though the tag now exists.

## 7. Reconstruction approach (Phase 5)

The reconstruction branch `reconstruction/cold-start-validation` is derived from the completion tag `3328f0c` (895 tracked files) plus the 10 validation deliverables. No historical state was fabricated:

- The final frozen project is recovered **exactly**: the reconstruction branch's inherited tree is byte-identical to the completion tag (verified by `git diff` — empty).
- Order-by-order intermediate states: exact per-order patches do not exist in the archive, so intermediate reconstruction is **documented as partial**, not invented. The `ORDER_BY_ORDER_RECONSTRUCTION_LOG.md` records, per order, the source state, preserved changes, produced files, available tests, and evidence links, with uncertainty stated explicitly.
- No Stockfish candidate snapshots were regenerated; no reference searches were re-run; frozen assets, selectors, snapshots, and raw artifacts are untouched.

## 8. Acceptance gates

| Gate | Verdict | One-line justification |
|---|---|---|
| A: Cold-start comprehension | **PASS** | Chronology, purpose, results, limitations, and dependencies reconstructed from repository evidence alone; next action identified with prerequisites. |
| B: Evidence traceability | **PASS WITH LIMITATIONS** | Major conclusions trace to source, raw evidence, and hashes; but all order texts except 6.5/6.6 are reconstructed summaries, per-order intermediate patches are absent, and 97 manifest-listed files are unrecoverable from the clone. |
| C: File completeness | **FAIL** | 97 manifest-listed files absent; verbatim order instructions absent (except 6.5/6.6); per-order intermediate patches absent; internal transcripts and standalone build logs absent. All identified, none hidden. |
| D: Project reconstruction | **PASS** | Final frozen project recovered exactly (byte-identical to completion tag); order-by-order history is partial-by-record, documented as such, with no fabricated intermediates. |
| E: Reproducibility | **PASS WITH LIMITATIONS** | Completion manifest 664/761 hashes verified with 0 mismatches; reproduced in disposable `/tmp` copies: `pnpm install --frozen-lockfile` PASS (lockfile unchanged), `npm test` 38/38 PASS, `npm run build` PASS, decision-boundary harness PASS (byte-identical output), `npm run sync` PASS after `cap add android`. Blocked: Android APK build (no Java/SDK — precise blocker, no substitute attempted). Controlled runtime test fails as-archived on hardcoded `/home/ubuntu` paths; its logic reproduces the 4 recorded JSONL lines when that block is stubbed. See `BUILD_AND_TEST_REPRODUCTION_REPORT.md`. |
| F: Chronological continuation | **PASS** | Next proposed action (Order 7, NOT_EXECUTED) identified from six independent archive sources, with four unresolved prerequisites named. |

No single overall PASS is issued: Gate C fails.

## 9. Hard stops — confirmations

- No `git push` or remote-writing command was executed; remote refs verified untouched (`git ls-remote` output compared: `research-freeze/order-6` -> `7729145`, tags unchanged).
- Freeze branch, freeze tag, completion tag, and all historical commits unmodified (verified: `git status` clean on historical refs; work confined to local branch `reconstruction/cold-start-validation`).
- Order 7 NOT executed; no PredictionMap construction, no module activation, no proposed architecture implemented.
- No Stockfish candidate snapshots regenerated; no historical reference searches re-run.
- Frozen Stockfish assets, selector implementations, historical snapshots, and raw artifacts unmodified.
- Builds/tests ran only in disposable `/tmp` copies; frozen inputs never modified to make them pass.
- No historical file fabricated; reconstructed artifacts separately identified with provenance.

## 10. Deliverable index

All at repository root on branch `reconstruction/cold-start-validation`:

1. `COLD_START_RESEARCH_RECONSTRUCTION.md` (this file)
2. `ORDER_CHRONOLOGY.tsv`
3. `SOURCE_AND_EVIDENCE_CLOSURE.tsv`
4. `CLAIM_TO_PROOF_MAP.md`
5. `RECONSTRUCTION_FILE_MANIFEST.tsv`
6. `RECONSTRUCTION_HASH_VERIFICATION.tsv`
7. `ORDER_BY_ORDER_RECONSTRUCTION_LOG.md`
8. `BUILD_AND_TEST_REPRODUCTION_REPORT.md`
9. `UNRESOLVED_ARCHIVAL_GAPS.md`
10. `NEXT_RESEARCH_ACTION.md`
