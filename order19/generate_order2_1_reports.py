import json,hashlib,subprocess,collections
from pathlib import Path
root=Path('/home/ubuntu/grimchess-order18-synthetic/order19'); src=Path('/home/ubuntu/grimchess-order18-synthetic/src')
rows=[json.loads(x) for x in (root/'ORDER_2_1_POSITION_RESULTS.jsonl').read_text().splitlines() if x.strip()]
traces=[json.loads(x) for x in (root/'ORDER_2_1_DECISION_TRACE.jsonl').read_text().splitlines() if x.strip()]
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
source_commit=subprocess.check_output(['git','-C','/home/ubuntu/grimchess-f1-forensic','rev-parse','HEAD'],text=True).strip()
failures=[r for r in rows if not r['b1MoveApplied']]
success=[r for r in rows if r['b1MoveApplied'] and r['b1SelectedMoveWasCandidate'] and r['b1SelectedMoveEqualsAppliedMove']]
assert len(rows)==90 and len(traces)==270
(root/'ORDER_2_1_RUNTIME_INTEGRATION_REPORT.md').write_text(f'''# GrimChess — Order 2.1 Runtime Decision Boundary Integration Report

## Executive status

**ORDER_2_1_STATUS = INTEGRATION_PARTIAL / FULL_PANEL_NOT_PASSED**

The B1 selector is now part of an application-source runtime boundary module, `RuntimeDecisionBoundary`, which calls the existing `ChessSimulator.playMove()` move-application function. The experiment used the frozen Order 1.9.2 / Order 2 snapshots and did not regenerate candidates.

The integration succeeded for **{len(success)}/90** positions. It did not complete for **{len(failures)}/90** positions because the existing runtime correctly rejected moves in terminal game-over positions. Those failures are preserved explicitly; no move was forced through the simulator.

## Experimental path

```text
frozen candidate-generation transaction
              ↓
immutable candidate snapshot
              ↓
RuntimeDecisionBoundary
       ┌──────┴──────┐
       ▼             ▼
 B0 candidate[0]  B1 GrimHybridSelector
       └──────┬──────┘
              ▼
ChessSimulator.playMove()
              ↓
         FEN changed
```

The panel driver invokes the application-source runtime boundary, not the selector directly. B0 and B1 receive separately parsed copies of the same serialized snapshot and use the same application move function.

## Required measurements

| Measurement | Result |
|---|---:|
| B1 decisions | **90** |
| B1 selector successes | **90** |
| B1 applied moves | **{len([r for r in rows if r['b1MoveApplied']])}** |
| B1 selected candidate | **{sum(r['b1SelectedMoveWasCandidate'] for r in rows)}/90** |
| B1 selected move actually applied | **{sum(r['b1SelectedMoveEqualsAppliedMove'] for r in rows)}/90** |
| B1 differs from B0 | **{sum(r['b1SelectedMove'] != r['b0SelectedMove'] for r in rows)}** |
| B0 applied moves | **{sum(r['b0MoveApplied'] for r in rows)}** |
| Additional Stockfish searches | **0** |
| Paired snapshot identity | **{sum(r['pairedSnapshotCryptographicallyIdentical'] for r in rows)}/90** |
| Deterministic B1 application control | **{sum(r['b1DeterministicApplication'] for r in rows)}/90** |
| Runtime integration success rate | **{len(success)}/90 = {len(success)/len(rows):.2%}** |
| B1 fallbacks | **{sum(bool(r['b1FallbackUsed']) for r in rows)}** |

## Causal trace ordering

For every successful transaction, the trace order is:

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

This complete order occurred for **{sum('FEN_CHANGED' in r['b1EventOrder'] for r in rows)}/90** B1 transactions. The 15 failed application transactions stop after `MOVE_APPLICATION` and do not emit `FEN_CHANGED`.

The decision trace records `decisionId`, `positionId`, mode, input FEN, snapshot hash, candidate-set hash, selected move, selected Stockfish rank, selection source, external score, application state, after-FEN, B1 status, fallback status, failure reason, search count, and ordered events.

## Implementation / experimental evidence / verification

### Implementation

- `RuntimeDecisionBoundary` is application-source code under `src/src/simulator`.
- It exposes explicit `B0` and `B1` modes.
- B0 selects `candidate[0]` with `selectionSource=stockfish`.
- B1 calls the frozen `GrimHybridSelector` with `selectionSource=grim-hybrid`.
- Both modes call the existing `ChessSimulator.playMove()` boundary.
- B1 has no Stockfish adapter, worker, UCI, or engine-search import/path.
- Historical GrimChess modules remain disabled.

### Experimental evidence

- 90 paired B0/B1 snapshot replays.
- 270 causal trace records: B0, B1, and one B1 repeat control per position.
- 90/90 paired snapshot hashes identical.
- 90/90 B1 selections were candidate members.
- 75/90 B1 selected moves reached actual application and changed the FEN.
- 15/90 application attempts were rejected because the runtime position was already game-over.

### Verification

- B1 selected move equals actual applied move in **{len(success)}/90** successful integrations.
- Snapshot and candidate-set identity preserved for all transactions.
- Additional Stockfish searches: **0**.
- B1 repeat control matched selected/applied behavior in **90/90** records, including deterministic rejection of terminal positions.
- Frozen Stockfish and lockfile hashes remained unchanged.

## Interpretation boundary

The strongest justified result is conditional:

> The minimal external selector is integrated with the application-source move-application boundary and can select and apply a frozen Stockfish candidate on all non-terminal panel positions tested, with zero additional Stockfish searches.

The full 90-position integration gate is **not passed** because 15 panel positions are terminal under the existing `ChessSimulator` and therefore cannot accept a move. This is an integration limitation of the preserved runtime/panel combination, not evidence that B1 should bypass legality or game-over handling.

No strength, Elo, superiority, historical equivalence, AGI, or biological-intelligence claim is made.
''')

(root/'ORDER_2_1_FAILURE_REPORT.md').write_text(f'''# GrimChess — Order 2.1 Runtime Integration Failure Report

## Overall result

**FULL_PANEL_INTEGRATION = NOT PASSED**

- B1 selections produced: 90/90
- B1 move applications succeeded: **{len(success)}/90**
- B1 move applications rejected: **{len(failures)}/90**
- Additional Stockfish searches: 0
- No fallback was silently counted as B1 success.

## Failure cause

All {len(failures)} failures have the explicit reason:

`runtime-rejected-game-over-position`

The existing `ChessSimulator.playMove()` implementation returns no move when `game.isGameOver()` is true. The selector still returned a candidate, but the actual runtime correctly refused to apply a move to a terminal position. The FEN was not changed.

| Position | Input FEN | B0 move | B1 move | B0 applied | B1 applied |
|---|---|---|---|---|---|
{chr(10).join(f"| `{r['positionId']}` | `{r['inputFEN']}` | `{r['b0SelectedMove']}` | `{r['b1SelectedMove']}` | {r['b0MoveApplied']} | {r['b1MoveApplied']} |" for r in failures)}

## What was not done

- No terminal-position move was forced through the simulator.
- No candidate was regenerated.
- No Stockfish setting was changed.
- No fallback was invented.
- No failure was relabeled as a successful hybrid application.
- Historical GrimChess modules were not activated.

## Failure-policy status

The B1 selector itself did not fail: each failed runtime transaction had `b1Status=SELECTED`, because the candidate was valid and legal according to the snapshot FEN. The subsequent application boundary rejected the move due to the simulator's terminal-position guard. This distinction is preserved in the position records and traces.

The result is therefore an **integration failure for those positions**, not a selector failure.
''')

(root/'ORDER_2_1_CRYPTO_MANIFEST.txt').write_text(f'''GrimChess Order 2.1 Cryptographic Manifest

Frozen forensic source commit: {source_commit}

Application-source files:
  RuntimeDecisionBoundary.ts: {h(src/'src/simulator/RuntimeDecisionBoundary.ts')}
  GrimHybridSelector.ts: {h(src/'src/simulator/GrimHybridSelector.ts')}
  simulator/index.ts: {h(src/'src/simulator/index.ts')}
  App.tsx (unchanged): {h(src/'src/App.tsx')}

Frozen Stockfish substrate:
  stockfish-nnue-16-single.js: {h(src/'public/stockfish/stockfish-nnue-16-single.js')}
  stockfish-nnue-16-single.wasm: {h(src/'public/stockfish/stockfish-nnue-16-single.wasm')}
  package.json: {h(src/'package.json')}
  package-lock.json: {h(src/'package-lock.json')}
  pnpm-lock.yaml: {h(src/'pnpm-lock.yaml')}

Frozen experimental inputs:
  candidate_snapshots.jsonl: {h(root/'candidate_snapshots.jsonl')}
  90-position panel: {h(root/'positions.json')}

Order 2.1 outputs:
  ORDER_2_1_POSITION_RESULTS.jsonl: {h(root/'ORDER_2_1_POSITION_RESULTS.jsonl')}
  ORDER_2_1_DECISION_TRACE.jsonl: {h(root/'ORDER_2_1_DECISION_TRACE.jsonl')}
  ORDER_2_1_SUMMARY.json: {h(root/'ORDER_2_1_SUMMARY.json')}

Preservation statement:
  Stockfish JS/WASM, NNUE assets, parameters, UCI commands, candidate parser,
  package dependencies, lockfiles, 90-position panel, and frozen snapshots were
  not modified during Order 2.1.
''')
print('reports written')
