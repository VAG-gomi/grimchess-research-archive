# Proof-to-Source Map

| Result/state | Source code | Runtime/raw artifact | Hash/verification |
|---|---|---|---|
| B1 selected 24/75 moves differently from HYBRID_B0 | `src/src/simulator/GrimHybridSelector.ts` | `order19/ORDER_3_POSITION_RESULTS.jsonl` | B1 hash `af789a...d9cb0`; panel hash in freeze manifest; Order 3 determinism report |
| B1 reached actual move application | `src/src/App.tsx`, `src/src/simulator/RuntimeDecisionBoundary.ts` | `order19/ORDER_2_3_DECISION_TRACE.jsonl`, `ORDER_2_3_SMOKE_TRACE.jsonl` | trace fields: selected move, applied move, after-FEN, source, snapshot identity |
| B0/B1 reference agreement | unchanged Stockfish adapter/assets plus selector | `ORDER_4_REFERENCE_RESULTS.jsonl`, raw runs | depth-16 report and manifest |
| B0/B1 searchmoves score delta | unchanged Stockfish worker protocol | `ORDER_4_1_REFERENCE_SCORE_RESULTS.jsonl`, raw runs | stability report and score summary |
| Feature ablation effects | `order19/order5_variants/*.js`, `run_order5.js` | `ORDER_5_ABLATION_RESULTS.jsonl`, run 2, reference results | six variant hashes and Order 5 reports |
| Historical module causal feasibility | preserved Old/F1 source snapshots and audit | `ORDER_6_MODULE_DEPENDENCY_MATRIX.json`, causal status, call graph | exact historical commit hashes and Order 6 manifest |

`RAW_EVIDENCE` and `SYNTHETIC_WORKSPACE` contain materialised copies. The original canonical paths remain in the synthetic workspace and are covered by the completion manifest.
