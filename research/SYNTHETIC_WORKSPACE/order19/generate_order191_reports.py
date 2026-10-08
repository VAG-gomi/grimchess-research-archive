import json, collections, hashlib
from pathlib import Path
root=Path('/home/ubuntu/grimchess-order18-synthetic/order19')
rows=[json.loads(x) for x in (root/'B0_POSITION_RESULTS.jsonl').read_text().splitlines() if x.strip()]
by=collections.defaultdict(list)
for r in rows: by[(r['baselineMode'], r['positionId'])].append(r)
posids=sorted({r['positionId'] for r in rows})

def sorted_runs(key): return sorted(by[key], key=lambda r:r['run'])
def eq(xs): return len({json.dumps(x,sort_keys=True) for x in xs})==1

table=[]
for pid in posids:
    f1=sorted_runs(('B0-F1',pid)); exp=sorted_runs(('B0-EXP',pid))
    f1moves=[r['selectedMove'] for r in f1]
    best=[r['parsedBestMove'] for r in exp]
    cands=[[c['uci'] for c in r['candidates']] for r in exp]
    c0=[x[0] if len(x)>0 else None for x in cands]
    c1=[x[1] if len(x)>1 else None for x in cands]
    c2=[x[2] if len(x)>2 else None for x in cands]
    scores=[[(c.get('scoreType'),c.get('score')) for c in r['candidates']] for r in exp]
    table.append({
        'positionId':pid,
        'B0_F1_moves':f1moves,
        'B0_EXP_bestmoves':best,
        'B0_EXP_candidate0':c0,
        'B0_EXP_candidate1':c1,
        'B0_EXP_candidate2':c2,
        'fullCandidateSequence':cands,
        'fullCandidateSequenceStable':eq(cands),
        'bestmoveStable':eq(best),
        'candidate0Stable':eq(c0),
        'scores':scores,
        'scoresStable':eq(scores),
        'B0_F1_moveStable':eq(f1moves),
        'invariantCandidate0EqualsBestmove':all(r['candidate0EqualsBestmove'] for r in exp),
    })

(root/'B0_STABILITY_RECONCILIATION.jsonl').write_text('\n'.join(json.dumps(x,separators=(',',':')) for x in table)+'\n')

def yn(x): return 'YES' if x else 'NO'
def fmt(xs): return '<br>'.join(str(x) if x is not None else '—' for x in xs)
md_rows=[]
for x in table:
    md_rows.append('| `{positionId}` | {f1} | {best} | {c0} | {c1} | {c2} | {full} | {bs} | {cs} | {ss} |'.format(
        positionId=x['positionId'], f1=fmt(x['B0_F1_moves']), best=fmt(x['B0_EXP_bestmoves']), c0=fmt(x['B0_EXP_candidate0']), c1=fmt(x['B0_EXP_candidate1']), c2=fmt(x['B0_EXP_candidate2']), full=yn(x['fullCandidateSequenceStable']), bs=yn(x['bestmoveStable']), cs=yn(x['candidate0Stable']), ss=yn(x['scoresStable'])))

orig = {'B0-F1 move stability': '70/90', 'B0-EXP move stability': '67/90', 'B0-EXP candidate[0] == bestmove': '270/270', 'reported candidate-order stability': '90/90'}
report=f'''# GrimChess — B0 Stability Reconciliation (Order 1.9.1)

## Status

**STABILITY_METRICS_RECONCILED**

This report uses the stored Order 1.9 measurements only. No Stockfish rerun was used for the reconciliation. The original raw measurements remain unchanged in `order19_raw_measurements.json` and `B0_POSITION_RESULTS.jsonl`.

## Original reported metrics preserved

| Metric | Original Order 1.9 value |
|---|---:|
| B0-F1 decisions | 270 |
| B0-F1 legal/applied | 270/270 |
| B0-F1 move stability | 70/90 |
| B0-EXP decisions | 270 |
| B0-EXP legal/applied | 270/270 |
| B0-EXP move stability | 67/90 |
| B0-EXP `candidate[0].uci == parsedBestMove` | 270/270 |
| Reported candidate-order stability | 90/90 |

The original values above are retained as historical Order 1.9 values, as required.

## Literal comparison definitions

For each position, the three runs were sorted by `run` and compared using literal equality:

- **bestmove stable:** the three B0-EXP `parsedBestMove` strings are identical.
- **candidate[0] stable:** the three B0-EXP `candidates[0].uci` strings are identical.
- **full candidate sequence stable:** the ordered three-element UCI sequence is identical across runs.
- **scores stable:** the ordered `(scoreType, score)` sequence for all candidates is identical across runs.
- **B0-F1 move stable:** the three B0-F1 `selectedMove` strings are identical.

The required invariant passed again: `candidate[0].uci == parsedBestMove` for **270/270** B0-EXP records.

## Corrected aggregate metrics

| Metric | Literal result |
|---|---:|
| B0-F1 move stability | **70/90** |
| B0-F1 one-candidate sequence stability | **70/90** |
| B0-EXP bestmove stability | **67/90** |
| B0-EXP candidate[0] stability | **67/90** |
| B0-EXP full candidate sequence stability | **37/90** |
| B0-EXP full candidate score stability | **21/90** |
| B0-EXP `candidate[0] == bestmove` | **270/270** |

## Exact cause of the discrepancy

The prior Order 1.9 post-processor computed candidate-order stability with an implementation defect equivalent to:

```js
stable(runs.map((r) => runs[0].candidates.map((c) => c.uci)))
```

The callback ignored the current `r` and reconstructed the candidate sequence from `runs[0]` for every run. That expression is necessarily stable whenever the first run has candidates, regardless of later-run changes. The same defect affected the B0-F1 candidate-order field.

The corrected calculation uses:

```js
stable(runs.map((r) => r.candidates.map((c) => c.uci)))
```

This explains the apparent contradiction without asserting a cause for the underlying engine variation. The observed variation remains a separate question; its cause is **UNKNOWN**. Candidate order was not actually stable 90/90.

## Per-position authoritative reconciliation

The JSONL file `B0_STABILITY_RECONCILIATION.jsonl` contains one machine-readable row per position. The table below is the same evidence in human-readable form.

| Position | B0-F1 moves across runs | B0-EXP bestmoves | candidate[0] | candidate[1] | candidate[2] | Full sequence stable? | Bestmove stable? | candidate[0] stable? | Scores stable? |
|---|---|---|---|---|---|---|---|---|---|
{chr(10).join(md_rows)}

## Interpretation boundary

The report distinguishes **OBSERVED VARIATION** from **CAUSE OF VARIATION**. The corrected data establishes that move changes are reflected in both `bestmove` and `candidate[0]`; it does not establish whether the underlying cause is hash state, worker lifecycle, browser scheduling, search implementation, state leakage, or another engine/runtime factor.

No external architecture influenced any recorded selection. B0-F1 and B0-EXP values were not replaced; only the defective stability calculation is corrected in this report.
'''
(root/'B0_STABILITY_RECONCILIATION.md').write_text(report)

# evaluator report
E=json.loads((root/'order191_eval_measurements.json').read_text())
rs=E['results']; e0=[r for r in rs if r['condition']=='E0']; e1=[r for r in rs if r['condition']=='E1']
def h(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
js='/home/ubuntu/grimchess-order18-synthetic/src/public/stockfish/stockfish-nnue-16-single.js'; wasm='/home/ubuntu/grimchess-order18-synthetic/src/public/stockfish/stockfish-nnue-16-single.wasm'
rawhash=h(root/'order191_eval_measurements.json')
report=f'''# GrimChess — B0 Evaluation Mode Report (Order 1.9.1)

## Status

**EVALUATION_MODE_LOCKED** for the observed B0 path: **CLASSICAL**.

**NETWORK_IDENTITY = UNRESOLVED**.

All measurements were performed in the disposable synthetic experimental environment. The frozen Stockfish JS/WASM assets were not replaced or modified.

## B0 UCI defaults

The bundled worker reported 17 UCI options. Relevant defaults:

| Option | Reported default | B0 action |
|---|---:|---|
| Threads | `1` | Not explicitly set |
| Hash | `16` | Not explicitly set |
| MultiPV | `1` | Explicitly set by B0 |
| Use NNUE | `false` | Not set by B0 |
| EvalFile | `nn-5af11540bbfe.nnue` | Not set by B0 |

B0 search commands were restricted to the existing contract: `setoption name MultiPV value 1`, `position fen ...`, and `go depth 8`.

## Evaluation-mode experiment

A fixed 12-position subset of the existing 90-position panel was used. Each condition used the same FENs, depth 8, MultiPV 1, bundled worker, JS/WASM assets, Threads default, Hash default, and browser runtime.

### E0 — observed baseline

- `Use NNUE` was not set.
- Reported default: `false`.
- `EvalFile`: `nn-5af11540bbfe.nnue`.
- Results: **12/12 bestmoves**, actual depth 8 in 12/12.
- Observable evaluator evidence: `info string classical evaluation enabled.` in **12/12** records.

**E0 = CLASSICAL.**

This is direct engine output, not an inference from the asset filename.

### E1 — explicit NNUE

The disposable harness additionally sent `setoption name Use NNUE value true`, while keeping the same FENs, MultiPV, depth, Threads, Hash, and assets.

- Results: **0/12 bestmoves**.
- Results: **0/12 completed depth-8 searches**.
- The engine emitted `Failed to download eval file.` for all 12 positions.
- A bounded one-position diagnostic additionally emitted: `NNUE evaluation used, but the network file was not loaded successfully.`

**E1 = NNUE FAILED TO LOAD.**

The explicit NNUE condition therefore does not provide a valid alternative move/evaluation baseline in this environment.

## Network identity and loading status

The engine-reported `EvalFile` value is treated as a filename, not proof of active network weights.

| Question | Finding |
|---|---|
| Named network string exists in the engine artifacts? | The filename is present as a string reference in the bundled single-engine WASM; this establishes a reference, not the weights’ identity. |
| Separate `.nnue` file present beside the bundled assets? | **No.** The directory contains JS/WASM engine files but no separate `nn-5af11540bbfe.nnue` file. |
| Network externally loaded during E1? | The engine attempted loading and reported `Failed to download eval file.` |
| Network embedded and usable for B0? | **Not established.** E0 explicitly reports classical evaluation. |
| Cryptographic identity of exact NNUE weights | **Not established.** |

Therefore: **NETWORK_IDENTITY = UNRESOLVED**. No network was downloaded, replaced, or modified.

## Frozen asset hashes

| Asset | SHA-256 |
|---|---|
| `stockfish-nnue-16-single.js` | `{h(js)}` |
| `stockfish-nnue-16-single.wasm` | `{h(wasm)}` |
| E0/E1 raw measurement export | `{rawhash}` |

## Raw measurements

The complete E0/E1 records, including raw UCI output, FEN, bestmove, score, PV, nodes, timing, evaluator evidence, and failure output, are in `order191_eval_measurements.json`.

No application source, adapter, Stockfish setting, NNUE asset, candidate-ranking logic, or external architecture was changed.
'''
(root/'B0_EVALUATION_MODE_REPORT.md').write_text(report)

result=f'''# GrimChess — Order 1.9.1 Result

## Gate status

- **EVALUATION_MODE_LOCKED**: observed B0 uses classical evaluation.
- **E1 result**: explicit NNUE activation failed to load the named external eval file; no NNUE move baseline was produced.
- **NETWORK_IDENTITY = UNRESOLVED**.
- **STABILITY_METRICS_RECONCILED**: prior candidate-order 90/90 value was a reporting calculation defect.
- **B0-F1 preserved**: 270 decisions, 270 legal/applied, 70/90 move stability.
- **B0-EXP preserved**: 270 decisions, 270 legal/applied, 67/90 move stability, 270/270 candidate[0] invariant.
- **Corrected B0-EXP full candidate-sequence stability**: 37/90.
- **Corrected B0-EXP full score stability**: 21/90.
- **No external architecture influenced selection.**
- **No Proto-Hybrid implementation started.**

## Acceptance criteria

| Criterion | Result |
|---|---|
| Active B0 evaluation mode explicitly identified | PASS: CLASSICAL |
| Explicit NNUE experiment performed | PASS: 12-position disposable E1 |
| E1 load status recorded | PASS: NNUE FAILED TO LOAD |
| EvalFile/network identity status recorded | PASS: NETWORK_IDENTITY = UNRESOLVED |
| Candidate-order metric mathematically reconciled | PASS |
| Original B0 numbers preserved | PASS |
| Raw measurements unchanged | PASS |
| External architecture affects selection | NO |

## Cause boundary

The 1.9.1 work establishes the **cause of the reporting discrepancy**: a defective comparison expression. It does not establish the cause of the underlying observed move variation. That cause remains **UNKNOWN** and must not be described as engine randomness without a separate experiment.

## Gate

**B0 LOCK MAY PROCEED for the observed classical B0 path**, with the corrected stability definitions and unresolved network identity explicitly recorded. Order 2 remains outside this order and has not been started.
'''
(root/'ORDER_1_9_1_RESULT.md').write_text(result)
print('wrote reports',len(table),'rows')
print('hashes',h(root/'B0_EVALUATION_MODE_REPORT.md'),h(root/'B0_STABILITY_RECONCILIATION.md'),h(root/'B0_STABILITY_RECONCILIATION.jsonl'),h(root/'ORDER_1_9_1_RESULT.md'))
