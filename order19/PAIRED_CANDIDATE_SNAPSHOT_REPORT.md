# GrimChess — Paired Candidate Snapshot Report (Order 1.9.2)

## Status

**CANDIDATE_SNAPSHOT_LOCKED**

This control uses one stored B0-EXP Stockfish transaction per position from Order 1.9 run 1. No second Stockfish search is performed for the paired selector comparison.

## Frozen classification

| Item | Locked value |
|---|---|
| Environment | `SYNTHETIC COMPATIBILITY RECONSTRUCTION` |
| B0 evaluation | `CLASSICAL` |
| NNUE | `NOT ACTIVE` |
| NNUE network identity | `UNRESOLVED` |
| Historical F1 | `NOT PROVEN` |
| Search | depth 8, MultiPV 3 |
| Stockfish assets | unchanged bundled JS/WASM |

## Candidate snapshot schema

Each immutable snapshot contains:

- `positionId`, `fen`, and `searchId`
- requested and actual depth
- MultiPV value
- complete raw UCI output
- ordered candidates with UCI, Stockfish rank, score type, score, and PV
- engine option state
- capture timestamp and capture basis
- response time, nodes, nps, seldepth, and worker/session identifier

The full snapshots are in `candidate_snapshots.jsonl`. Each snapshot is canonically serialized and SHA-256 hashed before selector dispatch.

## Selector control

| Selector | Input | Search calls | Output |
|---|---|---:|---|
| A / B0 baseline | immutable snapshot | 0 | `candidate[0]`, `selectionSource=stockfish` |
| B / null control | identical serialized snapshot | 0 | `candidate[0]`, `selectionSource=null-control` |

Results: **90/90** positions returned the same move from both selectors. Snapshot hash before and after selector use matched for **90/90** positions. The selector input hashes were identical for **90/90** positions.

No selector modified candidate order, scores, PVs, candidate count, or metadata. No external GrimChess architecture was used.

## Paired B1 invariant established

The later B1 experiment must receive the exact same serialized snapshot as B0. It must not regenerate candidates or invoke Stockfish independently for the paired comparison. The only permitted difference is selector logic.

## Machine-readable evidence

- `candidate_snapshots.jsonl`: full immutable snapshot objects
- `PAIRED_CANDIDATE_RESULTS.jsonl`: position-level selector and hash results
