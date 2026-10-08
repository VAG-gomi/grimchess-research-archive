# GRIMCHESS — ORDER 4: Frozen B1 Reference Evaluation

## Scope

This order evaluates the frozen **B1-FROZEN-001** selector against an isolated Stockfish 16 reference search at depth 16. The 75-position `RUNTIME_ELIGIBLE_PANEL` candidate snapshots are unchanged. B0 and B1 moves come from the paired Order 3 results; the reference worker receives only each position FEN and does not import or call the selector.

Reference protocol: browser Web Worker, `stockfish-nnue-16-single.js`, Stockfish 16 classical mode, `Threads=1`, `MultiPV=1`, `go depth 16`, fresh worker per run, two runs per position.

## Integrity and completeness

- Panel positions: **75**
- Reference records: **180** (90 source positions × 2 runs; the eligible 75-position panel accounts for 150 records)
- Positions with two reference runs: **75**
- Stable reference best move: **75/75**
- Reference depth actually observed on stable records: **Counter({16: 75})**
- `referenceOnly=true` records: **180**

## Agreement

Among the 75 positions with identical best moves in both depth-16 runs:

- B0 agreement with reference: **60/75 = 80.0%**
- B1 agreement with reference: **49/75 = 65.3%**
- Paired agreement change (B1 − B0): **-11 positions**

## Changed-position classification

Classifications are defined only for stable reference positions:

- Improving alignment: B0 disagrees, B1 agrees.
- Worsening alignment: B0 agrees, B1 disagrees.
- Maintaining: both agree, or both disagree.

| Classification | Count |
|---|---:|
| Improving alignment | 3 |
| Worsening alignment | 14 |
| Maintaining, both aligned | 46 |
| Maintaining, both misaligned | 12 |
| Reference unstable/missing | 0 |

Changed positions: **24** total; among stable references, **24**. Of stable changed positions, improving=3, worsening=14, maintaining=7.

## Interpretation boundary

This is a **reference-alignment and behavioural-shift measurement**, not an Elo estimate, strength claim, or claim of superior intelligence. A depth-16 Stockfish move is a comparator produced by the same frozen substrate family, not ground truth. Agreement is move identity only; no exact B0/B1 move score comparison was performed because this order did not use `searchmoves`.

## Reproducibility and artifacts

The per-position results are in `ORDER_4_REFERENCE_RESULTS.jsonl`. The raw paired browser output is preserved as `ORDER_4_REFERENCE_RUNS_RAW.jsonl`. Hashes and protocol details are in `ORDER_4_MANIFEST.md`.
