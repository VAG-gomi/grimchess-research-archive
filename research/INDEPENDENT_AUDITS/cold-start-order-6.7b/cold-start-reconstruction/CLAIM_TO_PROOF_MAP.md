# GrimChess Research Archive — Claim-to-Evidence Map (Phase 3, raw)

**Repo:** `/home/hatch/workspace/grimchess-coldstart/repo`
**Read-only validation; nothing executed, nothing modified.**
**Verification mode:** independent re-check of key numbers against raw JSON/JSONL; SHA-256 recomputation of B1 selector and Stockfish assets; source-chain inspection.
**Labels:** OBSERVED = directly found in evidence this session; INFERRED = reasoned from evidence; UNKNOWN = could not verify.

**Evidence-strength scale (mission discipline):**
- **IMPLEMENTATION** — code/module exists in source; not shown executed.
- **EXECUTION** — ran in a recorded run; not shown to influence a move.
- **CAUSAL** — runtime evidence shows the output changed move selection.
- **PERFORMANCE** — measured metric improvement shown (none claimed in archive).
- **UNSUPPORTED** — no evidence found.
- Flag **SUMMARY-ONLY** where the only support is a report with no raw artifact found.

**Source-of-truth hierarchy used:** source files/commits > raw JSON/JSONL evidence > crypto manifests > build/test records > analytical reports > summaries (per `research/SOURCE_OF_TRUTH.md`).

---

## A. Engine/substrate claims

### A1. "Frozen Stockfish assets were not modified" (CLAIM_BOUNDARY: VERIFIED)
- **Claim:** Stockfish JS/WASM substrate unchanged across Orders 2–6.
- **Source code:** not source code per se; binary asset files at `src/public/stockfish/` and `src/dist/stockfish/` (`stockfish-nnue-16-single.js`, `stockfish-nnue-16-single.wasm`, plus non-single variants).
- **Experimental input:** N/A (immutability claim).
- **Raw evidence:** `order19/ORDER_3_CRYPTO_MANIFEST.txt` records `e2958bb89fc6ee0faedde87284bbb7e14da2ab224f06ca1bd82e62eaca87d00b` (JS) and `a7acf7f20cb81d755b39b3dd42a4bdfd6e8c8d3d203d9fbdc525e40e1f68df08` (WASM).
- **Verification procedure:** Independent recomputation this session — `sha256sum` on both `src/public/stockfish/` and `src/dist/stockfish/` copies returned exactly those hashes (both copies byte-consistent). Frozen-manifest entry: `research/RESEARCH_FREEZE_COMPLETE_SHA256.txt` also records B1 and other materialized paths.
- **Strength:** EXECUTION-adjacent immutability proof (hash-pinned) — classify as **CAUSAL-class grounding for "unchanged"**; conservatively **EXECUTION**.
- **Caveat (OBSERVED):** "Not modified" is relative to the frozen baseline recorded in the Order 3 manifest; there is no pre-Order-1 hash comparison against a historical APK inside this archive — the forensic baseline report states "The Stockfish assets match the frozen Current APK hashes exactly" (`forensic/GrimChess-Forensic-Baseline-Reconstruction-Report.md:24`), which is a report-level claim.

### A2. "B0 used classical evaluation; NNUE/network identity UNRESOLVED" (ORDER_1_9_1)
- **Claim:** The observed B0 baseline ran classical (non-NNUE) evaluation; explicit NNUE activation failed to load; network identity unresolved.
- **Source code:** N/A (runtime measurement claim).
- **Raw evidence:** `order19/order191_eval_measurements.json`, `order19/order19_raw_measurements.json` (measurement files present; not independently recomputed this session).
- **Report:** `order19/ORDER_1_9_1_RESULT.md` ("EVALUATION_MODE_LOCKED: observed B0 uses classical evaluation"; "E1 result: explicit NNUE activation failed to load the named external eval file"; "NETWORK_IDENTITY = UNRESOLVED"), replicated in `research/MANIFESTS/B0_EVALUATION_MODE_REPORT.md`.
- **Strength:** **EXECUTION** (measurement-based; summary-supported).
- **Caveat (OBSERVED):** Flag **SUMMARY-ONLY** for the NNUE-load-failure narrative — the disposable E1 harness is referenced as "disposable" and I found no separate raw E1 trace file named for it in `order19/`; the eval measurements JSON exists but was not re-parsed here.

### A3. "B0 stability baselines" (ORDER_1_9)
- **Claim:** B0-F1: 270 decisions, 270 legal/applied, 70/90 move stability. B0-EXP: 270 decisions, 270 legal/applied, 67/90 move stability, 270/270 candidate[0] invariant; corrected full candidate-sequence stability 37/90; corrected full score stability 21/90. "No external architecture influenced selection." "No Proto-Hybrid implementation started."
- **Source code:** N/A.
- **Raw evidence:** `order19/order19_raw_measurements.json`, `order19/B0_POSITION_RESULTS.jsonl`, `order19/B0_STABILITY_RECONCILIATION.jsonl`, `order19/summary.json`.
- **Report:** `order19/ORDER_1_9_RESULT.md`; `order19/B0_STABILITY_RECONCILIATION.md` (notes prior 90/90 candidate-order value was a reporting calculation defect — corrected).
- **Strength:** **EXECUTION** (raw measurement files present; summary-level numbers not re-derived this session).
- **Caveat (OBSERVED):** The "No external architecture influenced selection" line is an INFERENCE from the measurement state, not a separately testable causal result. Numbers treated as summary-supported this session.

### A4. "Search-state variation observed; cause UNRESOLVED" (UNRESOLVED_QUESTIONS #6; Order 1.9.2 diagnostic)
- **Claim:** Earlier-observed search-state-dependent move variation remains causally unresolved; the Order 1.9.2 diagnostic is observation-only.
- **Source code:** N/A.
- **Raw evidence:** `order19/order192_search_state_measurements.json`.
- **Report:** `order19/SEARCH_STATE_DIAGNOSTIC.md` — OBSERVED: "SEARCH_STATE_EFFECT = OBSERVED; CAUSE = UNRESOLVED"; explicitly no claim about randomness, hash contamination, browser scheduling, worker leakage, or nondeterministic search.
- **INFERRED wrinkle:** The diagnostic's own table shows all four conditions (fresh worker, persistent worker, persistent no-clear-hash, persistent clear-hash) at 90/90 bestmove-stable across repeats — i.e., the diagnostic itself did not reproduce instability. The unresolved question therefore refers to previously observed variation outside that diagnostic.
- **Strength:** **EXECUTION** (observed phenomenon; causal mechanism UNSUPPORTED by design — explicitly stated).
- **Caveat:** no causal evidence exists and the archive correctly refuses to claim one.

---

## B. B1 selector claims

### B1. "B1 is external to Stockfish; B1 performs no additional Stockfish search"
- **Source code:** `src/src/simulator/GrimHybridSelector.ts` — receives `ImmutableCandidateSnapshot` (FEN + frozen candidates + metadata); scoring is a deterministic function of `externalScoreComponents` (capture/promotion/check/castle/centralDestination/development). No engine import, no UCI call path in the selector. Selector wiring at `src/src/App.tsx:376` (`new GrimHybridSelector()`), application at `src/src/App.tsx:398` (`playUciMove(simulator, selectedMove)`).
- **Raw evidence:** `order19/ORDER_3_POSITION_RESULTS.jsonl` — field `additionalStockfishSearches: 0` on all 75 rows (independently rechecked this session: 75/75 zero). `order19/ORDER_2_3_FULL_RESULTS.jsonl` — `b1AdditionalStockfishSearches == 0` on all 75 rows (rechecked).
- **Crypto:** B1 implementation hash `af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0` — independently recomputed this session via `sha256sum` on `src/src/simulator/GrimHybridSelector.ts`; matches `ORDER_3_CRYPTO_MANIFEST.txt`, `ORDER_3_SUMMARY.json`, `ORDER_3_DETERMINISM_REPORT.json`, `research/RESEARCH_FREEZE_COMPLETE_SHA256.txt`, and `research/SYNTHETIC_WORKSPACE/src/src/simulator/GrimHybridSelector.ts` (byte-identical via `cmp`).
- **Commit:** repo history has only 3 commits (freeze `34b4b7cc7b6e004b277433265426abdc716fde75`, materialisation `99c1a185f9db44a0aca0ad56e2bd6eb7f9275824`, publication metadata `3328f0c`); `git log --follow` on the selector shows only the freeze commit — exact per-order intermediate commits are **explicitly unavailable** (documented in `research/ORDER_6_6_ARCHIVAL_LIMITATIONS.md`).
- **Strength:** **EXECUTION** (the zero-search invariant is recorded in every raw result row across Orders 2–5).
- **Caveat:** none material; this is one of the strongest claims.

### B2. "B1 uses immutable candidates" (CLAIM_BOUNDARY: VERIFIED)
- **Source code:** selector consumes `readonly SnapshotCandidate[]` from `ImmutableCandidateSnapshot`.
- **Raw evidence:** `order19/ORDER_3_POSITION_RESULTS.jsonl` — `sameSnapshotIdentity: true` and `sameCandidateSetIdentity: true` on all 75 rows (rechecked). `order19/ORDER_2_3_FULL_RESULTS.jsonl` — `sameHybridSnapshot` and `sameHybridCandidateSet` all True; `snapshotHashHybridB0 == snapshotHashHybridB1` per row (hash e.g. `ad3bc3dde88128ce3902215d66d90bc81e4abe0532c4c2161602d9dd5ad29580` matches `order19/candidate_snapshots.jsonl` record).
- **Crypto:** eligible panel hash `470cb143199a3554e069e665a0b72bc6e8e0b7b8340292214e2437bbf722d4f0` pinned in `ORDER_3_CRYPTO_MANIFEST.txt`; immutable snapshot source `order19/candidate_snapshots.jsonl` + `order19/RUNTIME_ELIGIBLE_PANEL.jsonl`.
- **Strength:** **EXECUTION** (hash-equality recorded per row).
- **Caveat:** none material.

### B3. "B1 deterministically changes candidate selection on the eligible panel: 24/75 = 32.0%" (Orders 2.3/3)
- **Source code:** `src/src/simulator/GrimHybridSelector.ts` (B1-FROZEN-001, hash above); `order19/run_order3`-era harness `order19/order3_characterise.mjs` (harness present, disposable).
- **Experimental input:** `order19/RUNTIME_ELIGIBLE_PANEL.jsonl` (75 positions), `order19/candidate_snapshots.jsonl`.
- **Raw evidence:** `order19/ORDER_3_POSITION_RESULTS.jsonl` — 75 rows; `changed: true` on 24, `changed: false` on 51 (independently rechecked); per-row fields include `selectionClassification` (B1_RANK2/B1_SAME_AS_B0/etc.), `externalScoreDifference_B1_minus_B0`, `selectedExternalIsMaximum: true`, `deterministic: true`. `order19/ORDER_3_SELECTION_DISTRIBUTION.json` — changed 24, retained 51; rank distribution rank1 51 / rank2 13 / rank3 11.
- **Determinism verification:** `order19/ORDER_3_DETERMINISM_REPORT.json` — `sameExternalScores 75, sameSelectedCandidate 75, sameSelectionRank 75, sameSelectionSource 75, discrepancies [], result PASS_75_OF_75`.
- **Test/build output:** `order19/ORDER_2_3_LIVE_PATH_REPORT.md` claims `npm test` passed (38 tests) — **SUMMARY-ONLY flag**: per `research/ORDER_6_6_ARCHIVAL_LIMITATIONS.md`, standalone `npm test` stdout/stderr logs were not found as separate files; no raw test log located in the repo.
- **Strength:** **CAUSAL** for *selection redirection* (paired snapshots; only the selector differs between HYBRID_B0 and HYBRID_B1 rows; deltas recorded per position). Per mission discipline this is causal-for-behavior-change but explicitly NOT performance evidence.
- **Caveat (OBSERVED):** "deterministically changes" conflates two facts correctly separated in the raw: the selector is deterministic (75/75 repeat-stable) and it changes 32% of selections vs B0. Both independently verified in raw.

### B4. "B1 reached the actual App bot-turn path; selected move reached application" (Order 2.3; CLAIM_BOUNDARY: VERIFIED)
- **Source code (IMPLEMENTATION):** `src/src/App.tsx:309` (`handleTurnAsync`), `:376` (`new GrimHybridSelector()`), `:398` (`playUciMove(simulator, selectedMove)`); modes LEGACY_B0/HYBRID_B0/HYBRID_B1 per `order19/ORDER_2_3_LIVE_PATH_REPORT.md`; decision boundary chain `App.handleTurnAsync() → HYBRID_B1 → GrimHybridSelector.select() → playUciMove() → ChessSimulator.playMove()`; `src/src/simulator/RuntimeDecisionBoundary.ts` exists.
- **Raw runtime evidence (EXECUTION):**
  - `order19/ORDER_2_3_SMOKE_TRACE.jsonl` — **one** actual browser App transaction (DEC-000001, `browser-live-App`, HYBRID_B1 after user `e2-e4`; bot applied `e7-e6`); 15-line nine-event sequence incl. `MOVE_APPLICATION_STARTED`. This is the only direct browser evidence (1 decision, not 75).
  - `order19/ORDER_2_3_DECISION_TRACE.jsonl` and `order19/ORDER_2_3_FULL_RESULTS.jsonl` — 75-position panel: `hybridB1SelectedMoveEqualsApplied: True` on all 75 (rechecked), `applicationStatus: APPLIED`, `afterFEN` recorded per row. **Critical:** `executionBasis` field states "frozen candidate snapshot replay through the live App selector/application logic; actual browser path smoke-tested separately" — i.e., the 75/75 applied-move evidence is live-logic replay of frozen snapshots, NOT 75 browser sessions. The five-position smoke panel is explicitly marked `live-source-path-replay`, not browser sessions.
- **Report:** `order19/ORDER_2_3_LIVE_PATH_REPORT.md` — classification `LIVE_RUNTIME_PATH_CONFIRMED` ("minimal external selector is integrated into the real App bot-turn decision path and can redirect the final move"), with explicit non-claims (no Elo, no superiority, etc.).
- **Strength:** **CAUSAL** for *move-application redirection*, but bounded: IMPLEMENTATION (source chain) + EXECUTION (1 browser transaction) + CAUSAL-in-synthetic-environment (75/75 selected==applied through replayed live logic). Per `research/EVIDENCE_LEDGER.md`, causal path evidence is "bounded to synthetic environment."
- **Caveat (OBSERVED, material):** The archive's "VERIFIED / reached actual App bot-turn path" claim rests on a single direct browser transaction plus 75 replay-through-live-logic rows. A reader equating "75/75 selected==applied" with 75 live browser sessions would be misreading the evidence — the raw files themselves carry the correct `executionBasis`, and the report distinguishes them. Flag: **live-browser evidence is n=1; panel evidence is replay.** This is the weakest link among the VERIFIED claims and deserves the caveat to travel with the claim.

### B5. "Candidate membership and legality were preserved"
- **Raw evidence:** `order19/ORDER_2_3_FULL_RESULTS.jsonl` — `hybridB1SelectedMoveWasCandidate` all True (75/75, rechecked). `order19/ORDER_3_SUMMARY.json` invariants: `candidateMembership 75/75`, `legalApplication 75/75`, `selectedEqualsApplied 75/75`, `b1Fallback 0`, `additionalStockfishSearches 0`, `determinism 75/75`.
- **Strength:** **CAUSAL** (invariants recorded per decision row across the panel).
- **Caveat:** legality is via the preserved `ChessSimulator` rules (`order19/ORDER_2_2_RUNTIME_PATH_REPORT.md` notes eligibility checked with `new ChessSimulator(fen)` and preserved isGameOver/isCheckmate/isDraw rules) — synthetic-environment bounded.

### B6. "B1 intervention rate 32.0% on 75 eligible positions" (CLAIM_BOUNDARY: OBSERVED)
- Same grounding as B3 (24/75). **Strength: CAUSAL** (selection-change metric). No performance reading licensed.

---

## C. Reference/ablation claims

### C1. "Order 4 depth-16 reference agreement: B0 60/75 (80.0%), B1 49/75 (65.3%)" (CLAIM_BOUNDARY: OBSERVED)
- **Source code:** harness `order19/build_order4.py` (disposable); unchanged Stockfish worker protocol (`go depth 16 searchmoves <move>` per `ORDER_4_1_REFERENCE_SCORE_REPORT.md`).
- **Experimental input:** same 75 frozen snapshots; fresh-worker reference runs, 2 repeats per position per move set.
- **Raw evidence:** `order19/ORDER_4_REFERENCE_RESULTS.jsonl` — 75 rows; independently rechecked: 75 rows, `B0AgreesWithReference` true on 60, `B1AgreesWithReference` true on 49; per-row `referenceRuns` ×2 with `referenceStable` flags and full UCI info lines. `order19/ORDER_4_REFERENCE_RUNS_RAW.jsonl` present.
- **Report:** `order19/ORDER_4_REFERENCE_EVALUATION.md`; manifest `order19/ORDER_4_MANIFEST.md`; crypto `ORDER_4_*` per manifest list.
- **Strength:** **EXECUTION** (reference-procedure measurement; substrate-relative by design — "Substrate-relative reference procedure" per EVIDENCE_LEDGER).
- **Caveat:** depth-16 classical reference is a defined procedure, not a strength verdict; the archive keeps it as "reference alignment characterized," not superiority evidence.

### C2. "Order 4.1 reference score delta: changed positions gain 4, loss 18, neutral 2; mean CP delta −47.7619" (CLAIM_BOUNDARY: OBSERVED)
- **Raw evidence:** `order19/ORDER_4_1_REFERENCE_SCORE_RESULTS.jsonl` — 75 rows; independently rechecked: 24 changed; classifications `B1_REFERENCE_LOSS 18`, `B1_REFERENCE_GAIN 4`, `B1_REFERENCE_NEUTRAL 2`; 21 rows `referenceDeltaType CP_DELTA` (3 `MATE_ORDER_ONLY`). `order19/ORDER_4_1_SCORE_DELTA_SUMMARY.json` — `changed24.numericCpPairCount 21`, `meanReferenceDeltaCp −47.76190476190476`, median −27, min −304, max +107; `scoreTypePairs CP->CP 21`.
- **Note (OBSERVED):** CLAIM_BOUNDARY's phrasing "changed CP/CP positions" matches the 21 CP_DELTA numeric rows, not 24 — the mean is over n=21.
- **Report:** `order19/ORDER_4_1_REFERENCE_SCORE_REPORT.md`, `order19/ORDER_4_1_STABILITY_REPORT.md`; raw runs `order19/ORDER_4_1_REFERENCE_RUNS_RAW.jsonl`; inputs `order19/ORDER_4_1_INPUTS.json`; crypto `order19/ORDER_4_1_CRYPTO_MANIFEST.txt`.
- **Strength:** **EXECUTION** (measured; reference-unfavourable to B1 in the defined procedure).
- **Caveat:** this is a PERFORMANCE-adjacent measurement but the archive correctly refuses the performance reading ("reference-unfavourable in defined procedure," not "B1 is weaker"). Scores are side-to-move CP from a classical depth-16 searchmoves protocol (threads 1, multiPV 1).

### C3. "Order 5 feature ablation effects: capture 22, check 11, central 7, development 3, promotion 0, castle 0; deterministic" (OBSERVED)
- **Source code:** six variants `order19/order5_variants/B1-ABL-{CAPTURE,CHECK,CENTRAL,DEVELOPMENT,PROMOTION,CASTLE}-001.js` (also materialized under `research/VARIANTS/`); runner `order19/run_order5.js`.
- **Raw evidence:** `order19/ORDER_5_ABLATION_RESULTS.jsonl` — 450 rows (75 × 6); independently rechecked per-variant `ablationDiffersB1` counts: capture 22, check 11, central 7, development 3, promotion 0, castle 0. Matches `order19/ORDER_5_FEATURE_EFFECTS.json` (`deterministic: true` per variant; `featureInterventionRate` e.g. capture 0.2933). `ORDER_5_ABLATION_RESULTS_RUN2.jsonl` also present (second run).
- **Report:** `order19/ORDER_5_ABLATION_REPORT.md`; `order19/ORDER_5_DETERMINISM_REPORT.md`; crypto `order19/ORDER_5_CRYPTO_MANIFEST.txt`.
- **Strength:** **CAUSAL** for component-level selection effects (leave-one-component-out, paired, deterministic). Per archive boundary: "Component intervention effects measured; no variant ranked as superior."
- **Caveat:** "ablationEqualsB1/B0" framing shows variants collapsing toward B0/B1 — component effects are selection-level only; no strength inference.

---

## D. Historical-module claims (Order 6)

### D1. "Historical modules were not proven to control the immediate move" (CLAIM_BOUNDARY: VERIFIED negative result)
- **Source code:** historical Old/F1 source snapshots under `research/SOURCE_SNAPSHOTS/grimchess-old-forensic` (commit `648d2df1ae1b75323b52ad56906b4ef487307f18`) and `grimchess-f1-forensic` (commit `1d09c9a0efa27c0a61f97cf345ac8c909419d5fa`); synthetic `src/simulator/paradox/*` (e.g. `PredictionMap.ts:23–71`, `ParadoxEngine.ts:30–69` per audit).
- **Source locations (OBSERVED from audit):** PredictionMap calls at old `src/App.tsx:182–185, 278–282, 318–323`, F1 `src/src/App.tsx:209–213, 352–355, 395–400`, `src/simulator/paradox/PredictionMap.ts:23–71`; immediate bot move separately obtained at old `src/App.tsx:246–250` (`getBestMove`) — i.e., **no caller reads `PredictionSnapshot.candidates[].probability` to choose a move**.
- **Raw evidence:** `order19/ORDER_6_CAUSAL_STATUS.json` — independently rechecked all 7 modules: `implemented: true`, `runtimeCalled: true`, `actuallyInfluencedMove: false` for every module (PredictionMap, ParadoxEngine, ForceModel, MoveClassifier, ContradictionDetector, MapRevisionEngine, Oracle). Statuses: PredictionMap PARTIALLY_FEASIBLE (PRE_DECISION_SUPPORT), ParadoxEngine PARTIALLY_FEASIBLE (POST_DECISION_ANALYSIS), the other five NOT_FEASIBLE (STATE_UPDATE_ONLY / POST_DECISION_ANALYSIS).
- **Reports:** `order19/ORDER_6_HISTORICAL_MODULE_AUDIT.md` (evidence vocabulary: IMPLEMENTED / EXECUTED / CAUSALLY SHOWN; "The historical modules have no such evidence"), `order19/ORDER_6_SNAPSHOT_FEASIBILITY.md`, `order19/ORDER_6_CALL_GRAPH.md`, `order19/ORDER_6_MODULE_DEPENDENCY_MATRIX.json`.
- **Strength:** **CAUSAL-class negative** — the archive's own discipline ("implemented is not executed; executed is not causally shown to influence the final move") applied and satisfied at the negative: executed (historical callers existed) but **no causal move-influence shown**. This is the archive's strongest negative result.
- **Caveat (OBSERVED):** Timing nuance preserved in raw: PredictionMap was `runtimeCalledBeforeMove: true` — called BEFORE_MOVE "for a future observed move; not shown before immediate bot selection." The audit explicitly refuses to upgrade timing-before into causal-influence. Also: historical F1 runtime *equivalence* remains unproven (UNRESOLVED #1) — the audit is about the preserved source, not a live historical F1 run.

### D2. "Order 0: decision boundary was Stockfish-driven; external historical modules were analysis/state paths" (EXPERIMENT_REGISTRY: VERIFIED)
- **Raw/forensic evidence:** `FORENSIC_MANIFEST.md` + `forensic/` reports (e.g. `GrimChess-Forensic-Baseline-Reconstruction-Report.md`, `GrimChess-Exact-Current-Baseline-Report.md`); Order 1 instrumentation traces; corroborated by Order 6 call-site timing (D1).
- **Strength:** **EXECUTION** at best — and flagged: the registry itself states this order is "Reconstructed from preserved forensic reports and task context; exact order text not available as an exportable file." It is the weakest "VERIFIED" in the registry: a forensic reconstruction, not an experiment with raw result rows.
- **Caveat (OBSERVED):** depends on forensic reports' authority; exact original order text missing. Do not cite it at the same strength as Orders 2–6.

---

## E. Freeze/archival claims

### E1. "Freeze after Order 6; Order 7 NOT EXECUTED"
- **Source:** `README.md`, `research/RESEARCH_ARCHIVE_COMPLETION_REPORT.md`, `research/MASTER_RESEARCH_STATE.md`, `research/SESSION_HANDOFF.md` ("Do not begin Order 7 automatically"), `research/ORDERS/ORDER_7_NOT_EXECUTED.md` ("STATUS: NOT EXECUTED... not implemented, activated, measured, or wired into the App").
- **Commits:** freeze `34b4b7cc7b6e004b277433265426abdc716fde75`; materialisation `99c1a185f9db44a0aca0ad56e2bd6eb7f9275824` (both OBSERVED in `git log` this session).
- **Remote record:** `research/RESEARCH_FREEZE_GITHUB_RECORD.md` — repo `https://github.com/VAG-gomi/grimchess-research-archive`, branch `research-freeze/order-6`, tags `grimchess-research-freeze-order-6` / `grimchess-research-archive-order-6-complete`; completion report notes "GITHUB INITIAL PUBLICATION COMPLETE; FINAL COMPLETION TAG PENDING" at write time.
- **Strength:** **IMPLEMENTATION-class archival fact** (state declaration backed by commits and manifests; nothing to execute).
- **Caveats (OBSERVED):** (1) Exact per-order intermediate Git commits/patches for Orders 2–5 are unavailable and "explicitly not invented" (`research/ORDER_6_6_ARCHIVAL_LIMITATIONS.md`) — provenance granularity stops at the freeze commit. (2) Missing: complete Manus conversation transcript, internal command transcripts, verbatim order texts (except 6.5/6.6 attachments), separate `npm test`/`npm run build`/`npm run sync` logs, browser-session bundle beyond JSONL traces. (3) Version-examination hash typo documented: recorded text vs locally resolved commit `d3cd3d3125bc7264173cc3a4aaa120f495e172` (discrepancy recorded, not silently substituted).

### E2. "B1-FROZEN-001 frozen; no retuning" 
- **Evidence:** hash `af789a…d9cb0` pinned in `ORDER_3_CRYPTO_MANIFEST.txt` (B1 section: "B1 was not modified during characterization"), `ORDER_3_DETERMINISM_REPORT.json`, `research/RESEARCH_FREEZE_COMPLETE_SHA256.txt`, `research/SYNTHETIC_WORKSPACE/` materialised copy (verified byte-identical this session).
- **Strength:** **EXECUTION-class freeze proof** (hash chain).
- **Caveat:** freeze is attested from Order 3 onward; Orders 2–2.3 predate the formal B1-FROZEN-001 identifier but the hash is recorded as covering the selector file used throughout.

---

## F. Explicit non-claims (negative results the archive holds open)

Per `research/CLAIM_BOUNDARY.md` (NOT ESTABLISHED) and `research/MASTER_RESEARCH_STATE.md` (Explicit non-claims), the following have **no supporting evidence and are correctly withheld**:
- Improved chess strength / Elo / superiority over Stockfish / game-level performance (UNRESOLVED #8: no game-level evaluation performed). **UNSUPPORTED** — correctly not claimed.
- Historical F1 runtime equivalence (UNRESOLVED #1). **UNSUPPORTED**.
- Historical NNUE network identity (UNRESOLVED #2). **UNSUPPORTED**.
- Modern-model equivalence; AGI or biological/dolphin equivalence (UNRESOLVED #9: no biological mechanism mapped). **UNSUPPORTED**.
- PredictionMap probability calibration (UNRESOLVED #4); PredictionMap immediate move selection historically (UNRESOLVED #5); PredictionMap prior-state completeness (UNRESOLVED #3). **UNSUPPORTED** — Order 6 explicitly bounds PredictionMap to PARTIALLY_FEASIBLE and snapshot-only.

---

## G. Verification-procedure notes

- **Recompute-from-zero procedure:** `research/REPRODUCE_FROM_ZERO.md` (12 steps: clone, verify SHA-256 manifests, inspect source snapshots, use `SYNTHETIC_WORKSPACE/`, inspect frozen inputs, re-verify protected hashes; explicitly forbids regenerating frozen evidence without separate authorization).
- **Source-of-truth hierarchy:** `research/SOURCE_OF_TRUTH.md` (source/commits > raw evidence > manifests > build/test records > reports > summaries > conversation memory).
- **Cryptographic coverage:** `research/RESEARCH_FREEZE_COMPLETE_SHA256.txt` (+ parent manifest) covers materialised files; per-order crypto manifests (`ORDER_2_1/2_2/2_3/3/4_1/5/6_CRYPTO_MANIFEST.txt`) pin experimental identifiers and inputs. `FORENSIC_MANIFEST.md`/`FORENSIC_MANIFEST.json` cover forensic material.
- **This session's independent checks:** B1 selector SHA-256 recomputed and matched across 4 locations; Stockfish JS/WASM hashes recomputed and matched manifest; ORDER_3 raw (75 rows, 24 changed, identity invariants), ORDER_4 raw (75 rows, 60/49 agreement), ORDER_4_1 raw (24 changed; 18/4/2; mean −47.7619 over 21 CP rows), ORDER_5 raw (450 rows; per-variant differs counts), ORDER_6 causal status (7 modules, all influencedMove false) re-derived from raw JSON/JSONL. Smoke trace n=1 browser transaction confirmed (15 lines, DEC-000001).
- **Not independently recomputed this session:** B0 stability numbers (summary-level), NNUE E1 experiment narrative (SUMMARY-ONLY flag), `npm test` 38-test claim (no raw log found — SUMMARY-ONLY flag), Order 0 forensic reconstruction (reconstruction, not experiment).

---

## H. Summary counts

| Strength class | Count | Claims |
|---|---|---|
| CAUSAL (behavior change shown) | 4 | B3 (24/75 selection change), B4 (selected→applied redirection), B5 (membership/legality preserved), C3 (ablation component effects) |
| EXECUTION (ran, no move-influence shown or N/A) | 9 | A1 (assets unmodified), A2 (classical eval mode), A3 (B0 stability), A4 (search-state observed/unresolved), B1 (no extra search), B2 (immutable candidates), C1 (reference agreement), C2 (score delta), D2 (Order 0 forensic reconstruction) |
| IMPLEMENTATION (code/archival fact only) | 1 | E1 (freeze/Order-7-not-executed archival state), E2 (B1 freeze hash chain) |
| PERFORMANCE (metric improvement shown) | 0 | None — correctly absent; archive refuses all performance readings |
| UNSUPPORTED | 0 as *claimed*; 6 as *withheld non-claims* | Elo/strength, F1 runtime equivalence, NNUE identity, modern-model equivalence, AGI/biological, game-level performance — all correctly withheld |

Note: D1 (historical modules not proven causal) is a **CAUSAL-class negative result** — counted with CAUSAL evidence quality for a negative claim.

**Notable weak/flagged claims:**
1. **B4 live-path claim** — strongest caveat: only **n=1 direct browser transaction** in `order19/ORDER_2_3_SMOKE_TRACE.jsonl`; the 75/75 "selected==applied" evidence is **snapshot replay through live App logic** (`executionBasis` field), not 75 browser sessions. The raw files label this correctly, but any downstream summary must carry the distinction.
2. **D2 (Order 0 VERIFIED)** — weakest "VERIFIED": forensic reconstruction, exact order text unavailable; corroborated by Order 6 but not an experiment.
3. **SUMMARY-ONLY flags** — `npm test` 38-test pass (no raw log found; archive itself notes logs missing); NNUE E1 load-failure narrative; B0 stability numbers (raw measurement files exist, not re-derived here).
4. **Provenance ceiling** — no per-order intermediate commits (Orders 2–5); exact Manus transcripts and verbatim order texts missing (explicitly documented, not invented).

---

## I. NEXT PROPOSED RESEARCH ACTION — extraction

**Next proposed action:** **Order 7 — PredictionMap Causal Selector Construction** — stated **NOT EXECUTED** everywhere it appears (`README.md`; `research/RESEARCH_ARCHIVE_COMPLETION_REPORT.md`: "Order 7 status: NOT EXECUTED"; `research/MASTER_RESEARCH_STATE.md`: "NOT EXECUTED"; `research/ORDERS/ORDER_7_NOT_EXECUTED.md`: "not implemented, activated, measured, or wired into the App"; `research/SESSION_HANDOFF.md`: "Do not begin Order 7 automatically"; `research/EXPERIMENT_REGISTRY.md`: NOT_EXECUTED).

**Characterisation (OBSERVED):** Any future PredictionMap selector would be **NEW CONSTRUCTION, not recovered historical GrimChess behavior** (stated in ORDER_7_NOT_EXECUTED.md, MASTER_RESEARCH_STATE.md, SESSION_HANDOFF.md, EXPERIMENT_REGISTRY.md).

**Listed prerequisites (all OBSERVED from archive text):**
1. **Explicit new authorization after freeze review** — `EXPERIMENT_REGISTRY.md` ("Requires new authorization after freeze review"); `SESSION_HANDOFF.md` ("Do not begin Order 7 automatically"; PredictionMap feasibility experiment "requires a new explicit authorization"); completion report freeze terms.
2. **Explicit state policy** — `UNRESOLVED_QUESTIONS.md` #10: "The next PredictionMap construction requires explicit state, probability, tie-breaking, and ranking policies." `ORDER_6_SNAPSHOT_FEASIBILITY.md`: provide (1) frozen FEN, (2) frozen candidate set + recorded `evalCp`, (3) features deterministically derived via preserved `featuresFromFen()` contract, (4) **explicitly declared empty or separately hashed pattern-record state**.
3. **Declared probability semantics** — probability is currently "a source-level numeric field; no calibration or probabilistic interpretation is documented" (UNRESOLVED_SEMANTICS); `predict()` is "a numeric blend of engine-derived exponential weights and optional priors" with "no external probability calibration contract" — calibration policy must be declared, not assumed.
4. **Tie-breaking and ranking policy** — "no historical rule says how to resolve equal probabilities or whether probabilities should replace Stockfish ordering" (UNRESOLVED_SEMANTICS); a **new adapter that consumes the returned probabilities to rank candidates** must be built — "not present in the historical source and must not be silently treated as historical behavior."
5. **Missing-input resolution** — historical PatternRecord priors / complete map state "not established as preserved inputs" (MISSING_INPUT); MapRevisionEngine validation metrics not in immutable snapshot; contradiction detector's observed-move inputs unavailable pre-decision.
6. **Frozen-evidence non-interference** — do not activate PredictionMap or historical modules, do not modify frozen evidence/B1/Stockfish/snapshots, do not regenerate snapshots (`SESSION_HANDOFF.md`; `EXPERIMENT_REGISTRY.md` Order 7 row: "Do not activate PredictionMap or modify frozen evidence").
7. **Scope honesty** — result would demonstrate a constructed selector, not historical GrimChess behavior; no Elo/strength claim licensed in advance.

**Status of prerequisites:** none satisfied; Order 7 remains a proposal only.
