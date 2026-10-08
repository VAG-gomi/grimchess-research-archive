# GrimChess Order 1 — Baseline Lock

## Status

**Branch:** `order-1-baseline-instrumentation`

**Baseline commit before instrumentation:** `f7cd9a89e8c4f6366c7ed7a778ae3acf0b89e180`

**Baseline Git tree hash:** `c4748c64a50679c1a83954edbe3f028be05be2c9f0f8769edb6b3aad6ef836cc`

**Post-instrumentation source-tree hash:** `740f6157f5134f97e847250aa59653dac97f8d3d7fe1e92a9fb7add96d1abf37`

The baseline is preserved as the parent commit. The Order 1 branch adds observational tracing only; it does not implement candidate re-ranking, Proto-Hybrid decision-making, or a fallback for empty candidates.

## Source and package locks

| Item | SHA-256 |
|---|---|
| `src/package.json` | `8dea622939b15e6913efdc02bb20dffe3c6d457bd86d6745daa6bfa48633c8af` |
| `src/package-lock.json` | `7c7ee7ded25b6c43159eca1f064c00392ed9935683fd3a42aafd1322974fb0e5` |
| `src/pnpm-lock.yaml` | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` |

## Active Stockfish assets

| Asset | SHA-256 |
|---|---|
| `stockfish-nnue-16-single.js` | `e2958bb89fc6ee0faedde87284bbb7e14da2ab224f06ca1bd82e62eaca87d00b` |
| `stockfish-nnue-16-single.wasm` | `a7acf7f20cb81d755b39b3dd42a4bdfd6e8c8d3d203d9fbdc525e40e1f68df08` |

These asset files were not modified.

## Versions

| Tool/dependency | Version |
|---|---|
| Node | `v22.13.0` |
| npm | `10.9.2` |
| pnpm | `11.25.0` |
| Java | `openjdk 21.0.12.1` |
| Gradle wrapper | `8.2.1` |
| Android Gradle Plugin | `8.2.1` |
| Capacitor package family | `6.x` in manifest; lock resolves Android/Core/CLI `6.2.2`, Preferences `6.0.4` |
| TypeScript manifest range | `^5.5.3` |
| Vite manifest range | `^5.3.4` |
| React manifest range | `^18.3.1` |
| chess.js manifest range | `^1.0.0-beta.8` |

## Environment

- OS: Ubuntu 24.04 sandbox
- Architecture: Linux x86_64
- `adb`: unavailable
- Repository working tree before Order 1 branch: clean
- No Android device or emulator attached
- No APK was generated

## Reproducibility attempt

1. `npm ci --ignore-scripts`: **failed before installation** because the committed npm lockfile is inconsistent with the package metadata resolution recorded by the installed npm version:
   - lock `@types/node@26.5.0` does not satisfy `@types/node@22.20.5`;
   - lock `undici-types@8.9.0` does not satisfy `undici-types@6.21.0`.
2. `pnpm install --frozen-lockfile --ignore-scripts`: **failed before installation** with `ERR_PNPM_LOCKFILE_CONFIG_MISMATCH`; the package-level `pnpm.overrides` configuration is not accepted by the installed pnpm version and does not match the lockfile configuration.
3. `npm test`: **failed because dependencies were not installed**; all three test files reported `ERR_MODULE_NOT_FOUND` for `tsx`.
4. `npm run build`: **failed because dependencies were not installed**; TypeScript reported missing `react`, `react-chessboard`, `chess.js`, Capacitor packages, `@types/node`, and JSX runtime/types.
5. Android Gradle wrapper: Gradle `8.2.1` downloaded successfully; an APK build was not attempted because the web dependency installation failed and no generated `dist` existed.

No manifests or lockfiles were changed to make the build pass. No dependency was silently upgraded or installed.

## Instrumentation lock

The Order 1 branch changes only:

- `src/src/forensics/ForensicTrace.ts`
- `src/src/simulator/StockfishAdapter.ts`
- `src/src/App.tsx`

It adds decision IDs and events for decision start, engine result, stale rejection, completion, and complete engine response fields. It does not alter the UCI commands, search depths, MultiPV values, parser logic, candidate conversion, prediction logic, or move application logic.
