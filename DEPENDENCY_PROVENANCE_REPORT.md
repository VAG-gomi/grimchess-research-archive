# GrimChess — Order 1.6 Dependency Provenance Report

## Executive result

**PROVENANCE_PARTIALLY_RECOVERED**

The repository’s dependency reference is fully established, but the referenced local artifact is not recoverable from the available evidence.

> `vendor/tar-compat` is referenced by the repository but no authoritative historical artifact has been recovered.

The evidence establishes:

- the reference is present in both `src/` and `build-config/`;
- the reference first appears in the reachable F1 Git history in archive commit `e7af81000b901b163a125f01d8501851e6b3eaa5`;
- that commit has **no parent**, so the available F1 history does not contain the introducing source change or its rationale;
- the lockfile applies the override to the `tar` dependency of `@capacitor/cli@6.2.2`;
- the lockfile preserves normal registry `tar@7.5.22` metadata and models the local package as depending on it through the alias `tar-upstream`;
- no `vendor/` tree, submodule, package archive, package contents, or historical copy of `vendor/tar-compat` exists in the reachable repository trees, other local forensic archives, or unreachable Git objects inspected;
- the exact package name/version, file list, contents, hash, and reason for the compatibility override remain unknown.

No dependency repair, restoration, lockfile rewrite, package-manager repair, build, or application change was performed.

## 1. Frozen starting point

Order 1.6 began from the accepted Order 1.5 baseline:

| Field | Value |
|---|---|
| Starting branch | `order-1-baseline-instrumentation` |
| Order 1.5 commit | `7d52e74be649271e7452067d991ffeef5847aeb4` |
| Baseline parent | `ddbb295fe5ea0a4e4e3f8dca3aec3a9f77c4f74b` |
| Order 1.6 branch | `order-1-6-dependency-provenance` |
| Order 1.6 starting commit | `7d52e74be649271e7452067d991ffeef5847aeb4` |
| Starting working tree | clean; no tracked modifications |

### Protected input hashes at start

| File | SHA-256 |
|---|---|
| `src/package.json` | `8dea622939b15e6913efdc02bb20dffe3c6d457bd86d6745daa6bfa48633c8af` |
| `src/package-lock.json` | `7c7ee7ded25b6c43159eca1f064c00392ed9935683fd3a42aafd1322974fb0e5` |
| `src/pnpm-lock.yaml` | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` |
| `build-config/package.json` | `8dea622939b15e6913efdc02bb20dffe3c6d457bd86d6745daa6bfa48633c8af` |
| `build-config/package-lock.json` | `7c7ee7ded25b6c43159eca1f064c00392ed9935683fd3a42aafd1322974fb0e5` |
| `build-config/pnpm-lock.yaml` | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` |

## 2. Exact references

The following tracked files contain the override:

```json
"pnpm": {
  "overrides": {
    "tar": "file:../vendor/tar-compat"
  }
}
```

| File | Reference locations |
|---|---|
| `src/package.json` | lines 37–40 |
| `build-config/package.json` | lines 37–40 |
| `src/pnpm-lock.yaml` | override line 8; package entry lines 1107–1108; `@capacitor/cli` dependency line 1348; snapshot lines 2204–2206 |
| `build-config/pnpm-lock.yaml` | byte-identical corresponding locations |
| old forensic recovered source | same package and lockfile hashes and same references |

The `src/` and `build-config/` dependency relationship is byte-identical. The old forensic recovered source also has the same `package.json` and pnpm lockfile hashes.

## 3. Git history and tree results

### Reachable F1 history

The available F1 repository refs are:

- `main` → `f7cd9a89e8c4f6366c7ed7a778ae3acf0b89e180`
- `origin/main` → `f7cd9a89e8c4f6366c7ed7a778ae3acf0b89e180`
- tag `v0.1` → `98ecc886e7dc83b9872a3f47fa34c44a5d8cef01`
- archive commit `e7af810...`
- Order 1/1.5 instrumentation descendants

Searches performed included:

```text
git log --all --oneline --decorate -- vendor/tar-compat vendor/tar
git log --all -S'tar-compat' --oneline -- src/package.json build-config/package.json
git log --all -S'file:../vendor/tar-compat' --oneline -- .
git grep -n 'tar-compat' $(git rev-list --all)
git fsck --full --no-reflogs --unreachable
```

Results:

- path history for `vendor/tar-compat` / `vendor/tar`: no path commit;
- string-pickaxe result: `e7af810 archive: freeze GrimChess F1 forensic source`;
- full-reference pickaxe also finds only `e7af810` before later forensic report additions;
- the reference is present in `e7af810`, `98ecc886`, `f7cd9a89`, and descendants because those commits carry the archived source;
- no unreachable objects were reported by `git fsck`; therefore no deleted unreachable blob/tree containing the artifact was found.

### Introduction boundary

`e7af810` is a root commit with no parent:

```text
e7af81000b901b163a125f01d8501851e6b3eaa5
archive: freeze GrimChess F1 forensic source
```

The override therefore first appears in the available Git record as part of the initial F1 archive snapshot. The available history does **not** contain a prior commit showing who introduced it, when the original project introduced it, or why.

This is an important distinction:

- **Observed:** the first available F1 Git appearance is the archive snapshot.
- **Not established:** that the archive commit was the original upstream introduction.
- **Unknown:** whether the supplied source already depended on an uncommitted external directory before archival.

### Historical artifact tree result

No reachable Git tree contains any of the following:

- `vendor/`
- `vendor/tar-compat/`
- a file named `tar-compat`;
- a package archive identifiable as the compatibility package;
- `.gitmodules` or a submodule entry for the directory.

No historical occurrence can therefore be recorded with a path, size, contents hash, or package manifest. The artifact was not recovered.

## 4. Submodule, external input, and generated-artifact analysis

### Submodule

No `.gitmodules` file exists. `git submodule status` returns no submodules, and the index contains no mode `160000` submodule entry.

**Conclusion:** not evidenced as a Git submodule.

### Repository generation script

No tracked setup, vendor-generation, patch, offline-build, `npm pack`, or `pnpm pack` script references `tar-compat` or creates `vendor/tar`.

The only relevant tracked build-adjacent script is `src/download-stockfish.sh`, which downloads Stockfish assets from the `stockfish@16.0.0` npm package; it does not create or reference `vendor/tar-compat`.

**Conclusion:** no repository-local generation process was recovered.

### Ignore/configuration metadata

No root `.gitmodules`, `.npmrc`, `.pnpmfile.cjs`, or `pnpm-workspace.yaml` exists. The Android `.gitignore` excludes generated build outputs and copied web assets, but does not identify a vendor package or explain the override.

**Conclusion:** no configuration evidence establishes whether the directory was intentionally ignored, generated, or supplied out-of-band.

### Historical archive limitations

The old forensic archive explicitly excludes dependency directories, generated outputs, and temporary build state. The F1 archive states that unavailable artifacts are not recreated and that external package registries remain external dependencies. Neither archive contains a `vendor/tar-compat` copy or a package tarball.

This supports the classification of the path as an **omitted/unavailable build input**, but does not prove whether the original project treated it as temporary or permanent.

## 5. Lockfile relationship

The pnpm lockfile encodes the relationship in four places:

1. Top-level override:

   ```yaml
   overrides:
     tar: file:../vendor/tar-compat
   ```

2. Normal registry package metadata remains present:

   ```yaml
   tar@7.5.22:
     resolution:
       integrity: sha512-MFO/Qzvt...
     engines:
       node: '>=18'
   ```

3. Local directory package metadata is separate and has no integrity hash:

   ```yaml
   tar@file:../vendor/tar-compat:
     resolution: {directory: ../vendor/tar-compat, type: directory}
   ```

4. The local snapshot points to the upstream registry tar package through an alias:

   ```yaml
   tar@file:../vendor/tar-compat:
     dependencies:
       tar-upstream: tar@7.5.22
   ```

The direct consumer is visible in the `@capacitor/cli@6.2.2` snapshot:

```yaml
'@capacitor/cli@6.2.2':
  dependencies:
    ...
    tar: file:../vendor/tar-compat
```

### Answers to the required lockfile questions

| Question | Answer |
|---|---|
| Is `tar` represented as overridden? | Yes; top-level `overrides` maps `tar` to the local directory. |
| Does the lockfile contain a local file reference? | Yes, in override, package key, package resolution, importer/snapshot dependency, and snapshot. |
| Does it contain normal registry `tar`? | Yes, `tar@7.5.22` with an integrity value. |
| Is the override reflected in packages/snapshots/importer data? | Yes: `packages`, `snapshots`, and the `@capacitor/cli` dependency snapshot. The root importer has the project dependencies, while the override is top-level. |
| Is there an expected artifact version/integrity? | No. The local directory has no integrity and no package version. The `7.5.22` integrity belongs to upstream `tar`, not the missing local package. |
| Are `src/` and `build-config/` identical? | Yes, byte-for-byte for package and pnpm lockfile. |

## 6. Historical purpose

### Observation

The lockfile shows that the missing local package replaces the `tar` dependency consumed by `@capacitor/cli@6.2.2`. The local package is modeled as exposing a dependency alias named `tar-upstream` pointing to registry `tar@7.5.22`.

### Strong inference

The missing package was intended to be a **compatibility/replacement package for `tar`**, retaining access to the upstream tar implementation under a different dependency name. The alias structure is consistent with a wrapper or patched package that changes the package’s exposed behavior or metadata while delegating to upstream tar.

### Unknown

The available Git history does not establish:

- the bug or compatibility failure that motivated the override;
- whether the problem was caused by Node, npm, pnpm, Capacitor CLI, packaging, or a security/behavior patch;
- who authored the compatibility package;
- whether it was temporary or permanent;
- the local package’s version, exact package.json, source, patch set, or license;
- whether the original F1 APK was built with this local package present.

The archive commit message only says `archive: freeze GrimChess F1 forensic source`; it does not explain the override.

## 7. Was it part of the historical F1 build?

**Not proven.**

Evidence that the F1 build inputs expected it:

- package.json and pnpm lockfile both require it;
- both copies were preserved as project build inputs;
- the frozen F1 build report says the APK was successfully built from the project inputs and reports no dependency refresh or source repair.

Evidence that the artifact itself was present during that build:

- none recovered;
- no dependency directory was archived;
- no build log records the local package contents;
- no package archive or installed-node-modules snapshot exists;
- no original upstream build commit is identified;
- no APK-level evidence can identify the npm package source used for the build.

Therefore the accurate classification is:

> The F1 project configuration expected `vendor/tar-compat`, but the available evidence does not establish that the exact artifact was present in the original APK build environment.

## 8. Provenance classification

| Claim | Classification | Basis |
|---|---|---|
| Repository references `file:../vendor/tar-compat` | VERIFIED | Identical package manifests and pnpm lockfiles |
| `@capacitor/cli@6.2.2` consumes the overridden tar edge | VERIFIED | Lockfile snapshot |
| Upstream tar version is `7.5.22` | VERIFIED for upstream edge | Lockfile package/snapshot |
| Local package delegates through `tar-upstream` | VERIFIED as lockfile model | Local snapshot |
| Local package is a compatibility wrapper/replacement | PROBABLE | Lockfile alias structure; package contents absent |
| Override introduced in available F1 history by `e7af810` | VERIFIED as first reachable occurrence | Pickaxe/history and root commit |
| `e7af810` was the original upstream introduction | UNVERIFIED | Root archive commit has no parent |
| Artifact was present during original F1 APK build | UNVERIFIED | No installed tree, archive, or build provenance |
| Artifact was temporary, generated, external, or intentionally unavailable | UNKNOWN | No config/history establishes lifecycle |

## 9. Final determination

This is **Case B / Case C** from Order 1.6:

- **Case B — Missing historical input:** the repository references the artifact, but no authoritative copy can be recovered.
- **Case C — Historical configuration defect or external-input dependency:** the archived project contains a build reference whose required external/local input was not included in the archive; the available evidence cannot determine whether that omission was accidental or intentional.

A separate dependency-recovery experiment is justified, but it must be isolated and must not restore or modify the frozen baseline. It should begin only with a newly authorized order that defines how candidate artifacts may be sourced and evaluated.

**Order 2 remains on hold.**
