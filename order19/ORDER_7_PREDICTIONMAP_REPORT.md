# Order 7 — PredictionMap Causal Selector Construction (PM-E0)

**Implementation identifier:** PM-HYBRID-001 · **Condition:** PM-E0 · **Date:** 2026-10-09
**Status:** executed as authorized; new construction, NOT a recovery of historical behaviour.
**Scope note:** the project remains a synthetic compatibility reconstruction. Historical F1
runtime equivalence, historical NNUE identity, and chess-strength improvement remain unestablished.

## 1. Objective

Determine whether the preserved PredictionMap calculation produces a useful,
deterministic decision signal when supplied with the existing frozen Stockfish
candidate set, and whether a minimal external ranking adapter can use that signal
to select an existing candidate — without regenerating candidates or inventing
historical semantics.

## 2. Method

- **Preserved sources inspected from file bytes** (unmodified): `PredictionMap.ts`
  (`5ab6ab55…`, byte-identical across F1 snapshot, synthetic workspace, working tree;
  old-forensic copy differs only by absent forensic-trace instrumentation, formulas identical),
  `LiveAdapter.ts` (`featuresFromFen`), `types.ts`. Full SHA-256 in `ORDER_7_CRYPTO_MANIFEST.txt`.
- **Recorded formulas** (`PredictionMap.predict`):
  - `patternKey = centerState|development|kingSafety|space`
  - `engineWeight_i = max(0.01, exp((evalCp_i − bestEval)/200))`; `engineProbability_i = weight_i/Σweight`
  - `probability_i = prior === undefined ? engineProbability_i : 0.7·engineProbability_i + 0.3·prior`
  - renormalise over candidates; `confidence = clamp(max(probability),0,1)`; `source ∈ {engine, pattern}`
  - `predict()` does not mutate records (`sequence` counter only); `applyRevision()` returns a new instance and was never called.
- **Recorded `featuresFromFen` semantics** (pure function of FEN): pawn-count thresholds for
  `centerState` (locked ≥10 / semi_open ≥6 / open); piece-count difference for `development`;
  `|whitePawns−blackPawns| ≥ 3 → 'unsafe'` else `'balanced'` (`'safe'` is never emitted);
  pawn-majority side for `space`.
- **State:** explicit empty pattern-record array, SHA-256
  `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`, fresh
  `PredictionMap([], 'v1')` per position, fixed `now=0` (wall-clock excluded by design).
- **Prior provenance:** repository-wide search found no provenance-verifiable historical
  pattern-prior dataset → classification **NO_HISTORICAL_PRIORS_FOUND**; no PM-H1 condition
  constructed. Details in `ORDER_7_STATE_PROVENANCE.md`.
- **Inputs:** the 75 frozen runtime-eligible snapshots (`RUNTIME_ELIGIBLE_PANEL.jsonl`);
  FEN, candidate UCIs, evaluations, ranks, and ordering used exactly as frozen.
  Declared mate-score mapping (experimental, not historical): `cp` → frozen score;
  `mate` → `sign·(100000 − 10·|mate|)` preserving rank and mate-distance order (5 positions affected).
- **Adapter** (`order19/order7_pm_adapter.mjs`, `PredictionMapCandidateSelector`):
  order by (1) highest PredictionMap probability, (2) lower Stockfish rank,
  (3) lexical UCI; membership validated against the immutable input snapshot;
  empty/malformed sets rejected explicitly. No heuristics, B1 scores, or extra evaluations.
- **Paired baseline:** `HYBRID_B0 = candidate[0]` vs `PM-E0 = adapter(PredictionMap.predict(...))`
  on identical frozen snapshots; no Stockfish search between decisions.
- **Determinism:** two independent process executions, fresh instances, identical explicit state.
- Harness imports the preserved `.ts` sources directly via Node type-stripping plus a
  minimal extension-resolution loader (`order19/ts_ext_loader.mjs`, new harness infrastructure —
  no preserved file was modified).

## 3. Results (experimental evidence)

- **Paired baseline: PM-E0 selected candidate[0] in 75/75 positions — 0 redirects.**
  `sameAsB0 = 75/75`; selected Stockfish rank = 1 in all 75 rows.
- **Determinism: 75/75 agreement** across the two independent runs on PredictionMap outputs,
  probability vectors, ranking order, selected candidate, and selected rank
  (`ORDER_7_PREDICTIONMAP_DETERMINISM.json`: PASS).
- **Probability vectors are valid and deterministic**: 75/75 sum to 1.0 (within 1e-12);
  all entries `source='engine'` (no priors, as declared); confidence range 0.3333–0.9804.
- **Ties at top: 11/75 positions** — exact float-equality ties from equal frozen evals
  (e.g. three 0-cp promotion candidates → p=1/3 each) or the 0.01 weight floor on deeply
  inferior moves; all resolved by the declared rank-then-UCI tie-break toward candidate[0].
- **Hashes:** 75 unique `inputHash` values; constant `stateHash`; per-position `outputHash`
  recorded. All in `ORDER_7_PREDICTIONMAP_RESULTS.jsonl` / `ORDER_7_INPUT_AUDIT.jsonl`;
  manifest in `ORDER_7_CRYPTO_MANIFEST.txt`.

## 4. Interpretation boundaries

- **Historical evidence:** the preserved `PredictionMap.predict` implements a softmax-over-eval
  (temperature 200 cp, 0.01 weight floor) blended 70/30 with pattern priors when a matching
  pattern record exists, then renormalised. No evidence was found that any historical
  GrimChess build used these values for immediate move selection (Order 6 audit: no module
  causally shown to influence the historical move).
- **Implementation:** PM-HYBRID-001 is new code (adapter + harness). It does not modify,
  repair, or replace B1-FROZEN-001, and it does not touch the App's live decision wiring.
- **Experimental evidence:** with explicitly empty priors, the preserved formula's output
  probabilities are exactly the engine softmax, which is strictly monotonic in `evalCp`
  (above the 0.01 floor). Therefore the adapter's probability-first ordering can only
  reproduce Stockfish rank order; ties resolve toward candidate[0]. The 75/75 B0-agreement
  is a mathematical consequence of the empty-prior condition, verified empirically — not a
  discovery about chess.
- **Verification:** inputs hashed and unique per position; empty state hashed and constant;
  candidate membership validated for all 75 selections; malformed-input rejection implemented
  (no malformed inputs occurred); determinism 75/75 across independent processes.
- **Inference:** under explicitly declared empty priors, the preserved PredictionMap
  calculation yields a deterministic, valid probability vector but **no independent ranking
  signal** — the decision signal is degenerate with respect to the engine order. Any
  behavioural difference from B0 would have to come from non-empty priors (pattern blending
  30%) or a different adapter, both outside PM-E0.
- **Unknowns:** whether any historical pattern priors existed and what they contained
  (none found); what probability semantics the historical authors intended (no calibration
  contract in source); whether a prior-bearing condition would redirect moves (not tested —
  would require a separately declared, non-historical prior dataset).

## 5. Terminology

Values are called **PredictionMap probabilities** (the source-level field name) throughout.
They are not described as calibrated probabilities, true move probabilities, or probabilities
of the optimal move. No confidence interpretation is assigned. The empty-prior condition is
an experiment with the preserved formula, not evidence of historical behaviour.

## 6. What was not done (and why)

- **Reference evaluation (Order 4.1 protocol):** not performed. The mission makes it
  conditional ("if reference evaluation is performed"); the primary question — whether PM-E0
  produces a different ranking — is fully answered by the paired baseline (it does not).
  Running reference searches could not change that answer and would risk the appearance of
  tuning. Available as a separately authorized follow-up on the frozen PM-E0 outputs.
- **PM-H1 historical-prior condition:** not constructed — no complete, provenance-verified
  historical prior dataset exists (NO_HISTORICAL_PRIORS_FOUND). No priors were invented.
- **No strength, Elo, superiority, historical-equivalence, or intelligence claims** are made
  or permitted by this report.

## 7. Deliverables

`ORDER_7_PREDICTIONMAP_REPORT.md` (this file), `ORDER_7_PREDICTIONMAP_RESULTS.jsonl`,
`ORDER_7_PREDICTIONMAP_DETERMINISM.json`, `ORDER_7_STATE_PROVENANCE.md`,
`ORDER_7_INPUT_AUDIT.jsonl`, `ORDER_7_CRYPTO_MANIFEST.txt` — all under `order19/`.
Harness: `order19/order7_pm_e0.mjs`, `order19/order7_pm_adapter.mjs`, `order19/ts_ext_loader.mjs`.

## 8. Stop condition

Results reported. No further PredictionMap variant was created, no parameters tuned, no
historical modules activated, the selector was not integrated into the live App, and no
further research order was begun. The next architectural decision awaits review of this evidence.
