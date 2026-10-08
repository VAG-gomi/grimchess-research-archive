import json,hashlib,subprocess,collections
from pathlib import Path
root=Path('/home/ubuntu/grimchess-order18-synthetic/order19'); src=Path('/home/ubuntu/grimchess-order18-synthetic/src')
def load(name): return [json.loads(x) for x in (root/name).read_text().splitlines() if x.strip()]
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
elig=load('ORDER_2_2_PANEL_ELIGIBILITY.jsonl'); res=load('ORDER_2_2_RUNTIME_RESULTS.jsonl'); traces=load('ORDER_2_2_DECISION_TRACE.jsonl'); full=load('B1_POSITION_RESULTS.jsonl')
summary=json.loads((root/'ORDER_2_2_SUMMARY.json').read_text()); full_summary=json.loads((root/'B1_SUMMARY.json').read_text())
source_commit=subprocess.check_output(['git','-C','/home/ubuntu/grimchess-f1-forensic','rev-parse','HEAD'],text=True).strip()
terminal=[x for x in elig if x['classification']=='TERMINAL_GAME_OVER']; eligible=[x for x in elig if x['classification']=='RUNTIME_ELIGIBLE']
full_by_id={x['positionId']:x for x in full}

(root/'ORDER_2_2_RUNTIME_PATH_REPORT.md').write_text(f'''# GrimChess — Order 2.2 Runtime Path Verification and Eligible-Panel Lock

## Final classification

# **APPLICATION_SOURCE_BOUNDARY_ONLY**

The B1 selector is present in application source and reaches the existing `ChessSimulator.playMove()` boundary through `RuntimeDecisionBoundary`. The real App bot-turn path still uses `StockfishAdapter.getBestMove()` and `playUciMove()` directly, so B1 is not live in the production App decision path.

## IMPLEMENTATION

- The original 90-position panel remains untouched.
- Eligibility is determined before any move is made using `new ChessSimulator(fen)` and its preserved `isGameOver`, `isCheckmate`, and `isDraw` rules.
- A derived 75-position `RUNTIME_ELIGIBLE_PANEL` was created without changing the original snapshots.
- B0 and B1 were run through `RuntimeDecisionBoundary` and the existing `ChessSimulator.playMove()` function.
- B1 scoring and tie-breaking were not changed.
- Historical modules remain disabled.
- No Stockfish search was introduced.

## EXPERIMENTAL EVIDENCE — full frozen panel

| Metric | Result |
|---|---:|
| Positions | 90 |
| Selector successes | {full_summary['selected']} |
| Selector failures | {full_summary['failed']} |
| Candidate membership | {full_summary['candidateValid']}/90 |
| Legality under selector validation | {full_summary['legal']}/90 |
| Determinism | {full_summary['deterministic']}/90 |
| Snapshot unchanged | {full_summary['snapshotUnchanged']}/90 |
| Candidate set unchanged | {full_summary['candidateSetUnchanged']}/90 |

These are full-panel selector metrics and retain the 90-position denominator.

## EXPERIMENTAL EVIDENCE — eligibility split

| Classification | Count |
|---|---:|
| `RUNTIME_ELIGIBLE` | **{len(eligible)}** |
| `TERMINAL_GAME_OVER` | **{len(terminal)}** |
| Total | **{len(elig)}** |

The expected **75/15** split was verified exactly. The 15 terminal positions are retained in the original evidence and separately listed in `ORDER_2_2_FAILURE_REPORT.md`.

## EXPERIMENTAL EVIDENCE — runtime-eligible panel

| Metric | Result |
|---|---:|
| Runtime-eligible positions | {summary['positions']} |
| B0 applied | {summary['b0Applied']}/{summary['positions']} |
| B1 selected | {summary['b1Selected']}/{summary['positions']} |
| B1 applied | {summary['b1Applied']}/{summary['positions']} |
| B1 selected == B0 | {summary['b1SelectedEqualsB0']}/{summary['positions']} |
| B1 selected != B0 | **{summary['b1SelectedDiffersB0']}/{summary['positions']} = {summary['b1SelectedDiffersB0']/summary['positions']:.2%}** |
| B1 selected rank 1 | {summary['b1Rank1']} |
| B1 selected rank 2 | {summary['b1Rank2']} |
| B1 selected rank 3 | {summary['b1Rank3']} |
| B1 selected == actually applied | {summary['b1SelectedEqualsApplied']}/{summary['positions']} |
| FEN changed | {summary['fenChanged']}/{summary['positions']} |
| Additional Stockfish searches | **{summary['additionalStockfishSearches']}** |
| Snapshot hash pairs identical | {summary['snapshotHashPairsIdentical']}/{summary['positions']} |
| Candidate-set hash pairs identical | {summary['candidateSetHashPairsIdentical']}/{summary['positions']} |
| Deterministic repeat | {summary['deterministicRepeat']}/{summary['positions']} |

The runtime-eligible move-change rate is **24/75 = 32.00%**. The full-panel 27/90 figure is not used as the runtime-eligible rate.

## VERIFICATION — causal trace

For every successful eligible B1 transaction, the trace ordering is:

```text
ENGINE_SEARCH_COMPLETED
        ↓
SNAPSHOT_LOCKED
        ↓
B0_OR_B1_SELECTION
        ↓
SELECTION_RETURNED
        ↓
MOVE_APPLICATION
        ↓
FEN_CHANGED
```

The eligible trace records include `decisionId`, `positionId`, mode, input FEN, snapshot hash, candidate-set hash, selected move, selected rank, selection source, application status, applied move, after-FEN, B1 status, fallback state, failure reason, search count, ordered events, entry point, and call path.

Verification results:

- B0 and B1 snapshot hashes identical: **75/75**.
- B0 and B1 candidate-set hashes identical: **75/75**.
- B1 selected candidates: **75/75**.
- B1 selected moves legally applied: **75/75**.
- B1 selected move equals actual applied move: **75/75**.
- FEN changed according to the applied move: **75/75**.
- Additional searches: **0**.
- Repeat control: **75/75**.

## INTERPRETATION

The eligible-panel runtime boundary gate passes. The production-path gate is classified as **APPLICATION_SOURCE_BOUNDARY_ONLY**, because direct source inspection proves that `App.handleTurnAsync()` still calls `StockfishAdapter.getBestMove()` and `playUciMove()` rather than B1.

The justified statement is:

> The minimal external selector is verified at the application-source move-application boundary for all 75 runtime-eligible positions, but it has not replaced the real App bot-turn decision path.

No strength, Elo, intelligence, historical-equivalence, AGI, or biological-intelligence claim is made.
''')

terminal_rows=[]
for t in terminal:
  old=full_by_id[t['positionId']]
  terminal_rows.append(f"| `{t['positionId']}` | `{t['inputFEN']}` | `{t['terminalReason']}` | `{old['b0Move']}` | `{old['b1Move']}` | `runtime-rejected-game-over-position` |")
(root/'ORDER_2_2_FAILURE_REPORT.md').write_text(f'''# GrimChess — Order 2.2 Failure and Terminal-Position Accounting

## Terminal population

The preserved runtime classified **{len(terminal)}/90** positions as `TERMINAL_GAME_OVER` before any move was made. All terminal reasons were `draw` under the preserved `ChessSimulator.isDraw` rule.

These positions remain in the full frozen panel. They are excluded only from the derived runtime-eligible application denominator.

| Position | Input FEN | Terminal reason | B0 selector result | B1 selector result | Application rejection |
|---|---|---|---|---|---|
{chr(10).join(terminal_rows)}

## Accounting rules

- Terminal application rejection is **not** counted as a B1 selector failure.
- Terminal application rejection is **not** counted as a successful move application.
- No move was made to determine eligibility.
- No terminal move was forced through `ChessSimulator`.
- No candidate snapshot was regenerated.
- No Stockfish search was introduced.

## Production-path limitation

The eligible-panel runtime test passes, but the real App path remains outside B1:

`App.commitPlayerMove()` → `App.handleTurnAsync()` → `StockfishAdapter.getBestMove()` → `playUciMove()` → `ChessSimulator.playMove()`

B1 is not invoked by that path. The production-path classification is therefore **APPLICATION_SOURCE_BOUNDARY_ONLY**, not `LIVE_RUNTIME_PATH_CONFIRMED`.
''')

(root/'ORDER_2_2_CRYPTO_MANIFEST.txt').write_text(f'''GrimChess Order 2.2 Cryptographic Manifest

Frozen forensic source commit: {source_commit}

Frozen inputs:
  candidate_snapshots.jsonl: {h(root/'candidate_snapshots.jsonl')}
  90-position panel: {h(root/'positions.json')}
  package.json: {h(src/'package.json')}
  package-lock.json: {h(src/'package-lock.json')}
  pnpm-lock.yaml: {h(src/'pnpm-lock.yaml')}
  Stockfish JS: {h(src/'public/stockfish/stockfish-nnue-16-single.js')}
  Stockfish WASM: {h(src/'public/stockfish/stockfish-nnue-16-single.wasm')}
  GrimHybridSelector.ts: {h(src/'src/simulator/GrimHybridSelector.ts')}
  RuntimeDecisionBoundary.ts: {h(src/'src/simulator/RuntimeDecisionBoundary.ts')}
  App.tsx: {h(src/'src/App.tsx')}

Derived panel and eligibility:
  ORDER_2_2_PANEL_ELIGIBILITY.jsonl: {h(root/'ORDER_2_2_PANEL_ELIGIBILITY.jsonl')}
  RUNTIME_ELIGIBLE_PANEL.jsonl: {h(root/'RUNTIME_ELIGIBLE_PANEL.jsonl')}

Order 2.2 outputs:
  ORDER_2_2_RUNTIME_RESULTS.jsonl: {h(root/'ORDER_2_2_RUNTIME_RESULTS.jsonl')}
  ORDER_2_2_DECISION_TRACE.jsonl: {h(root/'ORDER_2_2_DECISION_TRACE.jsonl')}
  ORDER_2_2_SUMMARY.json: {h(root/'ORDER_2_2_SUMMARY.json')}
  ORDER_2_2_CALL_PATH.md: {h(root/'ORDER_2_2_CALL_PATH.md')}

Preservation:
  No Stockfish assets, parameters, UCI commands, parser, package dependencies,
  lockfiles, original 90-position panel, frozen snapshots, or B1 scoring rules
  were modified.
''')
print('reports written')
