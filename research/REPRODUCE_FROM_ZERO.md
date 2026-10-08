# Reproduce From Zero

1. Clone `VAG-gomi/grimchess-research-archive`.
2. Read `research/NEW_MANUS_SESSION_BOOTSTRAP.md`, `SESSION_HANDOFF.md`, and `MASTER_RESEARCH_STATE.md`.
3. Verify `research/RESEARCH_FREEZE_COMPLETE_SHA256.txt` and its parent manifest.
4. Inspect `research/SOURCE_SNAPSHOTS/` and identify the exact historical commits.
5. Use `SYNTHETIC_WORKSPACE/` as the source tree; do not install or archive `node_modules/`.
6. Read the declared package files and the synthetic `vendor/tar-compat` materialisation.
7. If a dependency recovery is required, follow the existing build/reproducibility reports; do not silently change lockfiles.
8. Inspect `candidate_snapshots.jsonl`, `positions.json`, and `RUNTIME_ELIGIBLE_PANEL.jsonl` without regenerating them.
9. Inspect B1 source, Order 2–5 raw evidence, and Order 6 audit.
10. Reproduce selector-only analyses only under a new, explicitly authorized verification task.
11. Verify all protected hashes.
12. Do not regenerate frozen evidence unless a separate reproduction experiment is authorized.

Distinguish **historical source snapshot**, **synthetic source**, **raw experimental evidence**, **snapshot replay**, and **direct browser evidence**. The archive does not claim that unavailable Manus internals or absent historical intermediate patches can be reconstructed.
