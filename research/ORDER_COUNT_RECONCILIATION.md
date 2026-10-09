# Order Count Reconciliation — Order 6.7B

## Inventory basis

The archived `research/ORDERS/` directory contains **19 instruction files** before this correction branch: 16 experimental-order files, two archival/reproducibility-order files (`ORDER_6_5.md`, `ORDER_6_6.md`), and one explicit non-execution record (`ORDER_7_NOT_EXECUTED.md`).

## Chronology

| Class | Files / stages | Status | Evidence boundary |
|---|---|---|---|
| Experimental orders | `ORDER_0`, `ORDER_1`, `ORDER_1_5`, `ORDER_1_8`, `ORDER_1_9`, `ORDER_1_9_1`, `ORDER_1_9_2`, `ORDER_2`, `ORDER_2_1`, `ORDER_2_2`, `ORDER_2_3`, `ORDER_3`, `ORDER_4`, `ORDER_4_1`, `ORDER_5`, `ORDER_6` | Executed/verified/partial as recorded in `research/EXPERIMENT_REGISTRY.md` | Registered experiment records and canonical reports/results |
| Archival orders | `ORDER_6_5.md`, `ORDER_6_6.md` | Archival/freeze and publication work | Archive instructions, manifests, provenance, and Git records |
| Explicitly unexecuted | `ORDER_7_NOT_EXECUTED.md` | NOT_EXECUTED | No PredictionMap selector construction or activation |
| Recovery suborder | 6.7A | Completed on branch `archive-correction/order-6.7a-file-recovery` | Exact recovery records and remote closure verification |
| Verification suborder | 6.7B | This branch; archival only | Independent closure, errata, chronology, and interpretation records |

## Explaining the reported “21 experimental orders”

The archived files do not support calling 21 files experimental orders. The file inventory supports 16 experimental IDs, one explicit unexecuted Order 7 record, and two archival orders. The reported count likely mixed experimental orders with archival orders and/or suborders and session-level stages. The exact cold-start report or verbatim instruction that produced the number 21 is not present as an exportable file, so no stronger reconstruction is claimed.

`ORDER_2_2` is retained as **PARTIALLY_EXECUTED** because its report documents a real-path gap. `ORDER_2_3` is a later verified integration stage and supersedes that interpretation for the preserved modified synthetic App path; it does not retroactively change the historical status of Order 2.2.
