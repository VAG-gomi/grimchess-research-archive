# GrimChess — Order 2.3 Mode Comparison

## Denominator

All comparisons below use the **75-position runtime-eligible panel**. The 15 terminal positions remain outside this denominator and are accounted for separately.

## Separate comparisons

| Comparison | Purpose | Different selections | Same selections | Rate |
|---|---|---:|---:|---:|
| `LEGACY_B0` vs `HYBRID_B0` | Candidate-generation mode change: MultiPV1 → MultiPV3 | 11 | 64 | 14.67% |
| `HYBRID_B0` vs `HYBRID_B1` | External selector intervention | 24 | 51 | 32.00% |

The primary Proto-Hybrid intervention rate is **HYBRID_B1 != HYBRID_B0 = 24/75 = 32.00%**. The legacy comparison is not used as the primary hybrid effect.

## HYBRID_B1 controls

- MultiPV: 3
- Depth: 8 requested; actual depth is inherited from the frozen snapshot records.
- B1 candidate membership: 75/75
- B1 legal application: 75/75
- B1 selected == applied: 75/75
- Rank 1: 51
- Rank 2: 13
- Rank 3: 11
- Fallbacks: 0
- Additional Stockfish searches caused by B1: 0
- Hybrid snapshot pairs identical: 75/75
- Hybrid candidate-set pairs identical: 75/75

No strength, Elo, or superiority inference is made.
