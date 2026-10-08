# ORDER 6 — Historical GrimChess Call Graph

## Historical Old/F1 decision path

```text
user move applied
  │
  ├─ fenBefore / fenAfterPlayer captured
  │
  ├─ StockfishAdapter.getBestMove(fenAfterPlayer, depth)
  │      old App.tsx:246–250
  │      F1 App.tsx:293–302
  │
  ├─ playUciMove(simulator, immediate.move)
  │      old App.tsx:250–253
  │      F1 App.tsx:302–313
  │
  └─ queued analysis after bot reply
         │
         ├─ analyze(fenBefore, depth 8, MultiPV 3)
         ├─ getBestMove(fenAfterPlayer, depth 10)
         ├─ candidatesFromAnalysis(...)
         ├─ ParadoxEngine.beginPosition(...) if no existing prediction
         │      PredictionMap.predict(FEN, features, candidates)
         ├─ ParadoxEngine.observeMove(predictionId, observed player uci, evalBefore, evalAfter)
         │      ContradictionDetector.detect(...)
         │      MapRevisionEngine.propose(...)
         ├─ MoveClassifier.classifyFromEngineAnalyses(...)
         ├─ ForceModel.clone().apply(classification)
         ├─ optionally beginPosition(next bot-reply FEN, next candidates)
         └─ Oracle.speak(...) / API narration
```

**Decision boundary finding:** In Old and F1, the bot move is obtained and applied before the PredictionMap/Paradox/Classifier/Force/Oracle pipeline executes. The historical modules are therefore not shown to influence the immediate bot move.

## Current synthetic B1 path

```text
player move
  │
  ├─ fenAfterPlayer
  ├─ StockfishAdapter.analyze(fenAfterPlayer, depth 8, MultiPV 3)
  ├─ immutable snapshot locked
  ├─ LEGACY_B0: snapshot.candidates[0]
  │  or HYBRID_B1: GrimHybridSelector.select(snapshot)
  │                 B1 external score → rank → lexical UCI
  ├─ playUciMove(simulator, selectedMove)
  └─ queued historical analysis runs after application
```

Current source: `src/src/App.tsx:308–412` for the live decision path and `431–508` for queued analysis. This B1 path is the causal intervention established in Orders 2–5; it is not evidence that historical modules were causal.

## Module timing map

| Module | Historical source location | Position in graph |
|---|---|---|
| PredictionMap | `src/simulator/paradox/PredictionMap.ts:23–46` | Support prediction for a future observed move; no selector consumer |
| ParadoxEngine.beginPosition | `src/simulator/paradox/ParadoxEngine.ts:30–33` | Before a future observation; after the already-applied bot reply |
| ParadoxEngine.observeMove | `src/simulator/paradox/ParadoxEngine.ts:36–43` | Post-decision observed-move analysis |
| ContradictionDetector | `src/simulator/paradox/ContradictionDetector.ts:7–23` | Inside post-decision `observeMove` |
| MapRevisionEngine | `src/simulator/paradox/MapRevisionEngine.ts:5–22` | Inside post-decision contradiction/revision pipeline |
| MoveClassifier | `src/simulator/MoveClassifier.ts:58–70` | Queued post-move analysis |
| ForceModel | `src/simulator/ForceModel.ts:49–70` | State update after classification |
| Oracle | `src/simulator/OracleService.ts:29–87` | Narration after analysis |

## Historical caller evidence

- Old App initializes `ParadoxEngine` and `ForceModel` at `old src/App.tsx:157–163`.
- Old App calls `getBestMove` and applies the bot move at `old src/App.tsx:246–253`.
- Old App explicitly labels the subsequent work “Analysis is queued after the bot reply and never controls board input” at `old src/App.tsx:274–275`.
- F1 retains the same ordering, with forensic instrumentation, at `f1 src/src/App.tsx:290–345`.
- `MapRevisionEngine.validate()` is implemented and test-covered, but no production App call to `validateRevision()` was found.
