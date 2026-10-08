# GrimChess — B1 Failure Report (Order 2)

## Panel failures

The 90-position controlled panel produced **0 B1 failures** and **90 successful B1 selections**.

No panel record silently converted a failure into hybrid success. Each record carries `b1Status`, `b1FallbackUsed`, `selectionSource`, and `failureReason`.

## Failure policy

If external scoring throws, candidate data is malformed, candidates are absent, or legality fails:

```text
b1Status = FAILED
fallbackMove = B0 candidate[0] when available
selectionSource = b0-fallback
```

Fallback is explicitly distinguished from `selectionSource=grim-hybrid`.

## Negative controls

The selector control test exercised:

| Case | Result |
|---|---|
| Normal snapshot | `SELECTED` |
| Repeated normal snapshot | Identical deterministic result |
| Empty candidate set | `FAILED`; no invented move; no fallback available because B0 has no candidate |
| Illegal candidate | `FAILED`; explicit B0-fallback value preserved; legality false |
| Malformed UCI candidate | `FAILED`; explicit validation reason |

These are failure-path controls, not additional Stockfish searches.

## Panel integrity

- Candidate set unchanged: **90/90**
- Snapshot byte identity preserved: **90/90**
- B1 selected move was a candidate: **90/90**
- B1 selected move legal: **90/90**
- Additional Stockfish searches: **0**
