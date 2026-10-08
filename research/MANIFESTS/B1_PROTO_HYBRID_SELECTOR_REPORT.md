# GrimChess — B1 Proto-Hybrid Selector Report (Order 2)

## Scope and status

This is the first genuine, minimal Proto-Hybrid intervention. It is a **selector experiment**, not an engine replacement and not a strength experiment.

**Environment:** `SYNTHETIC COMPATIBILITY RECONSTRUCTION`

**Frozen B0:** CLASSICAL evaluation; NNUE NOT ACTIVE; NNUE network identity UNRESOLVED; historical F1 NOT PROVEN.

The Stockfish JS/WASM assets, search parameters, candidate-generation transaction, candidate parser, package dependencies, FEN panel, and candidate snapshots were not modified.

## Experimental boundary

```text
FEN
  ↓
Frozen Stockfish MultiPV 3 / depth 8
  ↓
One immutable candidate snapshot
  ├── B0: candidate[0]
  └── B1: GrimHybridSelector → external ranking → one snapshot candidate
```

B1 has no import or access path to `StockfishAdapter`, Stockfish workers, UCI commands, FEN-to-engine functions, or engine search functions. It receives only `ImmutableCandidateSnapshot`.

## External scoring rule

The first selector uses explicit **external score only**. Stockfish centipawn/mate values and PV contents are preserved as metadata but are not used in the external score.

For each legal candidate, the deterministic score is:

| Component | Weight | Definition |
|---|---:|---|
| Capture | 0.30 | Candidate move captures a piece |
| Promotion | 0.50 | Candidate move promotes |
| Check | 0.25 | SAN ends in `+` or `#` |
| Castle | 0.10 | SAN is `O-O` or `O-O-O` |
| Central destination | 0.05 | Destination is d3/e3/d4/e4 |
| Development | 0.03 | Non-capturing knight or bishop move |

`externalScore` is the sum of these components. Stockfish rank is retained as metadata and used only for deterministic tie-breaking.

Tie-breaking is exactly:

1. higher `externalScore`
2. lower `stockfishRank`
3. lexical UCI order

No random selection or probability sampling is used.

## Results across the 90-position panel

| Measurement | Result |
|---|---:|
| Positions | 90 |
| B1 selected | **90** |
| B1 failed | **0** |
| B1 move differs from B0 | **27** |
| B1 move retained B0 | **63** |
| B1 move belongs to candidate set | **90/90** |
| B1 move legal | **90/90** |
| B1 deterministic repeat | **90/90** |
| Candidate snapshot unchanged | **90/90** |
| Candidate set unchanged | **90/90** |
| Additional Stockfish searches | **0** |

### B1 selected Stockfish ranks

| Stockfish rank | B1 selections |
|---:|---:|
| 1 | **63** |
| 2 | **13** |
| 3 | **14** |

B1 selected ranks 2 or 3 in **27/90** positions. This demonstrates deterministic re-ranking of the frozen candidate set, without claiming improved chess strength.

## Timing separation

| Timing | Mean ms | Minimum ms | Maximum ms |
|---|---:|---:|---:|
| Historical candidate generation response | 259.489 | 184.000 | 431.000 |
| B0 selector | 0.000804 | — | — |
| B1 external scoring | 6.479 | 0.437 | 25.892 |
| B1 final selection | 8.692 | 0.613 | 32.251 |

Candidate-generation timing is preserved from the frozen snapshot transaction. B1 timings measure only external computation and ranking.

## Historical modules deliberately not activated

`PredictionMap`, `ParadoxEngine`, `ForceModel`, `MoveClassifier`, `ContradictionDetector`, `MapRevisionEngine`, and Oracle-like components were not silently inserted into B1. Their historical runtime inputs and state-transition semantics are not part of the immutable snapshot contract. Activating them here would introduce additional assumptions and make the first causal intervention less auditable.

This order therefore tests the narrow claim that a new, explicit external selector can causally select among unchanged Stockfish candidates.

## Conclusion boundary

**Established:** B1 deterministically re-ranked the fixed candidate set in 27/90 positions, selected rank 2/3 in 27/90 positions, preserved legality and candidate membership in 90/90, and performed zero additional Stockfish searches.

**Not established:** stronger chess play, Elo, historical GrimChess equivalence, superiority over Stockfish, or causal value of the larger historical architecture.
