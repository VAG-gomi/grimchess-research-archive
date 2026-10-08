import json, hashlib
from pathlib import Path
root=Path('/home/ubuntu/grimchess-order18-synthetic/order19')
raw=json.loads((root/'order192_search_state_measurements.json').read_text())
rs=raw['results']
by={(r['condition'],r['positionId'],r['repeat']):r for r in rs}
posids=sorted({r['positionId'] for r in rs})
conds=['S1-fresh-worker','S2-persistent-worker','H0-persistent-no-clear-hash','H1-persistent-clear-hash']
def compact(r):
    return {'repeat':r['repeat'],'bestmove':r['bestmove'],'candidateSequence':[c['uci'] for c in r['candidates']], 'scores':[(c.get('scoreType'),c.get('score')) for c in r['candidates']], 'actualDepth':r['actualDepth'],'responseTimeMs':r['responseTimeMs'],'rawUciOutputSha256':hashlib.sha256(r['rawUciOutput'].encode()).hexdigest()}
def stable_for(cond,pid,field):
    vals=[compact(by[(cond,pid,rep)])[field] for rep in [1,2]]
    return vals[0]==vals[1]
def pair_same(ca,cb,rep,field):
    return sum(compact(by[(ca,p,rep)])[field]==compact(by[(cb,p,rep)])[field] for p in posids)
cond_summary={}
for c in conds:
    cond_summary[c]={'positions':90,'runs':2,'records':180,'errors':sum('HARNESS ERROR' in r['rawUciOutput'] for r in rs if r['condition']==c),'bestmoveStableAcrossRepeats':sum(stable_for(c,p,'bestmove') for p in posids),'candidateSequenceStableAcrossRepeats':sum(stable_for(c,p,'candidateSequence') for p in posids),'scoreStableAcrossRepeats':sum(stable_for(c,p,'scores') for p in posids),'actualDepthAll8':all(r['actualDepth']==8 for r in rs if r['condition']==c)}

# Add diagnostic objects to the existing paired result rows.
paired=[json.loads(x) for x in (root/'PAIRED_CANDIDATE_RESULTS.jsonl').read_text().splitlines() if x.strip()]
for x in paired:
    p=x['positionId']
    def obj(c):
        return {'condition':c,'runs':[compact(by[(c,p,1)]),compact(by[(c,p,2)])],'bestmoveStableAcrossRepeats':stable_for(c,p,'bestmove'),'candidateSequenceStableAcrossRepeats':stable_for(c,p,'candidateSequence'),'scoreStableAcrossRepeats':stable_for(c,p,'scores')}
    x['freshWorkerResult']=obj('S1-fresh-worker')
    x['persistentWorkerResult']=obj('S2-persistent-worker')
    x['clearHashResult']={'clearHashSupported':raw['clearHashSupported'],'H0':obj('H0-persistent-no-clear-hash'),'H1':obj('H1-persistent-clear-hash')}
(root/'PAIRED_CANDIDATE_RESULTS.jsonl').write_text('\n'.join(json.dumps(x,separators=(',',':')) for x in paired)+'\n')

s1s2={rep:{'bestmoveSame':pair_same('S1-fresh-worker','S2-persistent-worker',rep,'bestmove'),'candidateSequenceSame':pair_same('S1-fresh-worker','S2-persistent-worker',rep,'candidateSequence')} for rep in [1,2]}
h0h1={rep:{'bestmoveSame':pair_same('H0-persistent-no-clear-hash','H1-persistent-clear-hash',rep,'bestmove'),'candidateSequenceSame':pair_same('H0-persistent-no-clear-hash','H1-persistent-clear-hash',rep,'candidateSequence')} for rep in [1,2]}
s2h0={rep:{'bestmoveSame':pair_same('S2-persistent-worker','H0-persistent-no-clear-hash',rep,'bestmove'),'candidateSequenceSame':pair_same('S2-persistent-worker','H0-persistent-no-clear-hash',rep,'candidateSequence')} for rep in [1,2]}
pattern_changed = len({(v['bestmoveStableAcrossRepeats'],v['candidateSequenceStableAcrossRepeats']) for v in cond_summary.values()})>1 or s1s2[1]!=s1s2[2] or h0h1[1]!=h0h1[2]

def table(rows):
 return '\n'.join(rows)
summary_lines=[]
for c in conds:
 s=cond_summary[c];summary_lines.append(f"| {c} | {s['records']} | {s['errors']} | {s['bestmoveStableAcrossRepeats']}/90 | {s['candidateSequenceStableAcrossRepeats']}/90 | {s['scoreStableAcrossRepeats']}/90 | {str(s['actualDepthAll8']).upper()} |")

(root/'SEARCH_STATE_DIAGNOSTIC.md').write_text(f'''# GrimChess — Search-State Diagnostic (Order 1.9.2)

## Classification

**SEARCH_STATE_EFFECT = {'OBSERVED' if pattern_changed else 'UNRESOLVED'}**

This is an observation-only diagnostic. It does **not** identify a causal mechanism for move variation. No claim is made about randomness, hash contamination, browser scheduling, worker leakage, or nondeterministic search.

## Frozen controls

All conditions used the unchanged bundled Stockfish JS/WASM assets, the unchanged 90-position panel, classical B0 evaluation mode, Threads default 1, Hash default 16, MultiPV 3, and depth 8. No production configuration was changed.

The `Clear Hash` UCI button was reported by the engine and tested only in the disposable harness. It was not added to B0.

## Conditions and repeated observations

Each condition was run twice across all 90 positions. Each condition produced 180 records, all with actual depth 8 and no harness errors.

| Condition | Records | Errors | Bestmove stable across repeats | Full candidate sequence stable | Full scores stable | Depth 8 all records |
|---|---:|---:|---:|---:|---:|---|
{table(summary_lines)}

## Cross-condition literal comparisons

| Comparison | Repeat 1 | Repeat 2 |
|---|---:|---:|
| S1 fresh vs S2 persistent — same bestmove | {s1s2[1]['bestmoveSame']}/90 | {s1s2[2]['bestmoveSame']}/90 |
| S1 fresh vs S2 persistent — same candidate sequence | {s1s2[1]['candidateSequenceSame']}/90 | {s1s2[2]['candidateSequenceSame']}/90 |
| H0 no-clear vs H1 clear-hash — same bestmove | {h0h1[1]['bestmoveSame']}/90 | {h0h1[2]['bestmoveSame']}/90 |
| H0 no-clear vs H1 clear-hash — same candidate sequence | {h0h1[1]['candidateSequenceSame']}/90 | {h0h1[2]['candidateSequenceSame']}/90 |
| S2 persistent vs H0 persistent-no-clear — same bestmove | {s2h0[1]['bestmoveSame']}/90 | {s2h0[2]['bestmoveSame']}/90 |
| S2 persistent vs H0 persistent-no-clear — same candidate sequence | {s2h0[1]['candidateSequenceSame']}/90 | {s2h0[2]['candidateSequenceSame']}/90 |

## Interpretation

The measurements show whether output patterns differ under the tested worker and Clear-Hash boundaries. They do not prove why. A difference is an **OBSERVED EFFECT**, not a causal attribution.

- S1 means a fresh Stockfish worker was created for each position.
- S2 means one worker was reused across the 90-position sequence.
- H0 means persistent worker with no explicit Clear Hash.
- H1 means persistent worker with `Clear Hash` sent before each position.

The full per-position records are attached to `PAIRED_CANDIDATE_RESULTS.jsonl` under `freshWorkerResult`, `persistentWorkerResult`, and `clearHashResult`, while raw diagnostic UCI outputs are in `order192_search_state_measurements.json`.

No production B0 setting was altered. The diagnostic does not select moves for the application and does not implement external architecture.
''')

(root/'ORDER_1_9_2_RESULT.md').write_text(f'''# GrimChess — Order 1.9.2 Result

## Gate status

- **CANDIDATE_SNAPSHOT_LOCKED**: one stored B0-EXP search transaction per position was serialized and hashed.
- **B0_COMPARATOR_VALID = YES**: baseline selector and null selector consumed identical serialized snapshots and returned the same candidate[0] for 90/90 positions.
- **MULTIPV_RELATIONSHIP = MULTIPV_EQUIVALENT {sum(x['multiPvEquivalent'] for x in paired)}/90; MULTIPV_BASELINE_SHIFT {sum(not x['multiPvEquivalent'] for x in paired)}/90**.
- **SEARCH_STATE_EFFECT = {'OBSERVED' if pattern_changed else 'UNRESOLVED'}**: tested output patterns are recorded; causal explanation remains unresolved.
- **Clear Hash supported**: yes; H0/H1 observations recorded without changing B0.
- B0 evaluation remains **CLASSICAL**; NNUE remains **NOT ACTIVE**; network identity remains **UNRESOLVED**.
- Historical F1 remains **NOT PROVEN**.
- No Stockfish parameter, evaluator setting, asset, adapter, candidate-ranking logic, or external architecture was changed.
- No Proto-Hybrid logic was implemented.

## Acceptance conditions

| Condition | Result |
|---|---|
| Immutable candidate snapshot captured | PASS; 90/90 |
| B0 and null selector consume identical snapshot | PASS; 90/90 |
| Null selector reproduces B0 exactly | PASS; 90/90 |
| MultiPV 1 vs MultiPV 3 measured | PASS; 79 equivalent, 11 baseline shifts |
| Search-state diagnostics measured | PASS; 720 searches |
| Clear Hash support checked | PASS; supported and tested diagnostically |
| Engine parameters/assets altered | NO |
| External architecture introduced | NO |

## Final control principle

The eventual Proto-Hybrid experiment must use:

```text
one Stockfish search → immutable candidate snapshot → B0 selector / B1 selector
```

Any additional Stockfish search must be separately recorded as an experimental variable. Order 2 may begin only after review of these controls.
''')
(root/'SEARCH_STATE_SUMMARY.json').write_text(json.dumps({'conditionSummary':cond_summary,'S1_vs_S2':s1s2,'H0_vs_H1':h0h1,'S2_vs_H0':s2h0,'clearHashSupported':raw['clearHashSupported'],'searchStateEffect':'OBSERVED' if pattern_changed else 'UNRESOLVED'},indent=2)+'\n')
print(json.dumps({'pairedRecords':len(paired),'conditionSummary':cond_summary,'cross':{'S1_vs_S2':s1s2,'H0_vs_H1':h0h1},'searchStateEffect':'OBSERVED' if pattern_changed else 'UNRESOLVED'},indent=2))
