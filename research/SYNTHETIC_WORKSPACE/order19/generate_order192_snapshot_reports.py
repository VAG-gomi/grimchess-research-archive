import json, hashlib, collections
from pathlib import Path
from datetime import datetime, timezone
root=Path('/home/ubuntu/grimchess-order18-synthetic/order19')
rows=[json.loads(x) for x in (root/'B0_POSITION_RESULTS.jsonl').read_text().splitlines() if x.strip()]
by={(r['baselineMode'],r['positionId'],r['run']):r for r in rows}
summary=json.loads((root/'summary.json').read_text())
options=summary['uciOptions']
now=datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False)
def digest(x): return hashlib.sha256(canon(x).encode()).hexdigest()

def snapshot_from(r):
    return {
      'positionId':r['positionId'],'fen':r['fen'],'searchId':f"order19-b0exp-run1-{r['positionId']}",
      'depthRequested':r['requestedDepth'],'depthActual':r['actualDepth'],'multiPv':r['multipv'],
      'rawUciOutput':r['rawUciOutput'],
      'candidates':[{'uci':c['uci'],'stockfishRank':c['stockfishRank'],'scoreType':c['scoreType'],'score':c['score'],'pv':c['principalVariation']} for c in r['candidates']],
      'engineOptionState':options,'capturedAt':now,'captureBasis':'stored Order 1.9 B0-EXP run 1 transaction',
      'responseTimeMs':r['searchTiming']['responseTimeMs'],'nodes':r['nodes'],'nps':r['nps'],'seldepth':r['seldepth'],
      'workerSessionIdentifier':'order19-browser-harness-run1-unavailable'
    }

def selector_stockfish(s): return s['candidates'][0]['uci']
def selector_null(s): return s['candidates'][0]['uci']
results=[]; snapshots=[]
for pid in sorted({r['positionId'] for r in rows}):
    r=by[('B0-EXP',pid,1)]; s=snapshot_from(r); serialized=canon(s); h=digest(s)
    # Both selectors receive separately parsed copies of exactly the same serialized snapshot.
    a=json.loads(serialized); b=json.loads(serialized)
    before_a=digest(a); before_b=digest(b); ma=selector_stockfish(a); mb=selector_null(b); after_a=digest(a); after_b=digest(b)
    snaprec={**s,'candidateSnapshotHash':h,'serializedSnapshotHash':hashlib.sha256(serialized.encode()).hexdigest(),'snapshotHashBefore':h,'snapshotHashAfter':digest(s),'snapshotImmutable':h==digest(s)}
    snapshots.append(snaprec)
    f1=by[('B0-F1',pid,1)]
    results.append({'positionId':pid,'fen':r['fen'],'candidateSnapshotHash':h,'multiPv1BestMove':f1['parsedBestMove'],'multiPv3Candidate0':r['candidates'][0]['uci'],'multiPvEquivalent':f1['parsedBestMove']==r['candidates'][0]['uci'],'b0SelectorMove':ma,'nullSelectorMove':mb,'selectionSourceB0':'stockfish','selectionSourceNull':'null-control','selectorInputHashA':before_a,'selectorInputHashB':before_b,'snapshotHashBefore':h,'snapshotHashAfter':digest(s),'snapshotImmutable':h==digest(s) and before_a==after_a and before_b==after_b,'sameSnapshotSerializedInput':before_a==before_b,'depthRequested':r['requestedDepth'],'depthActual':r['actualDepth'],'multiPv':r['multipv']})
(root/'candidate_snapshots.jsonl').write_text('\n'.join(canon(x) for x in snapshots)+'\n')
(root/'PAIRED_CANDIDATE_RESULTS.jsonl').write_text('\n'.join(canon(x) for x in results)+'\n')
eq=sum(x['multiPvEquivalent'] for x in results); shift=len(results)-eq
assert all(x['b0SelectorMove']==x['nullSelectorMove'] for x in results)
assert all(x['snapshotImmutable'] and x['sameSnapshotSerializedInput'] for x in results)

(root/'PAIRED_CANDIDATE_SNAPSHOT_REPORT.md').write_text(f'''# GrimChess — Paired Candidate Snapshot Report (Order 1.9.2)

## Status

**CANDIDATE_SNAPSHOT_LOCKED**

This control uses one stored B0-EXP Stockfish transaction per position from Order 1.9 run 1. No second Stockfish search is performed for the paired selector comparison.

## Frozen classification

| Item | Locked value |
|---|---|
| Environment | `SYNTHETIC COMPATIBILITY RECONSTRUCTION` |
| B0 evaluation | `CLASSICAL` |
| NNUE | `NOT ACTIVE` |
| NNUE network identity | `UNRESOLVED` |
| Historical F1 | `NOT PROVEN` |
| Search | depth 8, MultiPV 3 |
| Stockfish assets | unchanged bundled JS/WASM |

## Candidate snapshot schema

Each immutable snapshot contains:

- `positionId`, `fen`, and `searchId`
- requested and actual depth
- MultiPV value
- complete raw UCI output
- ordered candidates with UCI, Stockfish rank, score type, score, and PV
- engine option state
- capture timestamp and capture basis
- response time, nodes, nps, seldepth, and worker/session identifier

The full snapshots are in `candidate_snapshots.jsonl`. Each snapshot is canonically serialized and SHA-256 hashed before selector dispatch.

## Selector control

| Selector | Input | Search calls | Output |
|---|---|---:|---|
| A / B0 baseline | immutable snapshot | 0 | `candidate[0]`, `selectionSource=stockfish` |
| B / null control | identical serialized snapshot | 0 | `candidate[0]`, `selectionSource=null-control` |

Results: **{len(results)}/{len(results)}** positions returned the same move from both selectors. Snapshot hash before and after selector use matched for **{sum(x['snapshotImmutable'] for x in results)}/{len(results)}** positions. The selector input hashes were identical for **{sum(x['sameSnapshotSerializedInput'] for x in results)}/{len(results)}** positions.

No selector modified candidate order, scores, PVs, candidate count, or metadata. No external GrimChess architecture was used.

## Paired B1 invariant established

The later B1 experiment must receive the exact same serialized snapshot as B0. It must not regenerate candidates or invoke Stockfish independently for the paired comparison. The only permitted difference is selector logic.

## Machine-readable evidence

- `candidate_snapshots.jsonl`: full immutable snapshot objects
- `PAIRED_CANDIDATE_RESULTS.jsonl`: position-level selector and hash results
''')

(root/'MULTIPV_BASELINE_COMPARISON.md').write_text(f'''# GrimChess — MultiPV Baseline Comparison (Order 1.9.2)

## Classification

This is a separate baseline measurement. It is **not** a hybrid effect and does not use external architecture.

| Baseline | MultiPV | Depth | Transaction |
|---|---:|---:|---|
| B0-F1 | 1 | 8 | stored Order 1.9 run 1 |
| B0-EXP | 3 | 8 | stored Order 1.9 run 1 |

For each of the 90 positions, the comparison is literal:

`B0-F1 parsedBestMove == B0-EXP candidate[0].uci`

## Result

- `MULTIPV_EQUIVALENT`: **{eq}/90**
- `MULTIPV_BASELINE_SHIFT`: **{shift}/90**

Disagreement is a consequence of the different MultiPV search setting in this comparator. It is not attributed to a hybrid selector.

The position-level values are in `PAIRED_CANDIDATE_RESULTS.jsonl`.

## Control interpretation

A later B1 comparison must use B0-EXP's single MultiPV 3 candidate snapshot. It must not compare a separately regenerated B1 candidate set with B0-F1 or B0-EXP.
''')
print(json.dumps({'positions':len(results),'multipvEquivalent':eq,'multipvBaselineShift':shift,'snapshotImmutable':sum(x['snapshotImmutable'] for x in results),'files':['candidate_snapshots.jsonl','PAIRED_CANDIDATE_RESULTS.jsonl','PAIRED_CANDIDATE_SNAPSHOT_REPORT.md','MULTIPV_BASELINE_COMPARISON.md']},indent=2))
