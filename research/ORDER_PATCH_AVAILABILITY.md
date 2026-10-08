# Order Patch Availability

## Exact patch available

- `research/PATCHES/synthetic-vs-source/synthetic-workspace.patch` is a machine-applicable directory diff between the exact preserved F1 source snapshot at commit `1d09c9a0efa27c0a61f97cf345ac8c909419d5fa` and the current synthetic `src/src` tree. It is a complete source-level difference, not a claim that it reconstructs each historical intermediate commit.

## Exact per-order patches unavailable

The following per-order intermediate source states were not present as exportable Git commits or patch files in the active workspace, so no patches are invented:

- Order 2 selector patch
- Order 2.1 runtime-boundary patch
- Order 2.2 path-audit patch
- Order 2.3 live-path patch
- Order 3 characterization patch
- Order 4 reference patch
- Order 4.1 score-reference patch
- Order 5 ablation patch

Their canonical reports, source files, raw evidence, and manifests are preserved where available. Reports are not relabelled as machine-applicable diffs.
