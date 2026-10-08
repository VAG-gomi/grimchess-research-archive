# GrimChess — MultiPV Baseline Comparison (Order 1.9.2)

## Classification

This is a separate baseline measurement. It is **not** a hybrid effect and does not use external architecture.

| Baseline | MultiPV | Depth | Transaction |
|---|---:|---:|---|
| B0-F1 | 1 | 8 | stored Order 1.9 run 1 |
| B0-EXP | 3 | 8 | stored Order 1.9 run 1 |

For each of the 90 positions, the comparison is literal:

`B0-F1 parsedBestMove == B0-EXP candidate[0].uci`

## Result

- `MULTIPV_EQUIVALENT`: **79/90**
- `MULTIPV_BASELINE_SHIFT`: **11/90**

Disagreement is a consequence of the different MultiPV search setting in this comparator. It is not attributed to a hybrid selector.

The position-level values are in `PAIRED_CANDIDATE_RESULTS.jsonl`.

## Control interpretation

A later B1 comparison must use B0-EXP's single MultiPV 3 candidate snapshot. It must not compare a separately regenerated B1 candidate set with B0-F1 or B0-EXP.
