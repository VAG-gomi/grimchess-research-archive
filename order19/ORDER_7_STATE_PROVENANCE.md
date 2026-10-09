# Order 7 — State Provenance (PM-E0)

**Implementation:** PM-HYBRID-001 · **Condition:** PM-E0 · **Date:** 2026-10-09

## Explicit state declaration

PM-E0 ran with an **explicitly empty pattern-record state**: the `PredictionMap`
constructor received `[]` (zero `PatternRecord`s) for every invocation, on a
fresh instance per position. No priors were supplied, inferred, or recovered.

- Empty-state representation: JSON `[]`
- SHA-256 of the explicit empty state:
  `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945`
  (recorded as `stateHash` in `ORDER_7_INPUT_AUDIT.jsonl`; constant across all
  75 positions).
- An empty map is an **experimental condition**, not a recovered historical state.
  It must not be described as the historical PredictionMap's contents.

## Preserved sources used (unmodified)

| File | SHA-256 | Role |
|---|---|---|
| `src/src/simulator/paradox/PredictionMap.ts` | `5ab6ab555b0ed9f28f863471d3664ea9a8a79811496d7fe6b17aa2bd51c3a175` | Preserved calculation under test |
| `src/src/simulator/paradox/LiveAdapter.ts` | `6cb0be36ad4df61a0ad9962ca2bc916b1899157e99bec2eaf9133e755ceb1206` | Preserved `featuresFromFen()` |
| `src/src/simulator/paradox/types.ts` | `7f1850a9d50c30ea972dcebfee7df2fa86a076bdea3dfbd7316c55edeb8dda56` | Preserved type contracts |

The F1 forensic snapshot copy
(`research/SOURCE_SNAPSHOTS/grimchess-f1-forensic/1d09c9a0efa27c0a61f97cf345ac8c909419d5fa/src/src/simulator/paradox/PredictionMap.ts`)
is byte-identical to the working-tree copy (`5ab6ab55…`). The old-forensic copy
differs only by the absence of `forensicTrace` instrumentation; its calculation
formulas are identical. No copy was modified for this experiment.

## Historical prior provenance investigation

**Classification: NO_HISTORICAL_PRIORS_FOUND**

Method (2026-10-09): repository-wide search for stored pattern-prior data —
`PatternRecord` payloads, `priors` JSON/JSONL datasets, `ParadoxState` files,
`MapRevisionEngine` seeded records, `patterns.json`/`priors.json`-style artifacts —
across source trees, snapshots, `order19/`, and `research/` (excluding
`node_modules` and `.git`).

Findings:
- `new PredictionMap()` is constructed with no arguments (empty records) in
  `src/src/simulator/paradox/ParadoxEngine.ts:20`; the only non-empty
  construction is `new PredictionMap(state.patterns, …)` from a runtime
  `ParadoxState`, and no such stored state file exists anywhere in the archive.
- `MapRevisionEngine.ts` contains no seeded/default records.
- The only `priors` mentions outside source are type references in
  `ORDER_6_MODULE_DEPENDENCY_MATRIX.json` (schema documentation, not data).
- No file with provenance-verifiable historical pattern priors applicable to
  the 75-position panel was found.

Consequence: no PM-H1 (historical-prior) condition was constructed. The primary
empty-prior experiment ran regardless, as authorized. An incomplete or
uncertain dataset must never be labeled historical.

## Input provenance (per position)

Recorded in `ORDER_7_INPUT_AUDIT.jsonl`, one row per position:
`positionId`, `fen` (frozen), `features` (via preserved `featuresFromFen`,
provenance labeled per row), `patternKey`, the frozen candidate list with
`uci`/`stockfishRank`/`score`/`scoreType` and the declared `evalCp` mapping,
`stateHash`, and `inputHash` = SHA-256 over the canonicalized complete
`PredictionMap.predict()` input (unique across all 75 positions).

Mate-score mapping (declared Order-7 experimental convention, not historical):
`cp` → frozen score exactly; `mate` → `sign(score)·(100000 − 10·|score|)`,
preserving frozen rank order and mate-distance ordering. The archive's own
convention ("mate scores are never converted to CP", Order 4.1) applied to
reference aggregates; feeding the preserved formula requires a numeric input,
so the conversion is declared here explicitly instead of hidden.
