# GrimChess Order 1.5 — Result

## Final result

**REPRODUCTION BLOCKED; baseline preserved.**

The repository does not declare an exact package manager or version. Repository evidence points to pnpm as the intended package manager, but the exact version is not locked. A pnpm `9.15.5` compatibility attempt accepted the frozen lockfile and then failed at the absent local override target:

```text
/home/ubuntu/grimchess-f1-forensic/vendor/tar-compat
```

The matching `build-config` package/lock pair fails identically. No repair was attempted.

## Required answers

### 1. Declared toolchain

- `packageManager`: not declared.
- `engines`: not declared.
- Node/npm/pnpm requirements: not declared.
- Corepack configuration: absent.
- Capacitor: manifest `^6.0.0`; lock resolves core/android/CLI `6.2.2`, preferences `6.0.4`.
- Gradle wrapper: `8.2.1`.
- Android Gradle Plugin: `8.2.1`.
- TypeScript: `^5.5.3`, lock `5.9.3`.
- Vite: `^5.3.4`, lock `5.4.21`.
- React/React DOM: `^18.3.1`, lock `18.3.1`.

### 2. Authoritative lockfile

No explicit authority declaration exists. Pnpm is the stronger intended path because of the pnpm v9 lockfile, pnpm override, generated `.pnpm` Capacitor paths, and historical provenance. Npm also has a lockfile, but `npm ci` fails before installation due to lock/package resolution mismatches.

### 3. Exact toolchain attempts

| Command | Tool | Result |
|---|---|---|
| `npm ci --ignore-scripts` | npm 10.9.2 / Node 22.13.0 | Fails: `@types/node` and `undici-types` lock mismatch |
| `pnpm install --frozen-lockfile --ignore-scripts` | pnpm 11.25.0 | Fails: lockfile/config mismatch |
| `npx --yes pnpm@9.15.5 install --frozen-lockfile --ignore-scripts` | pnpm 9.15.5 / Node 22.13.0 | Frozen resolution passes; install fails: missing `vendor/tar-compat` |
| same in `build-config/` | pnpm 9.15.5 | Same missing local override failure |
| `corepack pnpm --version` | Corepack 0.30.0 | Fails signature verification; no repository Corepack config exists |

### 4. Tests/build/artifacts

Tests, web build, Capacitor sync, and Android build were **not run after the authoritative pnpm installation failed**. No new artifact was produced. The pre-existing frozen F1 APK remains present with SHA-256 `77f33dc3a825c02a59d65c011b52956b85d081b01008ea82c7ef1c6b34b209dc`.

### 5. Order 1 instrumentation validation

The dependency-free controlled harness still passes:

```text
fenAfterPlayer
→ StockfishAdapter.getBestMove()
→ parsed bestmove
→ playUciMove()
→ fenAfterBot
```

The harness reports:

```json
{
  "status": "PASS",
  "selectedBy": "StockfishAdapter.getBestMove",
  "passedTo": "playUciMove",
  "appliedMove": "e2e4",
  "externalArchitectureConsumedByDecision": false
}
```

Static source inspection confirms `PredictionMap`, `ParadoxEngine`, and `ForceModel` are not consumed by the immediate move-selection call. No application code, Stockfish code, NNUE asset, dependency declaration, or lockfile was changed in Order 1.5.

## Exact obstruction

The first actionable repository obstruction under the pnpm-compatible frozen lockfile is a missing local dependency override target. This report does not claim that the lockfile itself is repaired or irreparably invalid. It records the boundary at which reproduction stops.

## Next action boundary

A separately isolated repair experiment may investigate the provenance and contents of `vendor/tar-compat`. That would require explicit authorization and must not modify this baseline branch or silently alter dependency resolution.

**Order 2 has not begun.**
