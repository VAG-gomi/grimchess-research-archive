# GrimChess — Order 1.6 Result

## Result: PROVENANCE_PARTIALLY_RECOVERED

The dependency reference is proven; the exact historical artifact is not recovered.

> `vendor/tar-compat` is referenced by the repository but no authoritative historical artifact has been recovered.

## Findings

1. The override exists identically in:
   - `src/package.json`;
   - `src/pnpm-lock.yaml`;
   - `build-config/package.json`;
   - `build-config/pnpm-lock.yaml`.
2. The old forensic recovered source contains the same package and lockfile hashes.
3. The first reachable F1 Git occurrence is the root archive commit:

   ```text
   e7af81000b901b163a125f01d8501851e6b3eaa5
   archive: freeze GrimChess F1 forensic source
   ```

4. That commit has no parent. The available history therefore cannot show the original upstream introduction or rationale.
5. No reachable Git tree contains `vendor/tar-compat` or any vendor directory.
6. No `.gitmodules`, submodule entry, setup script, vendor-generation script, `.npmrc`, `.pnpmfile.cjs`, or workspace file establishes an external source.
7. No unreachable Git objects were found.
8. No exact package directory, tarball, package.json, installed dependency tree, or copy was found in the F1, old forensic, or version-examination repositories or the inspected local archives.
9. The lockfile shows that `@capacitor/cli@6.2.2` consumes the overridden `tar` edge.
10. The lockfile preserves registry `tar@7.5.22` and models the local package as depending on it as `tar-upstream`, strongly suggesting a compatibility/wrapper replacement, but this purpose is not proven from package contents.

## Classification

| Question | Answer | Confidence |
|---|---|---|
| Did `vendor/tar-compat` ever exist in Git? | No occurrence found in all reachable or unreachable F1 Git objects; existence outside Git remains unknown | High for available Git; not universal |
| When was the override introduced? | First available occurrence: root archive commit `e7af810` | Verified as archive boundary; original introduction unknown |
| Why was it introduced? | Unknown; structure suggests tar compatibility/wrapper replacement | Purpose inference only |
| What dependency did it affect? | `tar` consumed by `@capacitor/cli@6.2.2` | Verified from lockfile |
| Was it part of historical F1 build? | Project configuration expected it; artifact presence during APK build is unproven | Partially established |
| Was an exact artifact recovered? | No | Verified negative result within searched evidence |
| What remains unknown? | Package contents, version, author, patch, rationale, lifecycle, and original build presence | Explicitly unresolved |

## Separate recovery experiment

A separate dependency-recovery experiment is **justified**, because the missing local input blocks the pnpm installation boundary. It must be a new order and must:

- use a disposable copy, never the frozen baseline;
- distinguish candidate reconstruction from historical recovery;
- record the source and cryptographic identity of every candidate;
- never remove or rewrite the committed override or lockfile in the baseline;
- never call a synthetic candidate “the historical artifact” without independent provenance;
- stop at dependency installation unless that experiment explicitly authorizes later build stages.

No candidate artifact was restored or tested in Order 1.6.

## Baseline integrity

The protected package manifests and lockfiles were not modified. Stockfish files, NNUE assets, application source, Android source, Gradle configuration, and the frozen APK were not modified. Order 2 remains on hold.
