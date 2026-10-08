# GrimChess — Search-State Diagnostic (Order 1.9.2)

## Classification

**SEARCH_STATE_EFFECT = OBSERVED; CAUSE = UNRESOLVED**

This is an observation-only diagnostic. It does **not** identify a causal mechanism for move variation. No claim is made about randomness, hash contamination, browser scheduling, worker leakage, or nondeterministic search.

## Frozen controls

All conditions used the unchanged bundled Stockfish JS/WASM assets, the unchanged 90-position panel, classical B0 evaluation mode, Threads default 1, Hash default 16, MultiPV 3, and depth 8. No production configuration was changed.

The `Clear Hash` UCI button was reported by the engine and tested only in the disposable harness. It was not added to B0.

## Conditions and repeated observations

Each condition was run twice across all 90 positions. Each condition produced 180 records, all with actual depth 8 and no harness errors.

| Condition | Records | Errors | Bestmove stable across repeats | Full candidate sequence stable | Full scores stable | Depth 8 all records |
|---|---:|---:|---:|---:|---:|---|
| S1-fresh-worker | 180 | 0 | 90/90 | 90/90 | 90/90 | TRUE |
| S2-persistent-worker | 180 | 0 | 90/90 | 90/90 | 90/90 | TRUE |
| H0-persistent-no-clear-hash | 180 | 0 | 90/90 | 90/90 | 90/90 | TRUE |
| H1-persistent-clear-hash | 180 | 0 | 90/90 | 90/90 | 90/90 | TRUE |

## Cross-condition literal comparisons

| Comparison | Repeat 1 | Repeat 2 |
|---|---:|---:|
| S1 fresh vs S2 persistent — same bestmove | 74/90 | 74/90 |
| S1 fresh vs S2 persistent — same candidate sequence | 41/90 | 41/90 |
| H0 no-clear vs H1 clear-hash — same bestmove | 74/90 | 74/90 |
| H0 no-clear vs H1 clear-hash — same candidate sequence | 41/90 | 41/90 |
| S2 persistent vs H0 persistent-no-clear — same bestmove | 90/90 | 90/90 |
| S2 persistent vs H0 persistent-no-clear — same candidate sequence | 90/90 | 90/90 |

## Interpretation

The measurements show output differences under the tested worker and Clear-Hash boundaries: the cross-condition comparisons are not identical. This is an **OBSERVED EFFECT**. They do not prove why; the causal explanation remains **UNRESOLVED** and is not attributed to randomness, hash contamination, scheduling, or worker leakage.

- S1 means a fresh Stockfish worker was created for each position.
- S2 means one worker was reused across the 90-position sequence.
- H0 means persistent worker with no explicit Clear Hash.
- H1 means persistent worker with `Clear Hash` sent before each position.

The full per-position records are attached to `PAIRED_CANDIDATE_RESULTS.jsonl` under `freshWorkerResult`, `persistentWorkerResult`, and `clearHashResult`, while raw diagnostic UCI outputs are in `order192_search_state_measurements.json`.

No production B0 setting was altered. The diagnostic does not select moves for the application and does not implement external architecture.
