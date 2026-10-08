# B0 Determinism Report

## Environment

**SYNTHETIC COMPATIBILITY RECONSTRUCTION**; source commit `1d09c9a0efa27c0a61f97cf345ac8c909419d5fa`; frozen assets and lockfiles are hash-recorded in the companion baseline reports.

## Method

The unchanged 90-position panel was run three times for B0-F1 (MultiPV 1) and three times for B0-EXP (MultiPV 3), all at requested depth 8. Stability was measured independently for move identity, candidate ordering, score signature, parser state, and response timing.

## Results

| Mode | Move-stable | Candidate-order stable | Score-stable | Parser-stable | Legal/applied |
|---|---:|---:|---:|---:|---:|
| B0-F1 | 70/90 | 90/90 | 29/90 | 90/90 | 270/270 |
| B0-EXP | 67/90 | 90/90 | 21/90 | 90/90 | 270/270 |

## Variation details

The full per-position run comparison is in `stability.json`. Each entry includes all three moves, candidate orderings, score signatures, parser states, response times, and actual depths.

If any stability count is below 90, the engine is **not called deterministic** for that dimension. Timing is treated as a measurement distribution, not a deterministic identity.

## Parser-state distribution

| Mode | State counts |
|---|---|
| B0-F1 | `{"MATE SCORE":15,"NORMAL MULTIPV":255}` |
| B0-EXP | `{"MATE SCORE":15,"NORMAL MULTIPV":255}` |

No strength or Elo claim is made.
