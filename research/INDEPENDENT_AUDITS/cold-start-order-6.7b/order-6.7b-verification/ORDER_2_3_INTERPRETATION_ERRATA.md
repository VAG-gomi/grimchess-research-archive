# Errata — Order 2.3 interpretation (cold-start validation correction)

**Order:** 6.7B — Independent Recovery Verification and Cold-Start Discrepancy Correction
**Date:** 2026-10-09
**Status:** correction/supplement; the original cold-start deliverables are preserved unmodified on the separate local branch `reconstruction/cold-start-validation` and are not altered by this file.
**Evidence labels:** OBSERVED = directly read/computed; INFERRED = reasoned from cited evidence; UNKNOWN = could not be established.

## Original finding (preserved verbatim)

«B1 was deliberately not wired into the app as a live decision path.»

## Why a correction was required

The sentence conflicts with the preserved Order 2.3 report, which classified its browser smoke transaction as `LIVE_RUNTIME_PATH_CONFIRMED` (OBSERVED: `order19/ORDER_2_3_LIVE_PATH_REPORT.md`). Independent inspection shows the two statements are about **different builds**, and the verbatim sentence, read as a claim about Order 2.3's experiment build, is factually wrong.

## Corrected record

### A. Source-level integration

**OBSERVED — the Order 2.3 instrumented experiment build DOES wire B1 into the real app bot-turn path.** Frozen source `src/src/App.tsx` (byte-identical to `research/SYNTHETIC_WORKSPACE/src/src/App.tsx`; SHA-256 `20e380e089d3b63c5aa55b465ec54122846e04270a5a0a2a2a21a96fdc23afc1`, pinned in `order19/ORDER_2_3_CRYPTO_MANIFEST.txt` and identically in `research/MANIFESTS/ORDER_2_3_CRYPTO_MANIFEST.txt`):

- `:37` — `type AppDecisionMode = 'LEGACY_B0' | 'HYBRID_B0' | 'HYBRID_B1';`
- `:128` — `decisionMode` state defaults to `'LEGACY_B0'`; `:609` — UI mode picker offers all three modes
- `:309` — `handleTurnAsync` — the bot-turn entry point (reached from `onDrop` → `commitPlayerMove`, `:556–558`, `:537`)
- `:353` — `const isLegacy = decisionMode === 'LEGACY_B0';` — the decision-mode branch (`:349–430`)
- `:375–380` — non-legacy branch: `const hybridMode = decisionMode === 'HYBRID_B1' ? 'B1' : 'B0'; const selector = new GrimHybridSelector(); … const result = selector.select(snapshot);` (selector class at `src/src/simulator/GrimHybridSelector.ts`)
- `:398` — `const applied = playUciMove(simulator, selectedMove);` (`playUciMove` defined at `:20`) → `ChessSimulator.playMove()` → `:411` `setPosition(fenAfterBot)`

**OBSERVED — the original/recovered app sources do NOT wire B1.** Zero occurrences of the string `GrimHybridSelector` in either `research/SOURCE_SNAPSHOTS/grimchess-f1-forensic/1d09c9a0efa27c0a61f97cf345ac8c909419d5fa/src/src/App.tsx` or `research/SOURCE_SNAPSHOTS/grimchess-old-forensic/648d2df1ae1b75323b52ad56906b4ef487307f18/recovered-source/grimchess-mobile/src/App.tsx`. The Order 2.3 report itself states the wiring was researcher instrumentation: "Three explicit App decision modes were added" (`order19/ORDER_2_3_LIVE_PATH_REPORT.md`, Implementation section).

So: the original app's developers never wired B1 (the cold-start sentence is true of the original app); the Order 2.x researchers added the HYBRID_B1 path themselves as the experiment (the sentence is false of the Order 2.3 build).

### B. Direct browser evidence

**OBSERVED — exactly ONE direct browser transaction.** `order19/ORDER_2_3_SMOKE_TRACE.jsonl` (15 lines): lines 0–9 form a single transaction (`decisionId: "DEC-000001"`, `sessionId: 2`, `mode: "HYBRID_B1"`) with the nine-event sequence BOT_TURN_STARTED → ENGINE_SEARCH_STARTED → ENGINE_SEARCH_COMPLETED → SNAPSHOT_LOCKED → B1_SELECTION_STARTED → B1_SELECTION_COMPLETED → MOVE_APPLICATION_STARTED → MOVE_APPLIED → FEN_CHANGED → LIVE_DECISION_COMPLETED. Distinguishing fields: `inputFEN: "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq - 0 1"` (after the user's e2-e4), `selectedMove: "e7e6"`, `selectionSource: "grim-hybrid"`, `b1Status: "SELECTED"`, `b1FallbackUsed: false`, `searchCount: 1`, `applicationStatus: "APPLIED"`, `appliedMove: "e7e6"`. Corroborated in `order19/ORDER_2_3_DECISION_TRACE.jsonl` with the explicit provenance marker `"traceSource":"browser-live-App"`. Lines 10–14 are five `SMOKE_PANEL_RESULT` records tagged `evidenceClass: "live-source-path-replay"` — explicitly not browser sessions.

### C. Frozen-panel replay

**OBSERVED — the 75-position result is frozen-snapshot replay, not 75 browser sessions.** All 75 records of `order19/ORDER_2_3_FULL_RESULTS.jsonl` carry `executionBasis: "frozen candidate snapshot replay through the live App selector/application logic; actual browser path smoke-tested separately"`. Summary (`order19/ORDER_2_3_FULL_SUMMARY.json`): HYBRID_B0≠HYBRID_B1 in 24/75 (32.00%); B1 candidate membership 75/75; B1 selected == applied 75/75; B1 fallback 0; additional Stockfish searches 0.

### D. Performance evidence

**OBSERVED — none exists, and every relevant report explicitly disclaims it.** `order19/ORDER_2_3_LIVE_PATH_REPORT.md:52`: "This does **not** establish stronger chess, Elo improvement, superiority over Stockfish…"; `order19/ORDER_2_RESULT.md:39`: "The experiment does not run games against opponents."; `order19/ORDER_3_BEHAVIOURAL_CHARACTERISATION.md:111,117–119`: the heuristic's move-redirection observations "must not be treated as a strength claim."

**INFERRED — causal behavioural effect IS established** (B1 deterministically redirects 24/75 moves with byte-identical snapshots, 0 fallbacks, 0 extra searches); **strength improvement is UNKNOWN** — no game, opponent, or Elo evidence exists anywhere in the preserved record.

## Reconciliation

The conflict is an artifact of reference, not of evidence: the cold-start sentence used "the app" to mean the recovered/original app, while Order 2.3's `LIVE_RUNTIME_PATH_CONFIRMED` classification used "App" to mean the Order-2.3 instrumented build. Both documents' underlying facts are mutually consistent once the two builds are disambiguated. The genuine correction is that the cold-start sentence, standing alone, invites the false reading that Order 2.3's browser smoke transaction ran on an unwired path — it did not.

## Gate A reassessment

**VERDICT UNCHANGED — PASS.** The correction disambiguates which build "the app" refers to; it does not alter the validation's substantive findings. The cold-start report already recorded the load-bearing facts — the live-path claim resting on n=1 direct browser transaction, the frozen-snapshot-replay basis of the panel, and the absence of any strength evidence — and no gate conclusion (including Gate C FAIL) depended on the imprecise sentence. This errata is appended for precision, not for verdict change.

## Provenance

Source inspection of the frozen `App.tsx` pinned by the Order 2.3 crypto manifest; zero-occurrence grep over both original forensic snapshots; event-by-event reading of `ORDER_2_3_SMOKE_TRACE.jsonl` (15 lines) and `ORDER_2_3_DECISION_TRACE.jsonl`; `executionBasis` census over all 75 lines of `ORDER_2_3_FULL_RESULTS.jsonl`; verbatim scope-boundary texts in `order19/ORDER_2_3_LIVE_PATH_REPORT.md` and `order19/ORDER_2_3_CALL_PATH.md` (archived copies under `research/MANIFESTS/` byte-identical). No files modified during this investigation.
