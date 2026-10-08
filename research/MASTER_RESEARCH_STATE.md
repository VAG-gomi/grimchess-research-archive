# Master Research State — Freeze After Order 6

**Freeze date:** 2026-10-08
**Canonical state:** B0 → immutable candidate snapshot → B1-FROZEN-001 → live App path → Orders 3–6 → STOP

## Research hypothesis

External architectures surrounding a fixed capable substrate may produce measurable behavioural changes without modifying base-model parameters. This remains a hypothesis, not a claim of superior intelligence.

## Computational demonstration

The GrimChess experiment established a fixed Stockfish substrate, an immutable candidate boundary, an external selector, and an actual App decision path in which the external selector redirected the applied move. This is a causal demonstration of **move-selection redirection**, not improved chess strength.

## Frozen B1

- Identifier: **B1-FROZEN-001**
- SHA-256: `af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0`
- Candidate-generation searches in selector/ablation stages: 0
- B1 changes from HYBRID_B0: 24/75 = 32.00%
- B1 retains B0: 51/75 = 68.00%

## Reference and ablation state

- Order 4: B0 reference agreement 60/75; B1 49/75.
- Order 4.1 changed positions: gain 4, loss 18, neutral 2; CP/CP mean delta -47.7619.
- Order 5 ablations: capture 22, check 11, central 7, development 3, promotion 0, castle 0 changed positions.
- Order 6: PredictionMap PARTIALLY_FEASIBLE; all other audited modules NOT_FEASIBLE for a snapshot-only pre-decision selector.

## What is frozen

Stockfish assets and configuration, candidate snapshots, B1-FROZEN-001, B1 ablation implementations/results, historical source repositories, and existing order manifests.

## Explicit non-claims

No Elo, strength improvement, superiority over Stockfish, AGI, biological equivalence, dolphin-equivalent intelligence, or historical F1 runtime equivalence has been established.

## Next experiment

**PredictionMap Causal Selector Construction — NOT EXECUTED.** Any future PredictionMap selector would be new construction, not recovered historical GrimChess behaviour.
