# GrimChess — B0 Stability Reconciliation (Order 1.9.1)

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
| `defensive-01` | e8d7<br>e8d7<br>e8d7 | e8d7<br>e8d7<br>e8d7 | e8d7<br>e8d7<br>e8d7 | e8e7<br>e8e7<br>e8e7 | e8f7<br>e8f7<br>e8f7 | YES | YES | YES | YES |
| `defensive-02` | f2e1<br>f2e1<br>f2e1 | f2e1<br>f2e1<br>f2e1 | f2e1<br>f2e1<br>f2e1 | f2e2<br>f2e2<br>f2e2 | f2e3<br>f2g3<br>f2f3 | NO | YES | YES | NO |
| `defensive-03` | e1d1<br>e1d1<br>e1d1 | e1d1<br>e1d1<br>e1d1 | e1d1<br>e1d1<br>e1d1 | e1f1<br>e1f1<br>e1f1 | e1d2<br>e1d2<br>e1d2 | YES | YES | YES | YES |
| `defensive-04` | e8d7<br>e8d7<br>e8d7 | e8d7<br>e8d7<br>e8d7 | e8d7<br>e8d7<br>e8d7 | e8e7<br>e8e7<br>e8e7 | e8f7<br>e8f7<br>e8f7 | YES | YES | YES | YES |
| `defensive-05` | d8c7<br>d8c7<br>d8c7 | d8c7<br>d8c7<br>d8c7 | d8c7<br>d8c7<br>d8c7 | d8d7<br>d8d7<br>d8d7 | d8e7<br>d8e7<br>d8e7 | YES | YES | YES | YES |
| `defensive-06` | e1d1<br>e1d1<br>e1d1 | e1d1<br>e1d1<br>e1d1 | e1d1<br>e1d1<br>e1d1 | e1f1<br>e1f1<br>e1f1 | e1d2<br>e1d2<br>e1d2 | YES | YES | YES | YES |
| `defensive-07` | e8d7<br>e8d7<br>e8d7 | e8d7<br>e8d7<br>e8d7 | e8d7<br>e8d7<br>e8d7 | e8e7<br>e8e7<br>e8e7 | e8f7<br>e8f7<br>e8f7 | YES | YES | YES | YES |
| `defensive-08` | e2e1q<br>e2e1q<br>e2e1q | e2e1q<br>e2e1q<br>e2e1q | e2e1q<br>e2e1q<br>e2e1q | e2e1r<br>e2e1r<br>e2e1r | e2e1b<br>e2e1b<br>e2e1b | YES | YES | YES | YES |
| `defensive-09` | e1d1<br>e1d1<br>e1d1 | e1d1<br>e1d1<br>e1d1 | e1d1<br>e1d1<br>e1d1 | e1f1<br>e1f1<br>e1f1 | e1d2<br>e1d2<br>e1d2 | YES | YES | YES | YES |
| `defensive-10` | e8d7<br>e8d7<br>e8d7 | e8d7<br>e8d7<br>e8d7 | e8d7<br>e8d7<br>e8d7 | e8e7<br>e8e7<br>e8e7 | e8f7<br>e8f7<br>e8f7 | YES | YES | YES | YES |
| `defensive-11` | g3f2<br>g3f2<br>g3f2 | g3f2<br>g3f2<br>g3f2 | g3f2<br>g3f2<br>g3f2 | g3g4<br>g3h4<br>g3f3 | g3f4<br>g3g4<br>g3g4 | NO | YES | YES | NO |
| `defensive-12` | e1d1<br>e1d1<br>e1d1 | e1d1<br>e1d1<br>e1d1 | e1d1<br>e1d1<br>e1d1 | e1f1<br>e1f1<br>e1f1 | e1d2<br>e1d2<br>e1d2 | YES | YES | YES | YES |
| `defensive-13` | e8d7<br>e8d7<br>e8d7 | e8d7<br>e8d7<br>e8d7 | e8d7<br>e8d7<br>e8d7 | e8e7<br>e8e7<br>e8e7 | e8f7<br>e8f7<br>e8f7 | YES | YES | YES | YES |
| `defensive-14` | g1f1<br>g1f1<br>g1f1 | g1f1<br>g1f1<br>g1f1 | g1f1<br>g1f1<br>g1f1 | g1h1<br>g1h1<br>g1h1 | g1f2<br>g1f2<br>g1f2 | YES | YES | YES | YES |
| `defensive-15` | e1d1<br>e1d1<br>e1d1 | e1d1<br>e1d1<br>e1d1 | e1d1<br>e1d1<br>e1d1 | e1f1<br>e1f1<br>e1f1 | e1d2<br>e1d2<br>e1d2 | YES | YES | YES | YES |
| `dynamic-01` | e1e2<br>e1e2<br>e1e2 | e1e2<br>e1e2<br>e1e2 | e1e2<br>e1e2<br>e1e2 | e4g2<br>e4g2<br>e4g2 | e4h1<br>e4h1<br>e4h1 | YES | YES | YES | NO |
| `dynamic-02` | g5h4<br>g5h4<br>g5h4 | g5h4<br>g5h4<br>g5h4 | g5h4<br>g5h4<br>g5h4 | g5g6<br>g5g6<br>g5g6 | g5e7<br>g5d8<br>g5e7 | NO | YES | YES | NO |
| `dynamic-03` | g1e2<br>c2c3<br>c2c3 | c1b3<br>c2c3<br>c2c3 | c1b3<br>c2c3<br>c2c3 | c2c3<br>g1e2<br>g1e2 | g1e2<br>c1b3<br>f3f4 | NO | NO | NO | NO |
| `dynamic-04` | f6g5<br>f6g5<br>f6g5 | f6g5<br>f6g5<br>f6g5 | f6g5<br>f6g5<br>f6g5 | f4d3<br>f4d3<br>f4d3 | f5d3<br>f4g2<br>f5e6 | NO | YES | YES | NO |
| `dynamic-05` | g4h5<br>g4h5<br>g4h5 | g4h5<br>g4h5<br>g4h5 | g4h5<br>g4h5<br>g4h5 | a1b1<br>b2d3<br>b2d3 | b2d3<br>a1b1<br>a1b1 | NO | YES | YES | NO |
| `dynamic-06` | c6b7<br>f1e1<br>c6b7 | h7g5<br>f1e1<br>c6b7 | h7g5<br>f1e1<br>c6b7 | f1e1<br>c6b7<br>f1e1 | c6b7<br>d2e1<br>h7g5 | NO | NO | NO | NO |
| `dynamic-07` | d6f4<br>d6f4<br>d6f4 | d6f4<br>d6f4<br>d6f4 | d6f4<br>d6f4<br>d6f4 | a7c6<br>a7c6<br>a7b5 | a7b5<br>a7b5<br>a7c6 | NO | YES | YES | NO |
| `dynamic-08` | d2b4<br>d2b4<br>d2b4 | d2b4<br>d2b4<br>d2b4 | d2b4<br>d2b4<br>d2b4 | b5c6<br>b5c6<br>b5c6 | e3e6<br>e3e6<br>e3e6 | YES | YES | YES | NO |
| `dynamic-09` | f8h6<br>f8h6<br>f8h6 | f8h6<br>f8h6<br>f8h6 | f8h6<br>f8h6<br>f8h6 | d5c3<br>d4c3<br>h5f4 | d4c3<br>h5f4<br>d4c3 | NO | YES | YES | NO |
| `dynamic-10` | h4f3<br>h4f3<br>h4f5 | h4f3<br>h4f3<br>h4f5 | h4f3<br>h4f3<br>h4f5 | h4f5<br>h4f5<br>h4f3 | h4g6<br>h4g6<br>h4g6 | NO | NO | NO | NO |
| `endgame-01` | e4d4<br>d2c3<br>e4h4 | e4e3<br>d2e2<br>e4h4 | e4e3<br>d2e2<br>e4h4 | d2c3<br>d2c3<br>d2c3 | e4d4<br>e4h4<br>e4d4 | NO | NO | NO | NO |
| `endgame-02` | c6d5<br>c6d5<br>c6d5 | c6d5<br>c6d5<br>c6d5 | c6d5<br>c6d5<br>c6d5 | c6d6<br>c6d7<br>c6d6 | c6c7<br>c6d6<br>c6d7 | NO | YES | YES | NO |
| `endgame-03` | e2d1<br>e2d1<br>e2d1 | e2d1<br>e2d1<br>e2d1 | e2d1<br>e2d1<br>e2d1 | e2f1<br>e2f1<br>e2f1 | e2d3<br>e2d3<br>e2d3 | YES | YES | YES | YES |
| `endgame-04` | a5b3<br>a5b3<br>a5b3 | a5b3<br>a5b3<br>a5b3 | a5b3<br>a5b3<br>a5b3 | a5c4<br>a5c4<br>a5c4 | a5c6<br>a5c6<br>a5c6 | YES | YES | YES | YES |
| `endgame-05` | g1h2<br>c1c5<br>c1f1 | c1c3<br>c1c3<br>c1e1 | c1c3<br>c1c3<br>c1e1 | g1h2<br>c1c2<br>c1f1 | c1c4<br>c1c7<br>g1f2 | NO | NO | NO | NO |
| `endgame-06` | b7c8<br>b7c7<br>b7c7 | b7c8<br>b7c7<br>b7c7 | b7c8<br>b7c7<br>b7c7 | b7c7<br>b7c6<br>b7c8 | b7c6<br>b7c8<br>b7c6 | NO | NO | NO | NO |
| `endgame-07` | e4e5<br>e4e5<br>e4e5 | e4e5<br>e4e5<br>e4e5 | e4e5<br>e4e5<br>e4e5 | f2e1<br>f2e1<br>f2e1 | f2f1<br>f2f1<br>f2f1 | YES | YES | YES | YES |
| `endgame-08` | e2d1<br>e2d1<br>e2d1 | e2d1<br>e2d1<br>e2d1 | e2d1<br>e2d1<br>e2d1 | e2f1<br>e2f1<br>e2f1 | e2d3<br>e2d3<br>e2d3 | YES | YES | YES | YES |
| `endgame-09` | c6b4<br>c6b4<br>c6b4 | c6b4<br>c6b4<br>c6b4 | c6b4<br>c6b4<br>c6b4 | c6d4<br>c6d4<br>c6d4 | c6a5<br>c6a5<br>c6a5 | YES | YES | YES | YES |
| `endgame-10` | c2g2<br>c2g2<br>c2g2 | c2g2<br>c2g2<br>c2g2 | c2g2<br>c2g2<br>c2g2 | g1f2<br>c2h2<br>g1f2 | c2h2<br>c2c8<br>g1g2 | NO | YES | YES | NO |
| `endgame-11` | c6d7<br>c6d7<br>c6d6 | c6d7<br>c6c7<br>c6d7 | c6d7<br>c6c7<br>c6d7 | c6c7<br>c6d7<br>c6c7 | c6c5<br>c6d6<br>c6d5 | NO | NO | NO | NO |
| `endgame-12` | e4e5<br>e4e5<br>e4e5 | e4e5<br>e4e5<br>e4e5 | e4e5<br>e4e5<br>e4e5 | e2d1<br>e2d1<br>e2d1 | e2e1<br>e2e1<br>e2e1 | YES | YES | YES | YES |
| `endgame-13` | e2d1<br>e2d1<br>e2d1 | e2d1<br>e2d1<br>e2d1 | e2d1<br>e2d1<br>e2d1 | e2f1<br>e2f1<br>e2f1 | e2d3<br>e2d3<br>e2d3 | YES | YES | YES | YES |
| `endgame-14` | a2c1<br>a2c1<br>a2c1 | a2c1<br>a2c1<br>a2c1 | a2c1<br>a2c1<br>a2c1 | a2c3<br>a2c3<br>a2c3 | a2b4<br>a2b4<br>a2b4 | YES | YES | YES | YES |
| `endgame-15` | e2e3<br>g1f2<br>g1f2 | g1f2<br>g1f2<br>e2e4 | g1f2<br>g1f2<br>e2e4 | e2e7<br>e2h2<br>e2f2 | e2h2<br>e2e4<br>e2h2 | NO | NO | NO | NO |
| `positional-trap-01` | e4e5<br>e4e5<br>e4e5 | e4e5<br>e4e5<br>e4e5 | e4e5<br>e4e5<br>e4e5 | g6h8<br>g6h8<br>g6h8 | g6f8<br>g6f8<br>g6f8 | YES | YES | YES | NO |
| `positional-trap-02` | d5c4<br>d5c4<br>d5c4 | d5c4<br>d5c4<br>d5c4 | d5c4<br>d5c4<br>d5c4 | a7a6<br>a7a6<br>a7a6 | b8c6<br>b8c6<br>b8c6 | YES | YES | YES | NO |
| `positional-trap-03` | f4e5<br>f4e5<br>f4e5 | f4e5<br>f4e5<br>f4e5 | f4e5<br>f4e5<br>f4e5 | d4e5<br>d4e5<br>d4e5 | c4c5<br>c4c5<br>c4c5 | YES | YES | YES | NO |
| `positional-trap-04` | c6b5<br>c6b5<br>c6b5 | c6b5<br>c6b5<br>c6b5 | c6b5<br>c6b5<br>c6b5 | d6d7<br>d6d8<br>d6d8 | d6d8<br>d6d7<br>d6d7 | NO | YES | YES | NO |
| `positional-trap-05` | c7a6<br>c7a6<br>c7a6 | c7a6<br>c7a6<br>c7a6 | c7a6<br>c7a6<br>c7a6 | e4h7<br>e4h7<br>e4h7 | b2b4<br>b2b4<br>b2b4 | YES | YES | YES | NO |
| `positional-trap-06` | b4a5<br>b4a5<br>b4a5 | b4a5<br>b4a5<br>b4a5 | b4a5<br>b4a5<br>b4a5 | a4b3<br>a4b3<br>a4c6 | a4c6<br>a4c6<br>a4b3 | NO | YES | YES | NO |
| `positional-trap-07` | d6e5<br>d6e5<br>d6e5 | d6e5<br>d6e5<br>d6e5 | d6e5<br>d6e5<br>d6e5 | f6d5<br>f6d5<br>f6d5 | f8g7<br>f6g8<br>f8g7 | NO | YES | YES | NO |
| `positional-trap-08` | f5h5<br>f5h5<br>f5h5 | f5h5<br>f5h5<br>f5h5 | f5h5<br>f5h5<br>f5h5 | f5f3<br>f5a5<br>f5a5 | f5a5<br>f5b5<br>f5b5 | NO | YES | YES | NO |
| `positional-trap-09` | h5g4<br>h5g4<br>h5g4 | h5g4<br>h5g4<br>h5g4 | h5g4<br>h5g4<br>h5g4 | b4c3<br>b4c3<br>b4c3 | d8f6<br>d8f6<br>d8f6 | YES | YES | YES | NO |
| `positional-trap-10` | d2c3<br>d2c3<br>d2c3 | d2c3<br>d2c3<br>d2c3 | d2c3<br>d2c3<br>d2c3 | f5c8<br>f5c8<br>f5c8 | b2c3<br>b2c3<br>b2c3 | YES | YES | YES | NO |
| `strategic-01` | e4e5<br>e4e5<br>e4e5 | e4e5<br>e4e5<br>e4e5 | e4e5<br>e4e5<br>e4e5 | g6h8<br>g6h8<br>g6h8 | g6e5<br>g6e5<br>g6e5 | YES | YES | YES | NO |
| `strategic-02` | d5c4<br>d5c4<br>d5c4 | d5c4<br>d5c4<br>d5c4 | d5c4<br>d5c4<br>d5c4 | a7a6<br>a7a6<br>a7a6 | h6f5<br>h6f5<br>h6f5 | YES | YES | YES | NO |
| `strategic-03` | a3d6<br>d4e5<br>a3d6 | a3d6<br>d4e5<br>a3d6 | a3d6<br>d4e5<br>a3d6 | d4e5<br>a3d6<br>d4e5 | f5h7<br>f5h7<br>f5h7 | NO | NO | NO | NO |
| `strategic-04` | c6b5<br>c6b5<br>c6b5 | c6b5<br>c6b5<br>c6b5 | c6b5<br>c6b5<br>c6b5 | f7f6<br>h7h6<br>h7h6 | h7h6<br>f7f6<br>f7f6 | NO | YES | YES | NO |
| `strategic-05` | e8f6<br>e8f6<br>e8f6 | e8f6<br>e8f6<br>e8f6 | e8f6<br>e8f6<br>e8f6 | g1e2<br>g1e2<br>g1e2 | e4f3<br>d2d3<br>e8g7 | NO | YES | YES | NO |
| `strategic-06` | c6d7<br>c6d7<br>c6d7 | c6d7<br>c6d7<br>c6d7 | c6d7<br>c6d7<br>c6d7 | c6b7<br>f1e1<br>f1e1 | g5e6<br>c6b7<br>g5f7 | NO | YES | YES | NO |
| `strategic-07` | d5c4<br>d5c4<br>e6e5 | d5c4<br>e6e5<br>e6e5 | d5c4<br>e6e5<br>e6e5 | a7b5<br>d5c4<br>d5c4 | e6e5<br>a7b5<br>a7b5 | NO | NO | NO | NO |
| `strategic-08` | b5c6<br>b5c6<br>b5c6 | b5c6<br>b5c6<br>b5c6 | b5c6<br>b5c6<br>b5c6 | g1e2<br>g1e2<br>g1e2 | b5e2<br>b5e2<br>b5e2 | YES | YES | YES | NO |
| `strategic-09` | d5f4<br>d5f4<br>d5f4 | d5f4<br>d5f4<br>d5f4 | d5f4<br>d5f4<br>d5f4 | b8c8<br>b8c8<br>b8c8 | b8d8<br>b8a8<br>b8d8 | NO | YES | YES | NO |
| `strategic-10` | h4f3<br>h4f3<br>h4f3 | h4f3<br>h4f3<br>h4f3 | h4f3<br>h4f3<br>h4f3 | h4f5<br>h4f5<br>h4f5 | h4g6<br>h4g6<br>d2d3 | NO | YES | YES | NO |
| `strategic-11` | f3h5<br>f3h5<br>f3h5 | f3h5<br>f3h5<br>f3h5 | f3h5<br>f3h5<br>f3h5 | h4f5<br>h4f5<br>h4f5 | b2b4<br>h4g6<br>b2b4 | NO | YES | YES | NO |
| `strategic-12` | c8d7<br>e6f5<br>e6f5 | e6f5<br>e6f5<br>e6f5 | e6f5<br>e6f5<br>e6f5 | c8d7<br>c8d7<br>c8d7 | f8e7<br>f8e7<br>f8e7 | YES | YES | YES | NO |
| `strategic-13` | b4d6<br>b4d6<br>b4d6 | b4d6<br>b4d6<br>b4d6 | b4d6<br>b4d6<br>b4d6 | b4d2<br>b4d2<br>b4d2 | b4c3<br>b4c3<br>b4c3 | YES | YES | YES | NO |
| `strategic-14` | f8d8<br>f4g2<br>f4g2 | f4g2<br>f8d8<br>f8d8 | f4g2<br>f8d8<br>f8d8 | f8d8<br>f4g2<br>f4g2 | b7b6<br>b8d7<br>b8d7 | NO | NO | NO | NO |
| `strategic-15` | d3h7<br>d3h7<br>d3h7 | d3h7<br>d3h7<br>d3h7 | d3h7<br>d3h7<br>d3h7 | c3b4<br>c3b4<br>c3b4 | d3e2<br>d3e2<br>h3h4 | NO | YES | YES | NO |
| `strategic-16` | c1d2<br>c1d2<br>c1d2 | c1d2<br>c1d2<br>c1d2 | c1d2<br>c1d2<br>c1d2 | d1g4<br>d1g4<br>d1g4 | d1d2<br>b1d2<br>b1d2 | NO | YES | YES | NO |
| `strategic-17` | c5d3<br>c5d3<br>c5d3 | c5d3<br>c5d3<br>c6a7 | c5d3<br>c5d3<br>c6a7 | a8a7<br>a8a7<br>c5d3 | c6a7<br>c6a7<br>a8a7 | NO | NO | NO | NO |
| `strategic-18` | f3e5<br>f3e5<br>f3e5 | f3e5<br>f3e5<br>f3e5 | f3e5<br>f3e5<br>f3e5 | b5d7<br>b5d7<br>b5d7 | c3c4<br>g2h3<br>g2h3 | NO | YES | YES | NO |
| `strategic-19` | e4d3<br>e4d3<br>e4d3 | e4d3<br>e4d3<br>e4d3 | e4d3<br>e4d3<br>e4d3 | b5d3<br>b5d3<br>b5d3 | b5c6<br>b5c6<br>b5c6 | YES | YES | YES | NO |
| `strategic-20` | d7c5<br>d7e5<br>d7c5 | d7c5<br>d7c5<br>d7c5 | d7c5<br>d7c5<br>d7c5 | d7e5<br>d7e5<br>b4a5 | b4a5<br>b4a5<br>d7e5 | NO | YES | YES | NO |
| `tactical-01` | c2c4<br>c2c4<br>c2c4 | c2c4<br>c2c4<br>c2c4 | c2c4<br>c2c4<br>c2c4 | b1c3<br>b5a4<br>b5a4 | b5a4<br>b1c3<br>b1a3 | NO | YES | YES | NO |
| `tactical-02` | f5e4<br>f5e4<br>f5e4 | f5e4<br>f5e4<br>f5e4 | f5e4<br>f5e4<br>f5e4 | e7e5<br>f8g7<br>e7e5 | e7e6<br>e7e6<br>f8g7 | NO | YES | YES | NO |
| `tactical-03` | d2d4<br>d2d4<br>e2e3 | d2d4<br>g1f3<br>d2d4 | d2d4<br>g1f3<br>d2d4 | e2e3<br>b1c3<br>b1c3 | c4d5<br>e2e3<br>g1f3 | NO | NO | NO | NO |
| `tactical-04` | e7e6<br>a6c7<br>e7e6 | e7e6<br>c8b7<br>c8b7 | e7e6<br>c8b7<br>c8b7 | d6d5<br>d6d5<br>e7e6 | a6c7<br>e7e6<br>a6c7 | NO | NO | NO | NO |
| `tactical-05` | h4g5<br>h4g5<br>h4g5 | h4g5<br>h4g5<br>h4g5 | h4g5<br>h4g5<br>h4g5 | b1c3<br>b1c3<br>b1c3 | e2e3<br>e2e3<br>b4b5 | NO | YES | YES | NO |
| `tactical-06` | b1d2<br>d3d4<br>d3d4 | d3d4<br>d3d4<br>d3d4 | d3d4<br>d3d4<br>d3d4 | b1d2<br>b1d2<br>b1d2 | g1f3<br>g1f3<br>g1f3 | YES | YES | YES | NO |
| `tactical-07` | f5e4<br>f5e4<br>f5e4 | f5e4<br>f5e4<br>f5e4 | f5e4<br>f5e4<br>f5e4 | a5b4<br>e7e5<br>a5b4 | e7e5<br>a5b4<br>e7e5 | NO | YES | YES | NO |
| `tactical-08` | f1g2<br>f1g2<br>f1g2 | f1g2<br>d5f4<br>d5f4 | f1g2<br>d5f4<br>d5f4 | d5f4<br>f1g2<br>f1g2 | e3e4<br>e3e4<br>f1d3 | NO | NO | NO | NO |
| `tactical-09` | g5f4<br>g5f4<br>g5f4 | g5f4<br>g5f4<br>g5f4 | g5f4<br>g5f4<br>g5f4 | g8f6<br>g8f6<br>g8f6 | b8d7<br>b8d7<br>b8d7 | YES | YES | YES | NO |
| `tactical-10` | b1a3<br>b1a3<br>e2e3 | b1a3<br>e2e3<br>e2e3 | b1a3<br>e2e3<br>e2e3 | e2e3<br>b1a3<br>e2e4 | e2e4<br>e2e4<br>b1a3 | NO | NO | NO | NO |
| `tactical-11` | e4d5<br>e4d5<br>e4d5 | e4d5<br>c3d5<br>c3d5 | e4d5<br>c3d5<br>c3d5 | c3d5<br>e4d5<br>e4d5 | d1h5<br>d1h5<br>d1h5 | NO | NO | NO | NO |
| `tactical-12` | e5c6<br>e5c6<br>e5c6 | e5c6<br>g8f6<br>e5c6 | e5c6<br>g8f6<br>e5c6 | c7c5<br>e5c6<br>c7c5 | h7h5<br>c7c5<br>h7h5 | NO | NO | NO | NO |
| `tactical-13` | c1b2<br>c1b2<br>c1b2 | c1b2<br>c1b2<br>c1b2 | c1b2<br>c1b2<br>c1b2 | g1f3<br>f4g5<br>f4g5 | f4g5<br>b1c3<br>g1f3 | NO | YES | YES | NO |
| `tactical-14` | c6d4<br>c6d4<br>c6d4 | c6d4<br>c6d4<br>c6d4 | c6d4<br>c6d4<br>c6d4 | b7b5<br>b7b5<br>b7b5 | a7a5<br>a7a5<br>f6d4 | NO | YES | YES | NO |
| `tactical-15` | c5b6<br>c5b6<br>c5b6 | c5b6<br>c5b6<br>c5b6 | c5b6<br>c5b6<br>c5b6 | e2e3<br>a3c2<br>e2e3 | a3c2<br>e2e3<br>a3c2 | NO | YES | YES | NO |
| `tactical-16` | e2e4<br>b1c3<br>b1c3 | f1g2<br>b1c3<br>f1g2 | f1g2<br>b1c3<br>f1g2 | b1c3<br>g1h3<br>b1c3 | e2e4<br>f4e5<br>g1h3 | NO | NO | NO | NO |
| `tactical-17` | d7d5<br>a3b2<br>a3b2 | d7d5<br>d7d5<br>a3b2 | d7d5<br>d7d5<br>a3b2 | g8f6<br>a3b2<br>d7d5 | a3b2<br>e7e5<br>g8f6 | NO | NO | NO | NO |
| `tactical-18` | g5f7<br>g5f7<br>c4a3 | g5f7<br>c4a3<br>g5f7 | g5f7<br>c4a3<br>g5f7 | b2a3<br>g5f7<br>c4a3 | c4a3<br>g5e6<br>g5e6 | NO | NO | NO | NO |
| `tactical-19` | b5b4<br>b5b4<br>b5b4 | b8c6<br>b8c6<br>b5b4 | b8c6<br>b8c6<br>b5b4 | c8b7<br>b5b4<br>c8b7 | b5b4<br>c8b7<br>a7a6 | NO | NO | NO | NO |
| `tactical-20` | g4f5<br>g4f5<br>g4f5 | d1c2<br>g4f5<br>g4f5 | d1c2<br>g4f5<br>g4f5 | g4f5<br>d2d3<br>b2b4 | d2d3<br>b2b4<br>d1c2 | NO | NO | NO | NO |

## Interpretation boundary

The report distinguishes **OBSERVED VARIATION** from **CAUSE OF VARIATION**. The corrected data establishes that move changes are reflected in both `bestmove` and `candidate[0]`; it does not establish whether the underlying cause is hash state, worker lifecycle, browser scheduling, search implementation, state leakage, or another engine/runtime factor.

No external architecture influenced any recorded selection. B0-F1 and B0-EXP values were not replaced; only the defective stability calculation is corrected in this report.
