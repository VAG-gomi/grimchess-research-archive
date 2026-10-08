# Research Freeze After Order 6

**Freeze date:** 2026-10-08
**Branch:** `research-freeze/order-6`
**Tag:** `grimchess-research-freeze-order-6`

## Repositories and commits

- `grimchess-old-forensic` — `648d2df1ae1b75323b52ad56906b4ef487307f18`; historical authoritative forensic archive.
- `grimchess-f1-forensic` — `1d09c9a0efa27c0a61f97cf345ac8c909419d5fa`; current/F1 forensic source branch.
- `grimchess-version-examination` — `d3cd3d3125bc726417388cc3a4aaa120f495e172`; derived analytical repository.
- `grimchess-order18-synthetic` — archival Git history initialized for this freeze; synthetic compatibility reconstruction.

## Current state

B0 baseline → immutable candidate snapshots → B1-FROZEN-001 → live App decision path → behavioural/reference/ablation characterization → historical module audit → STOP.

## Frozen identifiers

B1-FROZEN-001 SHA-256: `af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0`. Frozen eligible panel SHA-256: `470cb143199a3554e069e665a0b72bc6e8e0b7b8340292214e2437bbf722d4f0`.

## Verified claims

B1 causally redirected move selection over the fixed candidate boundary and reached actual move application. Base engine assets, candidate snapshots, and B1 were preserved. Historical modules were not shown to control the immediate bot move.

## Unresolved claims

Historical F1 runtime/NNUE identity, PredictionMap priors and probability semantics, historical PredictionMap selection, search-state variation cause, game-level performance, and biological mapping remain unresolved.

## Next proposed experiment

PredictionMap Causal Selector Construction — **NOT EXECUTED**. It would be new construction, not recovered historical behavior.

## Archive completeness and limitations

The archive includes canonical reports, raw result pointers, order registry, source manifests, protected-file hashes, provenance, bootstrap, and the exact Order 6.5 freeze instruction. The complete original Manus conversation, every internal tool transcript, and exact verbatim prompts for all earlier orders were not available as exportable files; these limitations are recorded in `MANUS_SESSION_ARCHIVE.md`.

## Explicitly unexecuted work

No Order 7, PredictionMap activation, B1 retuning, B1-FROZEN-002, Stockfish change, candidate regeneration, new chess-strength experiment, Elo test, opponent game, or historical-module activation was performed.
