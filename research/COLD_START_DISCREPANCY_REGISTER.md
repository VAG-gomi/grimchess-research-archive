# Cold-Start Discrepancy Register — Order 6.7B

## D-001 — Order 2.3 live-path interpretation

- Earlier finding: B1 was said to be not wired into the live App path.
- Independent result: **corrected for the preserved synthetic App path**.
- Evidence: `order19/ORDER_2_3_LIVE_PATH_REPORT.md` (SHA `65c58a0cb9d5241f026b1f20cd67c879877438ad01a17074ea50f7c0e7bac13f`), `order19/ORDER_2_3_CALL_PATH.md` (SHA `143b7b15438378ddb82b4ad11f77871a42b930dac71742480bd41bb07e7f1df1`), `order19/ORDER_2_3_SMOKE_TRACE.jsonl` (SHA `8615fa04fe77ecdd1223d51a24a5977aa7ea330e1bc4694ad4be8edd6abd7163`), and `src/src/App.tsx` (SHA `20e380e089d3b63c5aa55b465ec54122846e04270a5a0a2a2a21a96fdc23afc1`).
- Exact direct evidence: one browser `HYBRID_B1` transaction; selected `e7e6` was applied and changed FEN.
- Boundary: five smoke-panel rows are source-path replays; the 75-position result is not 75 browser sessions.
- Correction document: `research/ORDER_2_3_INTERPRETATION_ERRATA.md`.

## D-002 — Older freeze manifest stale records

Exactly three current-file mismatches were found in the older freeze manifest. They are stale historical records, not repaired evidence. See `research/MANIFEST_ERRATA.md`.

## D-003 — Historical StockfishAdapter

Old and F1 adapter files are present and independently hashed, but the historical Order 6 manifest omitted them. Their hashes must not be conflated with the current synthetic adapter hash. See `research/MANIFEST_ERRATA.md`.

## D-004 — Cold-start source availability

No standalone cold-start report file containing the quoted “deliberately not wired” sentence was found in the archived research tree. The earlier interpretation is preserved here as a reported prior finding; the correction relies only on the available Order 2.3 source and raw trace evidence.
