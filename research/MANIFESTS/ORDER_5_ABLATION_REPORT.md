# GRIMCHESS — ORDER 5: B1 Feature Ablation

## Scope and preservation

This is a causal leave-one-component-out ablation of the minimal external selector. The original implementation remains preserved as **B1-FROZEN-001**. No optimization, reference tuning, Stockfish search, candidate regeneration, App-path change, historical module activation, or biological mapping was performed in this selector-only stage.

Frozen inputs: 75 immutable `RUNTIME_ELIGIBLE_PANEL` snapshots. Each variant removes exactly one contribution by setting its weight to zero; all other B1 weights, scoring logic, legality handling, tie-breaking, and candidate ordering remain unchanged. Additional candidate-generation searches: **0**.

## Variant measurements

| Variant | = B1 | = B0 | ≠ B1 | ≠ B0 | selected SF rank 1 | rank 2 | rank 3 | affected | intervention rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B1-ABL-CAPTURE-001 | 53 | 44 | 22 | 31 | 44 | 17 | 14 | 22 | 29.3% |
| B1-ABL-PROMOTION-001 | 75 | 51 | 0 | 24 | 51 | 13 | 11 | 0 | 0.0% |
| B1-ABL-CHECK-001 | 64 | 56 | 11 | 19 | 56 | 12 | 7 | 11 | 14.7% |
| B1-ABL-CASTLE-001 | 75 | 51 | 0 | 24 | 51 | 13 | 11 | 0 | 0.0% |
| B1-ABL-CENTRAL-001 | 68 | 54 | 7 | 21 | 54 | 12 | 9 | 7 | 9.3% |
| B1-ABL-DEVELOPMENT-001 | 72 | 54 | 3 | 21 | 54 | 11 | 10 | 3 | 4.0% |

Rank 1/2/3 means the frozen Stockfish rank of the candidate selected by the ablation, not the position in the ablation’s externally sorted list. Each externally sorted list necessarily has its selected candidate at external rank 1.

## Observation

Capture removal changed the original B1 decision on 22/75 positions; check removal on 11/75; central-destination removal on 7/75; development removal on 3/75. Promotion and castle removal changed 0/75 positions. The six variants were each evaluated twice and produced identical external scores, selected moves, and selected Stockfish ranks on all 75 positions.

## Inference boundary

Within this frozen candidate panel and this exact scoring implementation, the observed intervention rates identify which single-component removals can alter the selector output. They do not by themselves establish feature importance, causal mechanisms outside the selector, or reference quality.

## Preserved Order 4.1 context

The original B1 intervention remains unchanged: 24 changed positions, reference-score gain 4, loss 18, neutral 2, and changed-position CP/CP mean delta -47.7619. Those results are not rewritten by this ablation.

## Hypothesis

The higher capture intervention rate is consistent with capture contributions being more frequently decisive among the stored top-three candidates; this is a hypothesis about ranking geometry in the frozen snapshots, not a biological claim or an optimization result.

## Optional reference evidence

After selector characterization, the 43 variant-position combinations that changed the frozen B1 selection were evaluated with fresh-worker Stockfish 16 depth-16 `searchmoves`, twice per selected move (86 raw runs). Unchanged variant-position combinations reuse the already measured Order 4.1 B1 score and are explicitly marked as reused in `ORDER_5_REFERENCE_RESULTS.jsonl`; no selector output was influenced by reference data.

`REFERENCE_EFFECT` is relative to B1-FROZEN-001 and uses the explicit mate ordering from Order 4.1. The per-variant results are:

| Variant | Fresh raw runs | Effect vs B1 | Gain | Loss | Neutral |
|---|---:|---|---:|---:|---:|
| B1-ABL-CAPTURE-001 | 44 | MIXED | 5 | 17 | 53 |
| B1-ABL-CASTLE-001 | 0 | NEUTRAL | 0 | 0 | 75 |
| B1-ABL-CENTRAL-001 | 14 | MIXED | 4 | 2 | 69 |
| B1-ABL-CHECK-001 | 22 | MIXED | 7 | 4 | 64 |
| B1-ABL-DEVELOPMENT-001 | 6 | GAIN | 3 | 0 | 72 |
| B1-ABL-PROMOTION-001 | 0 | NEUTRAL | 0 | 0 | 75 |

Reference evidence is descriptive and causal-decomposition support only; variants are not ranked as “best.” The development ablation was classified as GAIN relative to B1 under this procedure, while capture, check, and central ablations were MIXED; promotion and castle were NEUTRAL because they did not change any selector decision.

## Reference evidence interpretation

The selector observations identify which component removals changed output. The independent reference phase then records what happened to those changed selections under the defined depth-16 substrate-relative procedure. It does not convert the ablation into a new weight set and does not revise Order 4.1's original B1 result.

## Stop condition

No B1-FROZEN-002 was created, no weights were tuned, and historical GrimChess modules remain inactive. **Order 5 is complete; stop for an architecture decision.**
