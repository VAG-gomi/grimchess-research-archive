# Evidence Ledger

| Evidence class | Canonical location | Status | Boundary |
|---|---|---|---|
| Historical forensic source | `/home/ubuntu/grimchess-old-forensic` | Preserved authoritative archive | Historical source evidence, not proof of runtime causality |
| F1 forensic source | `/home/ubuntu/grimchess-f1-forensic` | Preserved forensic branch | Current/F1 source and instrumentation evidence |
| Derived comparison | `/home/ubuntu/grimchess-version-examination` | Preserved analytical repository | Derived analysis; not runtime authority |
| Synthetic build/reproduction | `build-config/`, root build reports | Preserved | Synthetic compatibility reconstruction ≠ historical F1 runtime |
| Frozen Stockfish assets | `src/dist/stockfish/` | Hash-preserved | Base substrate not modified |
| Immutable candidates | `order19/candidate_snapshots.jsonl` | Hash-preserved | Candidate membership fixed for Orders 2–6 |
| Eligible panel | `order19/RUNTIME_ELIGIBLE_PANEL.jsonl` | Hash-preserved | 75-position paired panel |
| B1 selector | `src/src/simulator/GrimHybridSelector.ts` | Hash-preserved | B1-FROZEN-001; no retuning |
| Runtime traces | `order19/ORDER_2_3_*`, `tests/runtime_forensic_controlled_test.jsonl` | Preserved | Causal path evidence bounded to synthetic environment |
| Reference results | `order19/ORDER_4_*`, `ORDER_4_1_*` | Preserved | Substrate-relative reference procedure |
| Ablation results | `order19/ORDER_5_*` | Preserved | Selector-only leave-one-component-out evidence |
| Historical module audit | `order19/ORDER_6_*` | Preserved | Feasibility audit; no activation |
| Freeze instruction | `research/ORDERS/ORDER_6_5.md` | Exact attachment preserved | Archive/freeze authorization |

## Evidence status rule

Reports and tests demonstrate only the claims stated in their own scope. A source implementation is not evidence that it was executed in production; execution is not evidence that it changed the final move; a changed move is not evidence of improved performance.
