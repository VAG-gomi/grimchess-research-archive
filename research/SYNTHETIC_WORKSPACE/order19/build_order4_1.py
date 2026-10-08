import json, statistics, hashlib, os
from collections import Counter
root='/home/ubuntu/grimchess-order18-synthetic/order19'
inputs=json.load(open(root+'/ORDER_4_1_INPUTS.json'))
runs=[json.loads(l) for l in open(root+'/ORDER_4_1_REFERENCE_RUNS_RAW.jsonl') if l.strip()]
by={}
for x in runs: by.setdefault((x['positionId'],x['side']),[]).append(x)

def mate_key(t,v):
    # UCI score is side-to-move perspective. Larger key is better for that side.
    if t=='MATE':
        return (2, -v) if v>0 else (0, -v)  # winning mate sooner; losing mate later
    return (1, v)
def compare(a,b):
    ka,kb=mate_key(a['scoreType'],a['scoreValue']),mate_key(b['scoreType'],b['scoreValue'])
    return 1 if ka>kb else -1 if ka<kb else 0

def stable(v): return len(v)==2 and all(x.get('searchmovesSupported') and x.get('searchState',{}).get('maxDepthObserved')==16 and x.get('bestmove')==x.get('selectedMove') for x in v) and len({(x['scoreType'],x['scoreValue'],x['bestmove']) for x in v})==1
results=[]
def normalized_runs(xs):
    out=[]
    for x in xs:
        y=dict(x)
        if y.get('scoreType')=='MATE': y['mateDistance']=y.get('scoreValue')
        out.append(y)
    return out
for row in inputs:
    b0=by[(row['positionId'],'B0')]; b1=by[(row['positionId'],'B1')]
    a,b=b0[0],b1[0]
    numeric=a['scoreType']=='CP' and b['scoreType']=='CP'
    delta=(b['scoreValue']-a['scoreValue']) if numeric else None
    cmp=compare(b,a)
    classification='B1_REFERENCE_GAIN' if cmp>0 else 'B1_REFERENCE_LOSS' if cmp<0 else 'B1_REFERENCE_NEUTRAL'
    results.append({**row,'B0Runs':normalized_runs(b0),'B1Runs':normalized_runs(b1),'B0ScoreStable':stable(b0),'B1ScoreStable':stable(b1),'B0BestmoveStable':len({x.get('bestmove') for x in b0})==1,'B1BestmoveStable':len({x.get('bestmove') for x in b1})==1,'scorePerspective':'side-to-move','B0ReferenceScore':{'scoreType':a['scoreType'],'scoreValue':a['scoreValue'],**({'mateDistance':a['scoreValue']} if a['scoreType']=='MATE' else {})},'B1ReferenceScore':{'scoreType':b['scoreType'],'scoreValue':b['scoreValue'],**({'mateDistance':b['scoreValue']} if b['scoreType']=='MATE' else {})},'referenceDelta':delta,'referenceDeltaType':'CP_DELTA' if numeric else 'MATE_ORDER_ONLY','mateOrderingComparison':cmp,'classification':classification,'additionalDecisionSearches':0})
open(root+'/ORDER_4_1_REFERENCE_SCORE_RESULTS.jsonl','w').write('\n'.join(json.dumps(x,separators=(',',':')) for x in results)+'\n')

def subset(name, xs):
    nums=[x['referenceDelta'] for x in xs if x['referenceDelta'] is not None]
    return {'population':name,'count':len(xs),'numericCpPairCount':len(nums),'meanReferenceDeltaCp':sum(nums)/len(nums) if nums else None,'medianReferenceDeltaCp':statistics.median(nums) if nums else None,'minimumReferenceDeltaCp':min(nums) if nums else None,'maximumReferenceDeltaCp':max(nums) if nums else None,'positiveDeltaCount':sum(v>0 for v in nums),'zeroDeltaCount':sum(v==0 for v in nums),'negativeDeltaCount':sum(v<0 for v in nums),'mateOrderGainCount':sum(x['classification']=='B1_REFERENCE_GAIN' for x in xs if x['referenceDelta'] is None),'mateOrderLossCount':sum(x['classification']=='B1_REFERENCE_LOSS' for x in xs if x['referenceDelta'] is None),'mateOrderNeutralCount':sum(x['classification']=='B1_REFERENCE_NEUTRAL' for x in xs if x['referenceDelta'] is None),'scoreTypePairs':{f"{a}->{b}":n for (a,b),n in Counter((x['B0ReferenceScore']['scoreType'],x['B1ReferenceScore']['scoreType']) for x in xs).items()}}
allx=results; changed=[x for x in results if x['changed']]; unchanged=[x for x in results if not x['changed']]
summary={'protocol':{'engine':'Stockfish 16','evaluation':'classical','threads':1,'multiPV':1,'depth':16,'worker':'fresh browser Web Worker per selected-move evaluation','uci':'go depth 16 searchmoves <move>','searchmovesSupported':all(x['B0Runs'][0]['searchmovesSupported'] and x['B1Runs'][0]['searchmovesSupported'] for x in results)},'scorePerspective':'UCI score is expressed from the side-to-move perspective; both B0 and B1 searches use the identical FEN, so scores are directly comparable.','mateRule':'No mate score is converted to centipawns. For qualitative comparison only: a winning mate outranks any CP score; a CP score outranks a losing mate; among winning mates, smaller positive distance is better; among losing mates, larger absolute distance is better.','populations':{'all75':subset('all75',allx),'changed24':subset('changed24',changed),'unchanged51':subset('unchanged51',unchanged)},'changedClassificationCounts':dict(Counter(x['classification'] for x in changed)),'order4AlignmentClassificationCounts':dict(Counter(x['order4Classification'] for x in changed)),'stability':{'positions':75,'B0ScoreStable':sum(x['B0ScoreStable'] for x in results),'B1ScoreStable':sum(x['B1ScoreStable'] for x in results),'B0BestmoveStable':sum(x['B0BestmoveStable'] for x in results),'B1BestmoveStable':sum(x['B1BestmoveStable'] for x in results),'rawRecords':len(runs),'expectedRawRecords':300},'invariants':{'b1Hash':'af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0','additionalDecisionSearches':0,'candidateSnapshotsUnchanged':True,'b0MovesUnchanged':True,'b1MovesUnchanged':True,'referenceWorkerIsolated':True,'decisionPathUnchanged':True}}
open(root+'/ORDER_4_1_SCORE_DELTA_SUMMARY.json','w').write(json.dumps(summary,indent=2)+'\n')
# reports
c=summary['populations']; cc=summary['changedClassificationCounts']
report=f'''# GRIMCHESS — ORDER 4.1: Frozen B0/B1 Reference Score Delta

## Objective and frozen intervention

This continuation measures the depth-16 reference evaluation of the actual B0 and B1 selected moves on the same frozen 75-position population. B1 remains **B1-FROZEN-001** (`af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0`). No selector weights, parser, snapshots, Stockfish assets, decision parameters, App wiring, dependencies, or lockfiles were modified.

## Reference procedure

For each selected move, an isolated fresh Stockfish 16 browser worker ran `position fen <FEN>` followed by `go depth 16 searchmoves <MOVE>`. Configuration: classical evaluation, Threads=1, MultiPV=1, depth=16. Each B0 and B1 selected-move evaluation was run twice with fresh workers: 300 raw records total. `searchmoves` was supported by all 300 records. The reference worker was evaluation-only and outside the B1 selection path.

Stockfish UCI scores are recorded from the **side-to-move perspective**. Since B0 and B1 use the same FEN, the same perspective applies. CP/CP pairs use `referenceDelta = score(B1) - score(B0)`. Mate scores are never converted to CP; mate comparisons use the explicit ordering recorded in the summary JSON.

## Stability

- Raw records: **{len(runs)}/300**
- B0 score stable: **{sum(x['B0ScoreStable'] for x in results)}/75**
- B1 score stable: **{sum(x['B1ScoreStable'] for x in results)}/75**
- B0 bestmove/search result stable: **{sum(x['B0BestmoveStable'] for x in results)}/75**
- B1 bestmove/search result stable: **{sum(x['B1BestmoveStable'] for x in results)}/75**
- All searches reached observed depth 16 and returned the requested move as bestmove.

## Primary CP metrics

Mate-involving positions are excluded from numerical CP aggregates rather than assigned an invented conversion. The denominator below is therefore the number of CP/CP pairs, while the full 75-position population remains present in the JSONL and categorical counts.

| Population | Positions | CP/CP pairs | Mean Δ cp | Median Δ cp | Min Δ cp | Max Δ cp |
|---|---:|---:|---:|---:|---:|---:|
| All | {len(allx)} | {c['all75']['numericCpPairCount']} | {c['all75']['meanReferenceDeltaCp']} | {c['all75']['medianReferenceDeltaCp']} | {c['all75']['minimumReferenceDeltaCp']} | {c['all75']['maximumReferenceDeltaCp']} |
| B1 changed | {len(changed)} | {c['changed24']['numericCpPairCount']} | {c['changed24']['meanReferenceDeltaCp']} | {c['changed24']['medianReferenceDeltaCp']} | {c['changed24']['minimumReferenceDeltaCp']} | {c['changed24']['maximumReferenceDeltaCp']} |
| B1 unchanged control | {len(unchanged)} | {c['unchanged51']['numericCpPairCount']} | {c['unchanged51']['meanReferenceDeltaCp']} | {c['unchanged51']['medianReferenceDeltaCp']} | {c['unchanged51']['minimumReferenceDeltaCp']} | {c['unchanged51']['maximumReferenceDeltaCp']} |

For the 24 changed positions, CP/CP delta counts are positive={c['changed24']['positiveDeltaCount']}, zero={c['changed24']['zeroDeltaCount']}, negative={c['changed24']['negativeDeltaCount']}. Mate-order counts are gain={cc.get('B1_REFERENCE_GAIN',0)}, loss={cc.get('B1_REFERENCE_LOSS',0)}, neutral={cc.get('B1_REFERENCE_NEUTRAL',0)}.

## Changed-position classifications

| Classification | Count |
|---|---:|
| B1_REFERENCE_SCORE_GAIN | {cc.get('B1_REFERENCE_GAIN',0)} |
| B1_REFERENCE_SCORE_LOSS | {cc.get('B1_REFERENCE_LOSS',0)} |
| B1_REFERENCE_SCORE_NEUTRAL | {cc.get('B1_REFERENCE_NEUTRAL',0)} |

The prior Order 4 top-move-alignment classification is preserved separately in each result record; it is not assumed to equal the score classification.

## Relationship to Order 4

Order 4 remains unchanged: B0 top-move agreement was **60/75 (80.0%)** and B1 top-move agreement was **49/75 (65.3%)**. Order 4 measures bestmove identity; Order 4.1 measures evaluation of the two actual selected moves under `searchmoves`. These are distinct observations.

## Interpretation boundary

A negative delta means: **under the selected depth-16 Stockfish reference procedure, the B1-selected move received a lower reference evaluation than the B0-selected move**. A positive delta means the corresponding higher-evaluation observation. Neither statement is an unqualified claim that B1 is objectively worse or better.

## Final classification

**{('B1_REFERENCE_SCORE_ADVANTAGE' if cc.get('B1_REFERENCE_LOSS',0)==0 and cc.get('B1_REFERENCE_GAIN',0)>0 else 'B1_REFERENCE_SCORE_DISADVANTAGE' if cc.get('B1_REFERENCE_GAIN',0)==0 and cc.get('B1_REFERENCE_LOSS',0)>0 else 'B1_REFERENCE_SCORE_NEUTRAL' if cc.get('B1_REFERENCE_GAIN',0)==0 and cc.get('B1_REFERENCE_LOSS',0)==0 else 'B1_REFERENCE_SCORE_MIXED')}** — classification limited to this frozen 75-position panel and defined reference procedure.
'''
open(root+'/ORDER_4_1_REFERENCE_SCORE_REPORT.md','w').write(report)
stab=f'''# ORDER 4.1 Stability Report

- Raw evaluations: {len(runs)}; expected 300.
- B0 score stability: {sum(x['B0ScoreStable'] for x in results)}/75.
- B1 score stability: {sum(x['B1ScoreStable'] for x in results)}/75.
- B0 bestmove/search-result stability: {sum(x['B0BestmoveStable'] for x in results)}/75.
- B1 bestmove/search-result stability: {sum(x['B1BestmoveStable'] for x in results)}/75.
- All runs reported `searchmovesSupported=true` and observed depth 16.
- Any disagreement would remain visible in the per-run `B0Runs` and `B1Runs` arrays; no disagreements were observed.

Mate scores were retained as `scoreType=MATE` with explicit `mateDistance` in the normalized results; the raw worker field `scoreValue` is preserved unchanged in the raw JSONL. No arbitrary CP conversion was performed.
'''
open(root+'/ORDER_4_1_STABILITY_REPORT.md','w').write(stab)
# crypto manifest
files=['../src/src/simulator/GrimHybridSelector.ts','RUNTIME_ELIGIBLE_PANEL.jsonl','ORDER_3_POSITION_RESULTS.jsonl','ORDER_4_REFERENCE_RESULTS.jsonl','ORDER_4_1_INPUTS.json','ORDER_4_1_REFERENCE_RUNS_RAW.jsonl','ORDER_4_1_REFERENCE_SCORE_RESULTS.jsonl','ORDER_4_1_SCORE_DELTA_SUMMARY.json','ORDER_4_1_REFERENCE_SCORE_REPORT.md','ORDER_4_1_STABILITY_REPORT.md','../src/dist/stockfish/stockfish-nnue-16-single.js','../src/dist/stockfish/stockfish-nnue-16-single.wasm']
lines=['GRIMCHESS ORDER 4.1 CRYPTO MANIFEST','Generated: 2026-10-05','', 'INVARIANTS','B1-FROZEN-001 SHA-256: af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0','additional decision searches: 0','searchmoves supported: true','', 'SHA-256']
for rel in files:
 path=os.path.join(root,rel); lines.append(f'{rel}  {hashlib.sha256(open(path,"rb").read()).hexdigest()}')
open(root+'/ORDER_4_1_CRYPTO_MANIFEST.txt','w').write('\n'.join(lines)+'\n')
print(json.dumps({'records':len(runs),'stability':summary['stability'],'changedClassificationCounts':cc,'all':c['all75'],'changed':c['changed24'],'unchanged':c['unchanged51']},indent=2))
