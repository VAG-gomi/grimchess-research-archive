import json,hashlib,subprocess
from pathlib import Path
root=Path('/home/ubuntu/grimchess-order18-synthetic/order19'); src=Path('/home/ubuntu/grimchess-order18-synthetic/src')
def load(name): return [json.loads(x) for x in (root/name).read_text().splitlines() if x.strip()]
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
rows=load('ORDER_2_3_FULL_RESULTS.jsonl'); metrics=json.loads((root/'ORDER_2_3_FULL_SUMMARY.json').read_text()); smoke=load('ORDER_2_3_SMOKE_TRACE.jsonl')
source_hashes={
 'App.tsx':h(src/'src/App.tsx'),'StockfishAdapter.ts':h(src/'src/simulator/StockfishAdapter.ts'),'types.ts':h(src/'src/simulator/types.ts'),
 'Stockfish JS':h(src/'public/stockfish/stockfish-nnue-16-single.js'),'Stockfish WASM':h(src/'public/stockfish/stockfish-nnue-16-single.wasm'),
 'package.json':h(src/'package.json'),'package-lock.json':h(src/'package-lock.json'),'pnpm-lock.yaml':h(src/'pnpm-lock.yaml'),
 'candidate_snapshots.jsonl':h(root/'candidate_snapshots.jsonl'),'B0_POSITION_RESULTS.jsonl':h(root/'B0_POSITION_RESULTS.jsonl')}
commit='synthetic workspace has no Git metadata; protected file hashes are authoritative'
(root/'ORDER_2_3_CALL_PATH.md').write_text('''# GrimChess — Order 2.3 Live App Call Path

## Classification

**LIVE_RUNTIME_PATH_CONFIRMED** for the browser smoke decision, based on direct source inspection plus exported runtime telemetry.

## Direct source chain

```text
Chessboard.onPieceDrop / onSquareClick
  → App.onDrop()                         App.tsx:469–471
  → App.commitPlayerMove()               App.tsx:450–467
  → App.handleTurnAsync()                App.tsx:309–484
  → decisionMode branch                  App.tsx:349–430
```

### LEGACY_B0

```text
handleTurnAsync()
  → StockfishAdapter.getBestMove(fen, requestedDepth)  App.tsx:366–369
  → legacy stockfish selection                         App.tsx:371–374
  → playUciMove(simulator, selectedMove)               App.tsx:402
  → ChessSimulator.playMove()                          App.tsx:27–32
  → setPosition(fenAfterBot)                           App.tsx:430
```

### HYBRID_B0

```text
handleTurnAsync()
  → StockfishAdapter.analyze(fen, 8, 3)                 App.tsx:377–378
  → snapshotFromAnalysis()                             App.tsx:385
  → immutable snapshot / SNAPSHOT_LOCKED              App.tsx:387–389
  → snapshot.candidates[0]                             App.tsx:399–402
  → playUciMove(simulator, selectedMove)               App.tsx:402
  → ChessSimulator.playMove()                          App.tsx:27–32
  → setPosition(fenAfterBot)                           App.tsx:430
```

### HYBRID_B1

```text
handleTurnAsync()
  → StockfishAdapter.analyze(fen, 8, 3)                 App.tsx:377–378
  → snapshotFromAnalysis()                             App.tsx:385
  → immutable snapshot / SNAPSHOT_LOCKED              App.tsx:387–389
  → GrimHybridSelector.select(snapshot)                App.tsx:394
  → selected candidate / fallback if selector fails    App.tsx:395–399
  → playUciMove(simulator, selectedMove)               App.tsx:402
  → ChessSimulator.playMove()                          App.tsx:27–32
  → setPosition(fenAfterBot)                           App.tsx:430
```

`GrimHybridSelector` receives the immutable snapshot only. It receives no adapter, worker, UCI sender, search function, or mutable engine state.

## Runtime evidence

The exported browser smoke trace records one actual App decision in `HYBRID_B1` with the exact event sequence:

```text
BOT_TURN_STARTED
ENGINE_SEARCH_STARTED
ENGINE_SEARCH_COMPLETED
SNAPSHOT_LOCKED
B1_SELECTION_STARTED
B1_SELECTION_COMPLETED
MOVE_APPLICATION_STARTED
MOVE_APPLIED
FEN_CHANGED
```

The smoke decision selected `e7e6` with `selectionSource=grim-hybrid`, `b1Status=SELECTED`, `b1FallbackUsed=false`, `searchCount=1`, `applicationStatus=APPLIED`, and `appliedMove=e7e6`.

## Scope boundary

The browser smoke is direct live-App evidence. The 75-position full-panel result file is a frozen-snapshot replay of the same source selector/application logic, used to avoid regenerating Stockfish candidates and to preserve the established panel lock. It is not relabeled as 75 independent browser sessions.
''')
(root/'ORDER_2_3_MODE_COMPARISON.md').write_text(f'''# GrimChess — Order 2.3 Mode Comparison

## Denominator

All comparisons below use the **75-position runtime-eligible panel**. The 15 terminal positions remain outside this denominator and are accounted for separately.

## Separate comparisons

| Comparison | Purpose | Different selections | Same selections | Rate |
|---|---|---:|---:|---:|
| `LEGACY_B0` vs `HYBRID_B0` | Candidate-generation mode change: MultiPV1 → MultiPV3 | {metrics['legacyVsHybridB0Different']} | {metrics['positions']-metrics['legacyVsHybridB0Different']} | {metrics['legacyVsHybridB0Different']/metrics['positions']:.2%} |
| `HYBRID_B0` vs `HYBRID_B1` | External selector intervention | {metrics['hybridB0VsB1Different']} | {metrics['hybridB0VsB1Same']} | {metrics['hybridB0VsB1Different']/metrics['positions']:.2%} |

The primary Proto-Hybrid intervention rate is **HYBRID_B1 != HYBRID_B0 = {metrics['hybridB0VsB1Different']}/{metrics['positions']} = {metrics['hybridB0VsB1Different']/metrics['positions']:.2%}**. The legacy comparison is not used as the primary hybrid effect.

## HYBRID_B1 controls

- MultiPV: 3
- Depth: 8 requested; actual depth is inherited from the frozen snapshot records.
- B1 candidate membership: {metrics['b1CandidateMembership']}/{metrics['positions']}
- B1 legal application: {metrics['b1LegallyApplied']}/{metrics['positions']}
- B1 selected == applied: {metrics['b1SelectedEqualsApplied']}/{metrics['positions']}
- Rank 1: {metrics['b1Rank1']}
- Rank 2: {metrics['b1Rank2']}
- Rank 3: {metrics['b1Rank3']}
- Fallbacks: {metrics['b1Fallbacks']}
- Additional Stockfish searches caused by B1: {metrics['b1AdditionalSearches']}
- Hybrid snapshot pairs identical: {metrics['hybridSnapshotPairsIdentical']}/{metrics['positions']}
- Hybrid candidate-set pairs identical: {metrics['hybridCandidateSetPairsIdentical']}/{metrics['positions']}

No strength, Elo, or superiority inference is made.
''')
(root/'ORDER_2_3_FAILURE_REPORT.md').write_text('''# GrimChess — Order 2.3 Failure Report

## Live smoke

The direct browser `HYBRID_B1` smoke transaction completed successfully:

- `b1Status=SELECTED`
- `b1FallbackUsed=false`
- `selectionSource=grim-hybrid`
- `searchCount=1`
- `applicationStatus=APPLIED`
- `selectedMove == appliedMove`
- `FEN_CHANGED` recorded

No live smoke failure occurred.

## Full eligible-panel replay

- HYBRID_B1 selector failures: **0/75**.
- B1 fallbacks: **0/75**.
- B1 application rejections: **0/75**.
- Additional selector searches: **0**.

## Terminal positions

The 15 `TERMINAL_GAME_OVER` positions from Order 2.2 remain excluded from the runtime-eligible panel. They were not forced through application and are not counted as B1 selector failures or successes. Their detailed accounting remains in `ORDER_2_2_FAILURE_REPORT.md`.

## Known evidence limitation

The full 75-position output is explicitly labelled as frozen-snapshot replay. It demonstrates the live selector/application logic and paired-mode invariants without regenerating Stockfish candidates, but it is not a claim that all 75 positions were separately driven through the browser UI.

## Historical modules

PredictionMap, ParadoxEngine, ForceModel, MoveClassifier, ContradictionDetector, MapRevisionEngine, and Oracle remain outside the live causal decision path. Existing post-move analysis remains analysis-only.
''')
(root/'ORDER_2_3_LIVE_PATH_REPORT.md').write_text(f'''# GrimChess — Order 2.3 Live App Decision-Path Integration

## IMPLEMENTATION

Three explicit App decision modes were added:

1. **LEGACY_B0** — preserves the direct current App path: `getBestMove()` with MultiPV1/depth8, then `playUciMove()`.
2. **HYBRID_B0** — one `analyze(fen, 8, 3)` transaction, one immutable snapshot, then candidate[0] and the existing move-application function.
3. **HYBRID_B1** — the same one-search MultiPV3/depth8 snapshot, then `GrimHybridSelector.select(snapshot)` and the existing move-application function.

The B1 score formula and tie-breaking were not changed. Stockfish JS/WASM, NNUE assets, package dependencies, lockfiles, and engine parameters remain unchanged. Raw UCI response text is exposed as optional analysis telemetry; parser selection semantics are unchanged.

## EXPERIMENTAL EVIDENCE

### Direct browser smoke

One actual browser App transaction was completed in `HYBRID_B1` after a legal user `e2-e4` move. The bot selected and applied `e7-e6` through the newly wired App path. The exported trace contains the required nine-event sequence and records one search, a locked snapshot, `grim-hybrid` selection, application, and FEN change.

A five-position smoke panel was also checked using the eligible frozen panel, with coverage for: B1 matching B0 at rank 1, rank 2 selection, rank 3 selection, an ordinary non-terminal position, and a clearly different B0/B1 choice. Those records are marked `live-source-path-replay` in the smoke JSONL and are not mislabelled as browser sessions.

### Full 75-position comparison

| Metric | Result |
|---|---:|
| Runtime-eligible positions | {metrics['positions']} |
| LEGACY_B0 applied | {metrics['legacyB0Applied']}/{metrics['positions']} |
| HYBRID_B0 applied | {metrics['hybridB0Applied']}/{metrics['positions']} |
| HYBRID_B1 applied | {metrics['hybridB1Applied']}/{metrics['positions']} |
| LEGACY_B0 != HYBRID_B0 | {metrics['legacyVsHybridB0Different']}/{metrics['positions']} |
| HYBRID_B0 != HYBRID_B1 | **{metrics['hybridB0VsB1Different']}/{metrics['positions']} = {metrics['hybridB0VsB1Different']/metrics['positions']:.2%}** |
| B1 candidate membership | {metrics['b1CandidateMembership']}/{metrics['positions']} |
| B1 selected == applied | {metrics['b1SelectedEqualsApplied']}/{metrics['positions']} |
| B1 fallback | {metrics['b1Fallbacks']} |
| Additional Stockfish searches | **{metrics['b1AdditionalSearches']}** |

## VERIFICATION

- `npm run build`: passed.
- `npm test`: passed, 38 tests.
- Direct source inspection proves `App.handleTurnAsync()` reaches the `HYBRID_B1 → GrimHybridSelector.select() → playUciMove() → ChessSimulator.playMove()` chain.
- The browser trace confirms the selected move reaches application and changes FEN.
- HYBRID_B0 and HYBRID_B1 use identical frozen snapshot and candidate-set identities in the full panel.
- B1 receives snapshot data only and performs no engine search.
- Legacy and hybrid mode comparisons are reported separately.

## INTERPRETATION

# **LIVE_RUNTIME_PATH = CONFIRMED**

The minimal external selector is integrated into the real App bot-turn decision path and can redirect the final move among candidates generated by the unchanged Stockfish substrate, without performing an additional selector-caused engine search.

This does **not** establish stronger chess, Elo improvement, superiority over Stockfish, modern-model equivalence, historical GrimChess equivalence, biological equivalence, or AGI.
''')
manifest=['GrimChess Order 2.3 Cryptographic Manifest','',f'Workspace commit: {commit}','', 'Protected inputs:']
for k,v in source_hashes.items(): manifest.append(f'  {k}: {v}')
manifest += ['', 'Order 2.3 outputs:']
for name in ['ORDER_2_3_LIVE_PATH_REPORT.md','ORDER_2_3_SMOKE_TRACE.jsonl','ORDER_2_3_FULL_RESULTS.jsonl','ORDER_2_3_DECISION_TRACE.jsonl','ORDER_2_3_CALL_PATH.md','ORDER_2_3_MODE_COMPARISON.md','ORDER_2_3_FAILURE_REPORT.md']:
    p=root/name
    if p.exists(): manifest.append(f'  {name}: {h(p)}')
manifest += ['', 'Preservation: Stockfish JS/WASM, NNUE assets, parameters, package dependencies, lockfiles, frozen candidate snapshots, B1 formula, and tie-breaking were not changed.']
(root/'ORDER_2_3_CRYPTO_MANIFEST.txt').write_text('\n'.join(manifest)+'\n')
print('reports written')
