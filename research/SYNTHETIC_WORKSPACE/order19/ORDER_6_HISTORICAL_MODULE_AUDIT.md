# GRIMCHESS — ORDER 6: Historical GrimChess Module Causal Feasibility Audit

## Executive finding

Among the seven audited historical mechanisms, **PredictionMap is the only module with a defensible, but partial, snapshot-only path toward ranking an existing candidate set**. Its source accepts FEN, position features, and engine candidates and emits per-candidate probabilities. However, the preserved callers do not consume that probability output to select or rank the bot's immediate move. The module is therefore **PARTIALLY_FEASIBLE**, not a demonstrated decision component.

The remaining mechanisms either require post-decision observations, mutable sequential state, validation data, or produce non-selection outputs. No historical module is classified **FEASIBLE** as an already documented pre-decision decision component.

This order is forensic only. No historical module was activated, no App wiring was changed, no candidate snapshot was regenerated, and B1-FROZEN-001 was not modified.

## Evidence labels

- **OBSERVATION** — directly present in source, tests, repository history, or preserved call sites.
- **INFERENCE** — direct architectural consequence of those observations.
- **HYPOTHESIS** — a possible interpretation that is not established by the source.
- **IMPLEMENTED** — source code exists.
- **EXECUTED** — a preserved caller or test invokes the code. Test invocation is not proof of production execution.
- **CAUSALLY SHOWN** — an observed runtime path demonstrates that the output changed the final bot move. The historical modules have no such evidence in this audit.

## Master table

| Module | Historical implementation | Historical caller | Historical timing | Inputs | Outputs | Mutable state | Snapshot-only feasible | Candidate ranking capability | Decision relevance | Evidence confidence | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PredictionMap | `PredictionMap.predict()` computes probability per engine candidate; `applyRevision()` returns a new map | `ParadoxEngine.beginPosition()`; App old lines 182–185, 278–282, 318–323 | BEFORE_MOVE for a future observed move; not shown before bot selection | FEN, `PositionFeatures`, `EngineCandidate[]`, optional pattern priors | `PredictionSnapshot` with probabilities, expected eval, confidence | Pattern records, version, sequence; revisions create new map | **PARTIALLY_FEASIBLE** | **CAN_RANK** in principle; no historical consumer performs selection | PRE_DECISION_SUPPORT only; no immediate move influence shown | HIGH | PARTIALLY_FEASIBLE |
| ParadoxEngine | Orchestrates PredictionMap, contradiction detection, revision proposals, validation, serialization | App construction/reset; `beginPosition()` and `observeMove()`; tests; old App lines 162, 182, 278–323 | BOTH: begin before a future move, observe/revise after a move | FEN/features/candidates, then observed move and before/after evals, then validation metrics | Prediction, contradiction, revision proposal, serialized state | Map, prediction map, contradiction history, revision history | **PARTIALLY_FEASIBLE** only for `beginPosition`; full pipeline is not snapshot-only | **UNKNOWN** as a whole; contained map can produce scores but engine does not select | No direct move-selection call; post-decision pipeline is analysis/state | HIGH | PARTIALLY_FEASIBLE |
| ForceModel | `apply(classification)` updates force state and history | App old lines 157–159, 214–216, 307–311; tests | AFTER_MOVE | Classified move | Force state, stage, progress, history, analytics | Internal state/history; clone and JSON restore | NOT_FEASIBLE as a candidate selector; input is not a frozen candidate set | CANNOT_SELECT | STATE_UPDATE_ONLY | HIGH | NOT_FEASIBLE |
| MoveClassifier | Classifies actual move from SAN/UCI, before/after eval, best flag, perspective | App old lines 290–305; tests | AFTER_MOVE / post-analysis | Actual played move and engine evaluations | Classification, delta, best move metadata | None internally | NOT_FEASIBLE: needs post-move evaluation for its normal meaning | CAN_SCORE_ONLY for an already chosen move; cannot rank existing candidates | POST_DECISION_ANALYSIS | HIGH | NOT_FEASIBLE |
| ContradictionDetector | `detect()` compares predicted probability with observed move and eval impact | Only `ParadoxEngine.observeMove()`; tests | AFTER_MOVE | Prediction snapshot, observed move, eval before/after, thresholds | Contradiction event and kind | None internally; thresholds immutable per instance | NOT_FEASIBLE | CANNOT_SELECT | POST_DECISION_ANALYSIS | HIGH | NOT_FEASIBLE |
| MapRevisionEngine | `propose()` creates revision from contradiction; `validate()` applies metric gates | Only `ParadoxEngine.observeMove()` / `validateRevision()`; validation exercised in tests, no production App caller found | AFTER_MOVE and later validation | Prediction, contradiction, time; validation gains/losses | Revision proposal or accepted/rejected validation | Map mutation occurs in `ParadoxEngine.validateRevision()` when accepted | NOT_FEASIBLE without undocumented validation history | CANNOT_SELECT; updates future priors only | STATE_UPDATE_ONLY | HIGH | NOT_FEASIBLE |
| Oracle (`OracleService` / historical `useOracle`) | External `/api/chess/speak` narration client with offline queue in current service; historical hook calls API directly | App `.speak()` after analysis; old `useOracle.ts` lines 21–54 | AFTER_MOVE | FEN, move history, player/engine move, classification, forces, stage, body type | Text reply; offline queue behavior | Abort controller and offline queue; external API state | NOT_FEASIBLE | CANNOT_SELECT | POST_DECISION_ANALYSIS | HIGH | NOT_FEASIBLE |

## Module evidence

### PredictionMap

**IMPLEMENTED:** `PredictionMap.ts:10–71` stores pattern records and a map version. `predict()` accepts `fen`, `features`, and `engineCandidates` (`23–46`). It derives engine-relative exponential weights from `candidate.evalCp` (`34–36`), optionally blends stored priors (`39–41`), normalizes probabilities (`43–45`), and returns a `PredictionSnapshot` (`46`). `applyRevision()` writes a prior into a new map version (`59–71`).

**OBSERVATION:** FEN is retained in the output and trace, but the scoring calculation uses `PositionFeatures`, candidate evals, and optional pattern priors; there is no move-selection call in the module. The candidate contract is `EngineCandidate { uci, evalCp }` (`paradox/types.ts:12–15`).

**RUNTIME-CALLED:** `ParadoxEngine.beginPosition()` calls `map.predict()` (`ParadoxEngine.ts:30–33`). Historical App callers create predictions at old `App.tsx:182–185`, `278–282`, and `318–323`. The current synthetic App has the analogous calls at `App.tsx:254–257`, `439–442`, and `482–487`.

**RUNTIME-CALLED-BEFORE-MOVE:** The `beginPosition()` calls occur before a future observed move, including after a bot move while preparing the next position. This is not evidence that the result was consumed before the bot's immediate move.

**ACTUALLY-INFLUENCED-MOVE:** **Not shown.** Historical App code calls `beginPosition()` but the immediate bot move is obtained separately by `getBestMove()` at old `App.tsx:246–250`. No caller reads `PredictionSnapshot.candidates[].probability` to choose a move.

**Status:** `PARTIALLY_FEASIBLE`. A snapshot-only adapter could preserve its documented input contract if candidate evals and features are provided. Turning its probabilities into selection would be a new integration decision, not a historical fact. The semantics of probability are implemented as a blend of engine-derived exponentials and learned/stored priors; no external probability calibration contract is present.

### ParadoxEngine

**IMPLEMENTED:** `ParadoxEngine.ts:12–69` owns a map, detector, reviser, prediction map, contradiction history, and revision history. `beginPosition()` predicts and stores a prediction (`30–33`). `observeMove()` requires a prediction ID, observed move, before/after evals, then detects contradiction and proposes a revision (`36–43`). `validateRevision()` changes revision status and applies a new map only if external validation gates accept (`46–53`).

**OBSERVATION:** The architecture is explicitly sequential: prediction → observed move/evaluation → contradiction → possible revision → later validation. `ParadoxState` serializes patterns, predictions, contradictions, and revisions (`types.ts:80–87`).

**RUNTIME-CALLED-BEFORE-MOVE:** `beginPosition()` is called before a later observed move. **RUNTIME-CALLED-AFTER-MOVE:** `observeMove()` is called in the queued analysis after the bot reply, with the player's already applied `uci` and before/after engine evaluations (`old App.tsx:274–288`; current synthetic `App.tsx:431–448`).

**ACTUALLY-INFLUENCED-MOVE:** **Not shown.** The historical immediate bot move is already applied at old `App.tsx:246–253` before the queued cognitive pipeline begins.

**Status:** `PARTIALLY_FEASIBLE` only for its `beginPosition()` sub-operation. The complete engine cannot be reconstructed as a pre-decision snapshot selector without removing its observed-outcome and validation semantics, which would be an undocumented redesign.

### ContradictionDetector

**IMPLEMENTED:** `ContradictionDetector.ts:4–24` finds the observed move in a prediction, computes surprise from predicted probability, computes impact from `evalAfterCp - evalBeforeCp`, and chooses a contradiction kind using thresholds (`7–17`).

**OBSERVATION:** Its required inputs explicitly include `observedMove`, `evalBeforeCp`, and `evalAfterCp`. Those values describe an event after an action. It has no candidate-ranking output; it emits a `ContradictionEvent`.

**RUNTIME-CALLED:** Only through `ParadoxEngine.observeMove()` (`ParadoxEngine.ts:39`). Unit tests invoke it indirectly through `paradox.test.ts`, but tests are not production runtime evidence.

**Status:** `NOT_FEASIBLE` as a snapshot-only pre-decision selector. Moving it before action selection would require inventing an observed move and after-state evaluation.

### MapRevisionEngine

**IMPLEMENTED:** `MapRevisionEngine.ts:4–22` proposes only for `map_invalidation` or `rare_but_sound` contradictions (`5–6`), uses the observed move and its prior (`7–15`), and validates against trigger/related/retention/distractor metrics (`19–21`).

**OBSERVATION:** The `validate()` inputs are not present in the immutable candidate snapshot. Acceptance changes the PredictionMap only inside `ParadoxEngine.validateRevision()` (`46–52`); no immediate move is selected.

**RUNTIME-CALLED:** Proposal is called after contradiction in `ParadoxEngine.observeMove()` (`40`). Validation is implemented and test-covered, but no production App call to `validateRevision()` was found in the audited source.

**Status:** `NOT_FEASIBLE` for a snapshot-only pre-decision component. It is a state-update mechanism whose effect, if accepted, would apply to future predictions.

### ForceModel

**IMPLEMENTED:** `ForceModel.ts:19–70` maintains force state and timestamped history. `apply()` maps a post-hoc move classification to state changes (`49–68`). It serializes and restores state (`106–113`).

**RUNTIME-CALLED:** App initializes it at old `157–159` and `214–216`, then clones/applies it after post-move analysis at `307–311`. Its outputs feed UI state and Oracle narration; no candidate or selector input is consumed.

**ACTUALLY-INFLUENCED-MOVE:** **Not shown.** The bot move has already been applied before `ForceModel.apply()`.

**Status:** `NOT_FEASIBLE` as a candidate selector; historical status is `STATE_UPDATE_ONLY`.

### MoveClassifier

**IMPLEMENTED:** `MoveClassifier.ts:18–79` classifies a played move using evaluations, best-move status, and player perspective. The `classifyFromEngineAnalyses()` path normalizes before/after engine scores across side-to-move changes (`58–70`).

**RUNTIME-CALLED:** App calls it in queued analysis after the bot reply (`old App.tsx:290–297`; current `App.tsx:450–457`).

**ACTUALLY-INFLUENCED-MOVE:** **Not shown.** The selected bot move was applied earlier. Its output is used for classification and ForceModel state, not candidate selection.

**Status:** `NOT_FEASIBLE` snapshot-only. It could score a move after the fact, but it cannot answer which member of the pre-existing candidate set should be selected without a new scoring contract.

### Oracle

**IMPLEMENTED:** Current `OracleService.ts:17–87` posts narration data to `/api/chess/speak` when configured and maintains an offline queue. Historical `useOracle.ts:21–54` performs the same conceptual API call directly.

**RUNTIME-CALLED:** App calls `oracle.speak()` only after queued analysis returns (`current App.tsx:497–508`; historical flow begins immediately after old `App.tsx:333`). Inputs include already played moves, classification, force state, stage, and body type.

**ACTUALLY-INFLUENCED-MOVE:** **Not shown.** It returns text, not a move or candidate score.

**Status:** `NOT_FEASIBLE`; `POST_DECISION_ANALYSIS`.

## Historical implementation versus execution versus causal proof

| Module | Implemented | Production caller found | Called before immediate bot move | Output consumed by immediate move selection | Causally shown to redirect move |
|---|---:|---:|---:|---:|---:|
| PredictionMap | Yes | Yes, through ParadoxEngine | Yes, for a future prediction | No | No |
| ParadoxEngine | Yes | Yes | `beginPosition`: yes; `observeMove`: no | No | No |
| ForceModel | Yes | Yes | No | No | No |
| MoveClassifier | Yes | Yes | No | No | No |
| ContradictionDetector | Yes | Yes, through ParadoxEngine | No | No | No |
| MapRevisionEngine | Yes | Proposal yes; validation caller not found | No | No | No |
| Oracle | Yes | Yes | No | No | No |

## Repository comparison

- The Old repository preserves the historical recovered source under `recovered-source/grimchess-mobile/src`.
- The F1 repository is the authoritative current forensic branch. The audited core files `ParadoxEngine`, `ForceModel`, `MoveClassifier`, `ContradictionDetector`, `MapRevisionEngine`, `LiveAdapter`, `types`, `OracleService`, and `useOracle` are byte-identical between Old and F1 at the audited paths.
- `PredictionMap` differs only by F1 forensic tracing and exception instrumentation; its prediction and revision logic is preserved (`diff` shows the added `ForensicTrace` import, input/result/exception events, and a try/catch wrapper).
- `App.tsx` differs because F1 adds instrumentation and the current decision boundary; source differences alone are not treated as causal without runtime evidence.
- The version-examination repository is derived analytical documentation. Its README explicitly states that it does not replace the two evidence repositories and that source/APK/comparison differences must not be presented as causal without runtime evidence (`grimchess-version-examination/README.md:1–3, 14–33`).

## Missing inputs and unresolved semantics

1. The source does not establish that prediction probability is calibrated probability; it is a numeric blend of engine-derived weights and stored priors.
2. No production caller consumes PredictionMap probabilities to select a candidate.
3. Historical map records/priors are not shown as a complete preserved dataset for the frozen Order 4/5 panel.
4. MapRevisionEngine validation metrics (`triggerGain`, `relatedGain`, `retentionLoss`, `distractorLoss`) are supplied from outside and are not derivable from one immutable candidate snapshot.
5. Contradiction detection requires an observed move and after-evaluation, so pre-decision relocation would require semantic invention.
6. No source evidence demonstrates a historical module output entering the actual Stockfish move-application call before it is applied.

## Answer to the final research question

**No historical module is supported by preserved evidence as a fully defensible, already documented pre-decision external architecture over the fixed Stockfish candidate set.** PredictionMap is the strongest partial candidate because its input contract includes the candidate set and its output assigns candidate-level probabilities. But its historical caller chain stops at prediction/support and does not show candidate selection. All other audited modules are post-decision analysis, state update, narration, or require missing sequential/validation state.
