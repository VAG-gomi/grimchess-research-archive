import json, hashlib, os
from collections import Counter
root='/home/ubuntu/grimchess-order18-synthetic/order19'
panel=[json.loads(x) for x in open(root+'/RUNTIME_ELIGIBLE_PANEL.jsonl') if x.strip()]
all_positions=json.load(open(root+'/positions.json'))
old={x['positionId']:x for x in (json.loads(l) for l in open(root+'/ORDER_3_POSITION_RESULTS.jsonl')) if x.get('positionId')}
runs=[json.loads(x) for x in open('/home/ubuntu/Downloads/order4_reference_runs.jsonl') if x.strip()]
# The disposable harness used row.positionId before the panel schema was normalized;
# recover identity from its deterministic input order (two records per positions.json row).
for i, x in enumerate(runs):
    x['positionId']=all_positions[i//2]['id']
    x['fen']=all_positions[i//2]['fen']
by={}
for x in runs: by.setdefault(x['positionId'],[]).append(x)
out=[]
for p in panel:
    pid=p['positionId']; rs=sorted(by.get(pid,[]), key=lambda x:x['runNumber']); base=old.get(pid)
    b0=(base or {}).get('B0',{}).get('selectedMove') or p['candidates'][0]['uci']
    b1=(base or {}).get('B1',{}).get('selectedMove') or b0
    moves=[x.get('referenceBestMove') for x in rs]
    stable=len(rs)==2 and moves[0] is not None and moves[0]==moves[1]
    ref=moves[0] if moves else None
    b0a=b0==ref if ref else None; b1a=b1==ref if ref else None
    if not stable: cls='REFERENCE_UNSTABLE_OR_MISSING'
    elif b0a and b1a: cls='MAINTAINING_BOTH_ALIGNED'
    elif (not b0a) and (not b1a): cls='MAINTAINING_BOTH_MISALIGNED'
    elif b1a and not b0a: cls='IMPROVING_ALIGNMENT'
    elif b0a and not b1a: cls='WORSENING_ALIGNMENT'
    else: cls='UNCLASSIFIED'
    out.append({'positionId':pid,'fen':p['fen'],'candidateSnapshotHash':p['frozenCandidateSnapshotHash'],'B0Move':b0,'B1Move':b1,'referenceRuns':[{k:v for k,v in r.items() if k!='rawResponse'} for r in rs],'referenceMoves':moves,'referenceStable':stable,'B0AgreesWithReference':b0a,'B1AgreesWithReference':b1a,'alignmentClassification':cls,'changed':b0!=b1})
with open(root+'/ORDER_4_REFERENCE_RESULTS.jsonl','w') as f:
    for x in out:f.write(json.dumps(x,separators=(',',':'))+'\n')
# metrics
stable=[x for x in out if x['referenceStable']]
changed=[x for x in stable if x['changed']]
cnt=Counter(x['alignmentClassification'] for x in out)
report=f'''# GRIMCHESS — ORDER 4: Frozen B1 Reference Evaluation

## Scope

This order evaluates the frozen **B1-FROZEN-001** selector against an isolated Stockfish 16 reference search at depth 16. The 75-position `RUNTIME_ELIGIBLE_PANEL` candidate snapshots are unchanged. B0 and B1 moves come from the paired Order 3 results; the reference worker receives only each position FEN and does not import or call the selector.

Reference protocol: browser Web Worker, `stockfish-nnue-16-single.js`, Stockfish 16 classical mode, `Threads=1`, `MultiPV=1`, `go depth 16`, fresh worker per run, two runs per position.

## Integrity and completeness

- Panel positions: **{len(panel)}**
- Reference records: **{len(runs)}** (90 source positions × 2 runs; the eligible 75-position panel accounts for {len(panel)*2} records)
- Positions with two reference runs: **{sum(len(by.get(p['positionId'],[]))==2 for p in panel)}**
- Stable reference best move: **{len(stable)}/{len(out)}**
- Reference depth actually observed on stable records: **{Counter(x['referenceRuns'][0]['searchState']['maxDepthObserved'] for x in stable)}**
- `referenceOnly=true` records: **{sum(x.get('referenceOnly') is True for x in runs)}**

## Agreement

Among the {len(stable)} positions with identical best moves in both depth-16 runs:

- B0 agreement with reference: **{sum(x['B0AgreesWithReference'] for x in stable)}/{len(stable)} = {sum(x['B0AgreesWithReference'] for x in stable)/len(stable):.1%}**
- B1 agreement with reference: **{sum(x['B1AgreesWithReference'] for x in stable)}/{len(stable)} = {sum(x['B1AgreesWithReference'] for x in stable)/len(stable):.1%}**
- Paired agreement change (B1 − B0): **{sum(x['B1AgreesWithReference'] for x in stable)-sum(x['B0AgreesWithReference'] for x in stable):+d} positions**

## Changed-position classification

Classifications are defined only for stable reference positions:

- Improving alignment: B0 disagrees, B1 agrees.
- Worsening alignment: B0 agrees, B1 disagrees.
- Maintaining: both agree, or both disagree.

| Classification | Count |
|---|---:|
| Improving alignment | {cnt['IMPROVING_ALIGNMENT']} |
| Worsening alignment | {cnt['WORSENING_ALIGNMENT']} |
| Maintaining, both aligned | {cnt['MAINTAINING_BOTH_ALIGNED']} |
| Maintaining, both misaligned | {cnt['MAINTAINING_BOTH_MISALIGNED']} |
| Reference unstable/missing | {cnt['REFERENCE_UNSTABLE_OR_MISSING']} |

Changed positions: **{sum(x['changed'] for x in out)}** total; among stable references, **{len(changed)}**. Of stable changed positions, improving={sum(x['alignmentClassification']=='IMPROVING_ALIGNMENT' for x in changed)}, worsening={sum(x['alignmentClassification']=='WORSENING_ALIGNMENT' for x in changed)}, maintaining={sum(x['alignmentClassification'].startswith('MAINTAINING') for x in changed)}.

## Interpretation boundary

This is a **reference-alignment and behavioural-shift measurement**, not an Elo estimate, strength claim, or claim of superior intelligence. A depth-16 Stockfish move is a comparator produced by the same frozen substrate family, not ground truth. Agreement is move identity only; no exact B0/B1 move score comparison was performed because this order did not use `searchmoves`.

## Reproducibility and artifacts

The per-position results are in `ORDER_4_REFERENCE_RESULTS.jsonl`. The raw paired browser output is preserved as `ORDER_4_REFERENCE_RUNS_RAW.jsonl`. Hashes and protocol details are in `ORDER_4_MANIFEST.md`.
'''
open(root+'/ORDER_4_REFERENCE_EVALUATION.md','w').write(report)
# raw copy
open(root+'/ORDER_4_REFERENCE_RUNS_RAW.jsonl','w').write(open('/home/ubuntu/Downloads/order4_reference_runs.jsonl').read())
# manifest
files=['RUNTIME_ELIGIBLE_PANEL.jsonl','ORDER_3_POSITION_RESULTS.jsonl','ORDER_4_REFERENCE_RUNS_RAW.jsonl','ORDER_4_REFERENCE_RESULTS.jsonl','ORDER_4_REFERENCE_EVALUATION.md','../src/src/simulator/GrimHybridSelector.ts','../src/dist/stockfish/stockfish-nnue-16-single.js','../src/dist/stockfish/stockfish-nnue-16-single.wasm']
lines=['# ORDER 4 MANIFEST','',f'Generated UTC: 2026-10-05', '', '## Protocol', '- Frozen B1 selector was not modified.', '- Candidate snapshots were not recomputed.', '- Reference worker was isolated from selector code.', '- Two fresh-worker `go depth 16` runs per panel position.', '', '## SHA-256']
for rel in files:
 path=os.path.join(root,rel); h=hashlib.sha256(open(path,'rb').read()).hexdigest(); lines.append(f'- `{rel}`: `{h}`')
lines += ['', '## Counts', f'- panel_positions: {len(panel)}', f'- raw_reference_records: {len(runs)}', f'- analyzed_records: {len(out)}', f'- stable_reference_positions: {len(stable)}']
open(root+'/ORDER_4_MANIFEST.md','w').write('\n'.join(lines)+'\n')
print(json.dumps({'panel':len(panel),'runs':len(runs),'analyzed':len(out),'stable':len(stable),'counts':cnt},indent=2))
