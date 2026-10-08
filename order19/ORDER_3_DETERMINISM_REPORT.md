# GrimChess — Order 3 Determinism Report

## Frozen identifier

- Identifier: `B1-FROZEN-001`
- GrimHybridSelector SHA-256: `af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0`
- Population: 75 runtime-eligible immutable snapshots

## Method

Each of the 75 existing immutable candidate snapshots was passed through two independent `GrimHybridSelector` instances. No candidate snapshot was regenerated, and no Stockfish search was invoked.

The comparison included:

- complete external-score vectors and components;
- selected candidate UCI;
- selected Stockfish rank;
- selection source;
- B1 status;
- fallback status;
- failure reason.

Timing fields were not used as determinism criteria because runtime timing is observationally variable and is not part of move selection.

## Result

# **PASS — 75/75**

| Determinism field | Same result |
|---|---:|
| External scores | 75/75 |
| Selected candidate | 75/75 |
| Selection rank | 75/75 |
| Selection source | 75/75 |
| Discrepancies | 0 |

The selected B1 distribution remained:

- Rank 1: 51
- Rank 2: 13
- Rank 3: 11

## Interpretation

B1 is deterministic on the frozen snapshot population under the current implementation and tie-breaking rules. This establishes repeatability of the selector computation, not chess strength, generalization, superiority, Elo, intelligence, or biological equivalence.

The machine-readable result is in `ORDER_3_DETERMINISM_REPORT.json`.
