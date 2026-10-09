# Archive File Closure Report — Order 6.7B

## Independent closure result

The remote recovery branch `archive-correction/order-6.7a-file-recovery` was inspected directly at head `71bc52263972bb243724457044256b4d89156e5d`. The expected recovery commit `14be8e8bc31d59143b9050cfc27b48cc289df6c6` is an ancestor.

| Classification | Count |
|---|---:|
| MATCH | 664 |
| RECOVERY_MATCH | 97 |
| MISMATCH | 0 |
| MISSING | 0 |
| UNAVAILABLE | 0 |
| **Total** | **761** |

The 97 recovery entries independently group as **83 Android** and **14 distribution**. Each remote Git blob was read and SHA-256 compared with the unchanged original completion manifest and the Order 6.7A recovery table.

## Integrity boundary

Canonical branch `research-freeze/order-6` remains `77291452a6df18f39bb2ce14add1d0fd75fc2d2d`; freeze tag remains `34b4b7cc7b6e004b277433265426abdc716fde75`; completion tag remains `3328f0cd6fec8405ac4f9d16e2611df343e6ad7a`. Protected B1, Stockfish, snapshots, raw results, and historical source snapshots were not modified.

The full machine-readable reconciliation is `research/ORDER_6_7B_FULL_MANIFEST_RECONCILIATION.tsv`.
