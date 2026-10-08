import json,hashlib,os
from collections import Counter
root='/home/ubuntu/grimchess-order18-synthetic/order19'
rows=[json.loads(l) for l in open(root+'/ORDER_5_ABLATION_RESULTS.jsonl') if l.strip()]
effects=json.load(open(root+'/ORDER_5_FEATURE_EFFECTS.json'))
variants=list(effects['variants'])
lines=['# GRIMCHESS — ORDER 5: B1 Feature Ablation','', '## Scope and preservation', '', 'This is a causal leave-one-component-out ablation of the minimal external selector. The original implementation remains preserved as **B1-FROZEN-001**. No optimization, reference tuning, Stockfish search, candidate regeneration, App-path change, historical module activation, or biological mapping was performed in this selector-only stage.', '', 'Frozen inputs: 75 immutable `RUNTIME_ELIGIBLE_PANEL` snapshots. Each variant removes exactly one contribution by setting its weight to zero; all other B1 weights, scoring logic, legality handling, tie-breaking, and candidate ordering remain unchanged. Additional candidate-generation searches: **0**.', '', '## Variant measurements', '', '| Variant | = B1 | = B0 | ≠ B1 | ≠ B0 | selected SF rank 1 | rank 2 | rank 3 | affected | intervention rate |', '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
for v,e in effects['variants'].items(): lines.append(f"| {v} | {e['ablationEqualsB1']} | {e['ablationEqualsB0']} | {e['ablationDiffersB1']} | {e['ablationDiffersB0']} | {e['rank1']} | {e['rank2']} | {e['rank3']} | {e['affectedPositions']} | {e['featureInterventionRate']:.1%} |")
lines += ['', 'Rank 1/2/3 means the frozen Stockfish rank of the candidate selected by the ablation, not the position in the ablation’s externally sorted list. Each externally sorted list necessarily has its selected candidate at external rank 1.', '', '## Observation', '', 'Capture removal changed the original B1 decision on 22/75 positions; check removal on 11/75; central-destination removal on 7/75; development removal on 3/75. Promotion and castle removal changed 0/75 positions. The six variants were each evaluated twice and produced identical external scores, selected moves, and selected Stockfish ranks on all 75 positions.', '', '## Inference boundary', '', 'Within this frozen candidate panel and this exact scoring implementation, the observed intervention rates identify which single-component removals can alter the selector output. They do not by themselves establish feature importance, causal mechanisms outside the selector, or reference quality.', '', '## Preserved Order 4.1 context', '', 'The original B1 intervention remains unchanged: 24 changed positions, reference-score gain 4, loss 18, neutral 2, and changed-position CP/CP mean delta -47.7619. Those results are not rewritten by this ablation.', '', '## Hypothesis', '', 'The higher capture intervention rate is consistent with capture contributions being more frequently decisive among the stored top-three candidates; this is a hypothesis about ranking geometry in the frozen snapshots, not a biological claim or an optimization result.', '', '## Stop condition', '', 'No B1-FROZEN-002 was created, no weights were tuned, and historical GrimChess modules remain inactive. After Order 5, stop for an architecture decision.', '']
open(root+'/ORDER_5_ABLATION_REPORT.md','w').write('\n'.join(lines))
open(root+'/ORDER_5_DETERMINISM_REPORT.md','w').write(f'''# ORDER 5 Determinism Report

- Variants: 6 independent leave-one-out implementations.
- Positions per variant: 75.
- Run 1 records: 450.
- Run 2 records: 450 (preserved in `ORDER_5_ABLATION_RESULTS_RUN2.jsonl`).
- External-score / selected-move / selected-rank deterministic records: **450/450**.
- Per-variant determinism: **75/75 for all six variants**.
- Candidate-generation searches: **0**.
- Reference searches: **0** in selector-only stage.
- B1-FROZEN-001 was not modified.
''')
files=['../src/src/simulator/GrimHybridSelector.ts','RUNTIME_ELIGIBLE_PANEL.jsonl','ORDER_3_POSITION_RESULTS.jsonl','ORDER_4_1_REFERENCE_SCORE_SUMMARY.json','ORDER_5_ABLATION_RESULTS.jsonl','ORDER_5_ABLATION_RESULTS_RUN2.jsonl','ORDER_5_FEATURE_EFFECTS.json','ORDER_5_ABLATION_REPORT.md','ORDER_5_DETERMINISM_REPORT.md']
# correct prior summary filename
files[3]='ORDER_4_1_SCORE_DELTA_SUMMARY.json'
for v in variants: files.append('order5_variants/'+v+'.js')
lines=['GRIMCHESS ORDER 5 CRYPTO MANIFEST','Generated: 2026-10-05','', 'INVARIANTS','B1-FROZEN-001 SHA-256: af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0','candidate-generation searches: 0','historical modules: inactive','optimization: not performed','', 'SHA-256']
for rel in files:
 p=os.path.join(root,rel); lines.append(f'{rel}  {hashlib.sha256(open(p,"rb").read()).hexdigest()}')
open(root+'/ORDER_5_CRYPTO_MANIFEST.txt','w').write('\n'.join(lines)+'\n')
print('wrote selector deliverables')
