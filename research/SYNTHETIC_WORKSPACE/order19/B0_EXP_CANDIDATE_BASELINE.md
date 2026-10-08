# B0-EXP Candidate-Generation Baseline

## Classification

**Environment:** SYNTHETIC COMPATIBILITY RECONSTRUCTION.

**B0-EXP** is a disposable controlled measurement path using the same frozen Stockfish JS/WASM assets and depth 8 as B0-F1, but requesting `MultiPV 3`. It does not change the application path and does not implement Proto-Hybrid.

```text
FEN → frozen Stockfish → MultiPV 3 → depth 8 → parsed candidate[0] → Stockfish selection
```

## Candidate contract

Each parsed candidate contains:

- `uci` move
- legal move status validated against the position FEN
- Stockfish rank
- Stockfish score
- score type (`cp` or `mate` when exposed)
- principal variation when exposed
- actual depth, seldepth, time, nodes, and nps when exposed

No ForceModel, PredictionMap, Paradox, contradiction, probability, symbolic weight, or external score is attached.

## Paired baseline invariant

For every B0-EXP decision, `candidate[0].uci` must equal the Stockfish `bestmove` parsed from the same MultiPV 3 call. Result: **270/270 records passed**.

The B0-EXP candidate set is therefore the comparator that a later B1 experiment must reuse exactly.

## Resource budget

| Item | B0-EXP value |
|---|---:|
| Positions | 90 |
| Repeated runs | 3 |
| Engine invocations | 270 |
| Search depth | requested 8; actual range 8–8 |
| MultiPV | 3 |
| Mean response time | 250.59 ms |
| Candidate-count distribution | {"3":270} |

The B1 experiment must not add hidden Stockfish searches without recording them, and must use the identical candidate-generation call before any external re-ranking.

## Special parser policies

| State | Deterministic policy |
|---|---|
| NORMAL MULTIPV | Use the available legal candidates in Stockfish rank order; selection remains candidate[0]. |
| MATE SCORE | Retain the legal mate-scored candidate with scoreType=mate; do not convert it to cp or probability. |
| BESTMOVE ONLY | Use the legal Stockfish bestmove as a deterministic fallback and log candidateState=BESTMOVE ONLY; do not manufacture a candidate score. |
| EMPTY CANDIDATE SET | Mark the position invalid for the hybrid experiment; do not substitute another engine output. |

Observed state counts are recorded in the B0-F1 and B0-EXP summaries and per-position JSONL.

## Prohibition preserved

B0-EXP does not permit external architecture influence. `selectionSource` is `stockfish` for every record.
