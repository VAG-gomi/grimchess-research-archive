# GrimChess — Order 1.6 Dependency History Manifest

## Scope

This manifest records the historical artifact search for `vendor/tar-compat`. No historical artifact was recovered. The absence is itself the result; no synthetic package, replacement directory, or recovered file was added.

## A. Recovered historical artifacts

| Artifact | Commit | Path | Size | SHA-256 | Package metadata | Provenance | Status |
|---|---|---|---:|---|---|---|---|
| None | N/A | N/A | N/A | N/A | N/A | No authoritative artifact recovered | UNVERIFIED |

The table is intentionally empty of artifact rows because no package directory, package.json, tarball, or installed dependency tree was found.

## B. Verified references, not recovered artifacts

| Evidence object | Commit/source | Path | Size | SHA-256 | Status |
|---|---|---|---:|---|---|
| F1 package override | `e7af810` and descendants | `src/package.json` | 1,226 bytes | `8dea622939b15e6913efdc02bb20dffe3c6d457bd86d6745daa6bfa48633c8af` | VERIFIED |
| F1 lock override | `e7af810` and descendants | `src/pnpm-lock.yaml` | 72,630 bytes | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` | VERIFIED |
| Archived build-config override | `e7af810` and descendants | `build-config/package.json` | 1,226 bytes | `8dea622939b15e6913efdc02bb20dffe3c6d457bd86d6745daa6bfa48633c8af` | VERIFIED |
| Archived build-config lock | `e7af810` and descendants | `build-config/pnpm-lock.yaml` | 72,630 bytes | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` | VERIFIED |
| Old recovered-source package | old forensic archive | `recovered-source/grimchess-mobile/package.json` | 1,226 bytes | `8dea622939b15e6913efdc02bb20dffe3c6d457bd86d6745daa6bfa48633c8af` | VERIFIED |
| Old recovered-source lock | old forensic archive | `recovered-source/grimchess-mobile/pnpm-lock.yaml` | 72,630 bytes | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` | VERIFIED |

These rows prove the reference was copied into the archives. They do **not** prove that the missing directory or its contents were copied.

## C. Lockfile evidence for expected package metadata

| Object | Location | Recorded data | Status |
|---|---|---|---|
| Override | `src/pnpm-lock.yaml:7-8` | `tar: file:../vendor/tar-compat` | VERIFIED |
| Local package resolution | `src/pnpm-lock.yaml:1107-1108` | directory `../vendor/tar-compat`; no integrity | VERIFIED |
| Direct consumer | `src/pnpm-lock.yaml:1348` | `@capacitor/cli@6.2.2` → `tar: file:../vendor/tar-compat` | VERIFIED |
| Local snapshot | `src/pnpm-lock.yaml:2204-2206` | `tar-upstream: tar@7.5.22` | VERIFIED |
| Upstream package | `src/pnpm-lock.yaml:1103-1105` | registry `tar@7.5.22`, Node `>=18`, integrity recorded | VERIFIED |

The upstream tar integrity is not the hash of the missing local package.

## D. Git history search record

| Search | Result |
|---|---|
| `git log --all -- vendor/tar-compat vendor/tar` | No path history |
| `git log --all -S'tar-compat' -- src/package.json build-config/package.json` | `e7af810` first occurrence |
| `git log --all -S'file:../vendor/tar-compat' -- .` | `e7af810` plus descendants carrying the archive |
| `git grep ... $(git rev-list --all)` | References only in archived package/lock files and later forensic reports |
| `git fsck --full --no-reflogs --unreachable` | No unreachable objects reported |
| `git ls-tree -r --name-only ...` | No `vendor/`, `tar-compat`, `.gitmodules`, or submodule entry |

## E. Other archive search record

| Source | Result |
|---|---|
| `grimchess-old-forensic` | Contains byte-identical package/lock references; no vendor artifact or tarball |
| `grimchess-version-examination` | No tar-compat reference or artifact |
| F1 archive reports/manifests | State that unavailable/generated dependency artifacts are excluded; no tar-compat contents |
| `/home/ubuntu` and `/tmp` forensic file search | No matching package directory or tarball recovered |
| Build scripts and setup files | No vendor-generation or restoration script |
| `.gitmodules`, submodule index | Absent/no submodules |

## F. Artifact status conclusion

**No authoritative historical `vendor/tar-compat` artifact has been recovered.** No size, file list, package name/version, package.json, dependency list, or cryptographic hash can be truthfully supplied for the missing artifact.

Any future candidate package must be classified as a new recovery hypothesis, not as a recovered historical artifact.
