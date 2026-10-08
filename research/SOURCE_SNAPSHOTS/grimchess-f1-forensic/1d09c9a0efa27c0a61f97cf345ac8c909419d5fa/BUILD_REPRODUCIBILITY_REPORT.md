# GrimChess Order 1.5 — Build Reproducibility Report

## Executive result

**Reproduction stopped at dependency installation.** The repository does not declare an exact package-manager version, Node version, npm version, pnpm version, or Corepack configuration. Internal evidence points more strongly to **pnpm** than npm, and the v9-compatible pnpm path was tested without modifying any tracked file.

The pnpm lockfile passed frozen resolution under pnpm `9.15.5`, then installation stopped at the first concrete obstruction:

```text
ENOENT: no such file or directory, scandir
/home/ubuntu/grimchess-f1-forensic/vendor/tar-compat
```

The missing path is required by the committed configuration:

```json
"pnpm": {
  "overrides": {
    "tar": "file:../vendor/tar-compat"
  }
}
```

The repository contains no `vendor/tar-compat` directory. Per Order 1.5, no repair was attempted.

## 1. Repository-declared toolchain

| Field | Repository declaration | Finding |
|---|---|---|
| `packageManager` | None in `src/package.json` or `build-config/package.json` | No exact package-manager/version declaration |
| `engines` | None in either package manifest | No Node/npm requirement declared at project root |
| Node version | None | Only dependency-level engine constraints exist; Capacitor CLI lock entry requires Node `>=18.0.0` |
| npm version | None | No npm requirement declared |
| pnpm version | None | No pnpm requirement declared |
| Corepack | No `corepack.json`, `.node-version`, `.nvmrc`, Volta config, or workflow | Corepack intent/version is not declared |
| Capacitor | Manifest ranges `^6.0.0`; lock resolves Android/Core/CLI `6.2.2`, Preferences `6.0.4` | Resolved versions are locked, but package-manager version is not |
| Gradle | `gradle-8.2.1-all.zip` in wrapper properties | Explicit |
| Android Gradle Plugin | `com.android.tools.build:gradle:8.2.1` | Explicit |
| compile/target/min SDK | 34 / 34 / 22 | Explicit in `variables.gradle` |
| Build Tools | Historical build report says `34.0.0` | Historical report; not verified as installed in this sandbox |
| TypeScript | Manifest `^5.5.3`; pnpm lock `5.9.3` | Range plus locked resolution |
| Vite | Manifest `^5.3.4`; pnpm lock `5.4.21` | Range plus locked resolution |
| React | Manifest `^18.3.1`; pnpm lock `18.3.1` | Range plus locked resolution |
| React DOM | Manifest `^18.3.1`; pnpm lock `18.3.1` | Range plus locked resolution |
| React plugin | Manifest `^4.3.1`; pnpm lock `4.7.0` | Range plus locked resolution |
| `tsx` | Manifest `^4.16.2`; pnpm lock `4.23.13` | Range plus locked resolution |
| `chess.js` | Manifest `^1.0.0-beta.8`; pnpm lock `1.4.0` | Range plus locked resolution |

## 2. Lockfile authority determination

### Evidence for pnpm

1. `src/pnpm-lock.yaml` and `build-config/pnpm-lock.yaml` are lockfile format `9.0`.
2. Both package manifests contain a pnpm-specific `overrides` block for a local `tar` package.
3. Generated `src/android/capacitor.settings.gradle` references dependencies under `node_modules/.pnpm/...`, including Capacitor Android `6.2.2`.
4. The historical source/build archive preserves matching `pnpm-lock.yaml` files, and the baseline reconstruction report identifies `pnpm-lock.yaml` as a matched dependency/build input.
5. The archived F1 build inputs and package/lockfile copies are byte-identical between `src/` and `build-config/` for the package and both lockfiles.

### Evidence for npm

1. `src/package-lock.json` exists and is lockfile version 3.
2. `build-config/package-lock.json` also exists and is byte-identical to `src/package-lock.json`.
3. Package scripts use `npm run build` for the Android convenience script.

### Determination

There is **no explicit repository declaration** making one package manager authoritative. The internal build graph nevertheless points to pnpm as the intended installer because the pnpm lockfile, pnpm override, and generated `.pnpm` module paths align with the archived resolved Capacitor tree. The npm lockfile appears to be a parallel/copy artifact rather than the strongest authority.

This is a documented inference from repository evidence, not a declared fact.

## 3. Exact installation attempts

### Attempt A — npm

```text
Directory: src/
Command: npm ci --ignore-scripts
Tool: npm 10.9.2, Node v22.13.0
Result: FAIL before installation
First dependency-resolution failure:
  npm error `npm ci` can only install packages when package.json and package-lock.json are in sync.
  Invalid: lock file's @types/node@26.5.0 does not satisfy @types/node@22.20.5
  Invalid: lock file's undici-types@8.9.0 does not satisfy undici-types@6.21.0
```

No lockfile was edited.

### Attempt B — installed pnpm 11

```text
Directory: src/
Command: pnpm install --frozen-lockfile --ignore-scripts
Tool: pnpm 11.25.0, Node v22.13.0
Result: FAIL before installation
First failure:
  ERR_PNPM_LOCKFILE_CONFIG_MISMATCH
  current overrides configuration does not match the value found in the lockfile
```

This was an environment/tool-version probe, not treated as the intended repository toolchain because the project declares no pnpm version.

### Attempt C — pnpm v9-compatible lockfile

```text
Directory: src/
Command: npx --yes pnpm@9.15.5 install --frozen-lockfile --ignore-scripts
Tool: pnpm 9.15.5, Node v22.13.0
Result: resolution passed; installation FAILED
First failure:
  ENOENT: no such file or directory, scandir
  /home/ubuntu/grimchess-f1-forensic/vendor/tar-compat
```

The same attempt in `build-config/` produced the identical missing-local-override failure.

### Attempt D — Corepack

```text
Command: corepack pnpm --version
Tool: Corepack 0.30.0 bundled with Node v22.13.0
Result: FAIL before package-manager execution
First failure: Corepack signature verification error: Cannot find matching keyid
```

Because no `packageManager` or Corepack configuration is declared, no Corepack version was selected or altered. This failure is recorded as an environment limitation, not repaired.

## 4. Build/test consequence

Because the authoritative-looking pnpm installation cannot complete, the following were not run in this Order 1.5 attempt:

- repository test command;
- web build;
- Capacitor synchronization;
- Android APK build.

The existing Order 1 test/build results remain valid as historical evidence: dependencies were absent, tests could not resolve `tsx`, and TypeScript could not resolve React/Capacitor/chess dependencies.

## 5. What was not changed

- `package.json` unchanged.
- `package-lock.json` unchanged.
- `pnpm-lock.yaml` unchanged.
- No `vendor/tar-compat` substitute created.
- No application source changed.
- No Stockfish setting changed.
- No NNUE asset changed.
- No move-selection behavior changed.

## 6. Exact obstruction and next possible experiment

The reproducibility break is not yet proven to be a lockfile-resolution defect. Under pnpm `9.15.5`, the lockfile is accepted as frozen and the first failure is the absent local override target. A separately isolated repair experiment could test whether restoring the exact intended `vendor/tar-compat` artifact or removing the override in a disposable copy permits installation, but that is outside Order 1.5 and must not alter this baseline.


# Order 1.7 Addendum — Disposable Compatibility Experiment

## Result

**COMPATIBILITY_CONFIRMED_FOR_SYNTHETIC_CANDIDATE_ONLY.** The accepted F1 tree installs with the committed pnpm lockfile when the missing local package is supplied in a disposable workspace at the path required by the lockfile. The supplied package is explicitly a synthetic reconstruction, not a recovered historical artifact. No F1 source, dependency declaration, lockfile, Stockfish asset, NNUE asset, or move-selection code was changed.

## Published consumer contract

The published `@capacitor/cli@6.2.2` package was retrieved without installing it into the F1 repository. Its registry metadata declares `tar: ^6.1.11`. Its only direct tar import is in `dist/util/template.js`:

```js
const tar_1 = tslib_1.__importDefault(require("tar"));
async function extractTemplate(src, dir) {
  await mkdirp(dir);
  await tar_1.default.extract({ file: src, cwd: dir });
}
```

The consumer therefore requires `__importDefault(require("tar")).default.extract(...)`, not merely a package named `tar`.

## Candidate comparison

| Candidate | Consumer expression | Frozen local-edge contract | Finding |
|---|---:|---:|---|
| Public `tar@6.1.11` | Pass | No | Interface-compatible direct package, but it does not satisfy the committed `file:../vendor/tar-compat` edge |
| Public `tar@7.5.22` direct | Fail | No | Named `.extract` exists, but `__esModule` leaves `default` undefined |
| Naive wrapper `module.exports = require('tar-upstream')` | Fail | Package shape only | Upstream `__esModule` survives; `default.extract` remains unavailable |
| Synthetic plain-object wrapper | Pass | Pass | Compatible candidate; **not historical evidence** |

The synthetic candidate was:

```js
'use strict';
const upstream = require('tar-upstream');
module.exports = Object.assign({}, upstream);
```

## Frozen-lock installation

A disposable copy was created at `/tmp/grimchess-order17-workspace`. The candidate was placed only at `/tmp/grimchess-order17-workspace/vendor/tar-compat`. Command:

```text
npx --yes pnpm@9.15.5 install --frozen-lockfile --ignore-scripts
```

The command reported frozen resolution accepted, 180 packages installed, and completion in 1.4 seconds. The relevant tree was:

```text
grimchess-mobile
└─ @capacitor/cli 6.2.2
   └─ tar file:../vendor/tar-compat
      └─ tar 7.5.22
```

The disposable lockfile hash was unchanged:

```text
35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748
```

The resulting runtime resolution had `rawHasEsModule=false`, `defaultHasExtract=true`, and `cliExpressionWorks=true`. The exact published `extractTemplate()` function also successfully extracted a temporary gzip-compressed archive and recovered the expected probe file.

## Evidence limits

The public [Capacitor issue #8310](https://github.com/ionic-team/capacitor/issues/8310) and [pull request #8313](https://github.com/ionic-team/capacitor/pull/8313) confirm a later Capacitor 7 tar export incompatibility and named-import fix. They do not identify GrimChess’s missing package or prove that the synthetic wrapper was historical. No web bundle, APK, AAB, or Android build was produced in Order 1.7.
