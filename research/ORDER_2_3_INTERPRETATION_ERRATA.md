# Order 2.3 Interpretation Errata

## Status

This is a correction/addendum to the cold-start interpretation. It does not overwrite the preserved earlier finding or alter any source, result, snapshot, selector, Stockfish asset, or manifest.

## Earlier finding preserved

The earlier cold-start claim was: **“B1 was deliberately not wired into the app as a live decision path.”** The exact cold-start report containing that sentence was not located as a standalone archived file in the current research tree; the archived Order 2.2 report does preserve the contemporaneous real-path-gap conclusion. That earlier record remains preserved and is not rewritten.

## Corrected evidence

The later Order 2.3 evidence is internally consistent and directly contradicts the earlier interpretation for the frozen synthetic App path:

- Source chain in `order19/ORDER_2_3_CALL_PATH.md` (SHA-256 `143b7b15438378ddb82b4ad11f77871a42b930dac71742480bd41bb07e7f1df1`): `App.handleTurnAsync()` → `StockfishAdapter.analyze(fen, 8, 3)` → immutable snapshot → `GrimHybridSelector.select(snapshot)` → `playUciMove()` → `ChessSimulator.playMove()` → FEN update.
- Relevant source: `src/src/App.tsx` (SHA-256 `20e380e089d3b63c5aa55b465ec54122846e04270a5a0a2a2a21a96fdc23afc1`), with the B1 branch at lines 375–389 and move application at lines 397–412.
- Frozen B1 implementation: `src/src/simulator/GrimHybridSelector.ts` (SHA-256 `af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0`).
- Direct browser evidence: exactly one recorded `HYBRID_B1` transaction in `order19/ORDER_2_3_SMOKE_TRACE.jsonl` (SHA-256 `8615fa04fe77ecdd1223d51a24a5977aa7ea330e1bc4694ad4be8edd6abd7163`), selecting and applying `e7e6`; `searchCount=1`, `applicationStatus=APPLIED`, and a changed `afterFEN` are recorded.
- The five additional records in that JSONL are explicitly `evidenceClass=live-source-path-replay`, not browser sessions.

## Gate A reassessment

**Gate A — source-level integration: PASS.** The actual preserved App call graph reaches B1 in `HYBRID_B1` mode.

**Direct browser evidence: PASS, limited.** One browser transaction is directly recorded; this is not evidence of 75 independent browser sessions.

**Frozen-panel replay: PASS, limited.** The 75-position result is a replay through the application-source selector and move-application logic using immutable snapshots.

**Performance/strength: NOT ESTABLISHED.** No Elo, strength, superiority, or chess-improvement claim follows from this integration evidence.

## Provenance

The Order 2.3 cryptographic manifest is `order19/ORDER_2_3_CRYPTO_MANIFEST.txt` (SHA-256 `ab2211ba94fdc6fa5842d07f89e3fe579eea95c079a4e93056583c7cd73d59ce`). Stockfish JS/WASM and B1 hashes recorded there remain unchanged.
