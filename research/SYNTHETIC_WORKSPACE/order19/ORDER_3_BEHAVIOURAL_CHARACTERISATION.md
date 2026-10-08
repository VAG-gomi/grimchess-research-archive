# GrimChess — Order 3 Behavioural Characterisation

## Experimental identifier

**B1 identifier:** `B1-FROZEN-001`

**B1 implementation SHA-256:** `af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0`

This order characterizes the frozen selector only. No B1 scoring weights, scoring components, tie-breaking, parser, snapshot schema, Stockfish parameters, assets, dependencies, lockfiles, or App wiring were changed during measurement.

## Observation

The fixed comparison is:

```text
same immutable MultiPV3/depth8 candidate snapshot
  ├── HYBRID_B0: candidate[0]
  └── HYBRID_B1: GrimHybridSelector
```

The population is the existing **75-position `RUNTIME_ELIGIBLE_PANEL`**. The 15 terminal positions remain excluded from move-level analysis. Candidate snapshots were read from disk and were not regenerated.

### Primary result

| Outcome | Count | Probability |
|---|---:|---:|
| B1 retained B0 | 51/75 | 68.00% |
| B1 changed B0 | 24/75 | 32.00% |
| B1 selected Stockfish rank 1 | 51/75 | 68.00% |
| B1 selected Stockfish rank 2 | 13/75 | 17.33% |
| B1 selected Stockfish rank 3 | 11/75 | 14.67% |

Every selected B1 move was a valid member of the three-candidate snapshot and passed the selector’s legality check.

### External-score objective

For every position, the selected B1 candidate had an external score equal to the maximum external score among the valid candidates: **75/75**.

There were **27/75** positions in which more than one candidate tied for the maximum. In those cases, the frozen deterministic tie-break order remained operative: external score, then Stockfish rank, then UCI ordering.

The changed positions had positive external-score differences relative to B0. The observed differences were not used to tune the selector.

### Selection-change characteristics

The primary observable category for the 24 changed positions was:

| B1 move category | Changed positions |
|---|---:|
| Capture | 9 |
| Combination of features | 8 |
| Central destination | 3 |
| Check | 2 |
| Development | 2 |

Feature counts overlap when one move has multiple properties:

| Observable feature | Changed-position occurrences |
|---|---:|
| Capture | 13 |
| Check | 9 |
| Central destination | 6 |
| Development | 5 |
| Promotion | 0 |
| Castle | 0 |

The complete exact UCI moves, ranks, external scores, components, Stockfish scores, deltas, and feature labels are in `ORDER_3_POSITION_RESULTS.jsonl`.

### Change concentration by existing panel class

| Existing class | Tested | B1 changed B0 | Percentage changed |
|---|---:|---:|---:|
| defensive | 3 | 1 | 33.33% |
| dynamic | 10 | 4 | 40.00% |
| endgame | 12 | 4 | 33.33% |
| positional-trap | 10 | 3 | 30.00% |
| strategic | 20 | 3 | 15.00% |
| tactical | 20 | 9 | 45.00% |

The highest observed change concentration in this panel is tactical, at 9/20 positions. This is a panel observation, not a general claim about chess positions.

## Stockfish-relative observational measurement

The required label is:

> **SUBSTRATE_RELATIVE_EVALUATION_DELTA = Stockfish score(B1 candidate) − Stockfish score(B0 candidate)**

Scores are the stored classical Stockfish candidate scores from the frozen snapshots. They are used post hoc only and are not inputs to B1 selection.

| Population | Mean | Median | Minimum | Maximum |
|---|---:|---:|---:|---:|
| All 75 | -0.5467 | 0 | -307 | +660 |
| 24 changed | -1.7083 | -12.5 | -307 | +660 |
| 51 unchanged | 0 | 0 | 0 | 0 |

Among the 24 changed positions, the substrate-relative delta was:

- Negative in **18** positions
- Zero in **4** positions
- Positive in **2** positions

This is a **mixed delta with a negative mean on changed positions**, not a performance result. The unchanged group necessarily has zero delta because B1 and B0 selected the same candidate.

## Inference

1. B1 produces a measurable behavioural shift: **24 of 75** decisions change while the candidate set remains identical.
2. The shift is causally consistent with the declared external heuristic: B1 selects the candidate with the highest external score in **75/75** cases.
3. The shift is not a new Stockfish search. B1 performs **zero additional Stockfish searches** and uses only the immutable snapshot.
4. The observed substrate-relative effect is mixed and slightly negative on average among changed positions under this frozen classical-score panel.
5. The change distribution is structurally concentrated in captures, checks, central destinations, development, and combinations of those features.

These are observations about this frozen 75-position panel. They do not establish chess strength, generalization, superiority, Elo, intelligence, or biological equivalence.

## Hypothesis

A reasonable bounded hypothesis for later testing is:

> The current B1 heuristic preferentially redirects Stockfish’s top candidate toward legal candidates containing capture, checking, central-destination, or development features, with the largest observable intervention occurring when those features raise a lower-ranked candidate’s external score above candidate[0].

This hypothesis is not validated beyond the current panel. It must not be treated as a strength claim or as evidence for dolphin cognition, biological mechanisms, AGI, or historical GrimChess equivalence.

## Implementation

B1 was frozen before characterization as `B1-FROZEN-001`. The implementation hash is recorded above and in `ORDER_3_CRYPTO_MANIFEST.txt`.

The implementation remained snapshot-only:

```text
ImmutableCandidateSnapshot
  → GrimHybridSelector.select(snapshot)
  → external scoring and deterministic ranking
  → selected candidate
```

No adapter, worker, UCI sender, Stockfish search, NNUE asset, or mutable engine state is imported by the selector.

## Experimental evidence

- Existing `RUNTIME_ELIGIBLE_PANEL.jsonl` was used as the sole candidate-snapshot population.
- `ORDER_3_POSITION_RESULTS.jsonl` contains one exact record for each of the 75 positions.
- `ORDER_3_SELECTION_DISTRIBUTION.json` contains rank counts, probabilities, class concentration, and feature counts.
- `ORDER_3_SUBSTRATE_DELTA.json` contains all-population, changed-population, unchanged-population, and per-position deltas.
- The selector was run twice on every identical snapshot without regenerating candidates.
- No Stockfish process, browser engine worker, or candidate-generation path was invoked by the characterization runner.

## Verification

| Invariant | Result |
|---|---:|
| Candidate membership | 75/75 |
| Legal application / legality validation | 75/75 |
| Selected equals applied | 75/75 |
| Additional Stockfish searches | 0 |
| Snapshot identity preserved | 75/75 |
| Candidate-set identity preserved | 75/75 |
| Determinism | 75/75 |
| B1 fallback | 0 |
| External-score maximum condition | 75/75 |

The live App source remains wired through:

```text
App.handleTurnAsync()
  → GrimHybridSelector
  → playUciMove
  → ChessSimulator.playMove
```

No App decision-path regression was introduced by this characterization order.

## Interpretation boundary

**Classification:** `BEHAVIOURAL_SHIFT_WITH_MIXED_DELTA`.

B1 changes a measurable subset of decisions according to its declared external heuristic. The corresponding stored Stockfish-relative deltas include both positive and negative values and have a negative mean among changed positions. This result is useful as a behavioural characterization only.

It does **not** claim:

- improved chess performance;
- reduced or increased Elo;
- superiority to Stockfish;
- modern-model equivalence;
- historical GrimChess equivalence;
- biological or dolphin-cognition equivalence;
- intelligence, AGI, or consciousness.
