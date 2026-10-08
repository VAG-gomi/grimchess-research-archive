# GrimChess Order 1.5 — Toolchain Lock

## Declared versus resolved

| Layer | Declared in repository | Resolved/observed | Confidence |
|---|---|---|---|
| Package manager | None | pnpm is the strongest internal indication; exact version absent | Medium, inferred |
| Node | None | Historical build report used JDK 17 but does not state Node; current environment is Node `22.13.0` | Not locked |
| npm | None | Current `10.9.2`; npm lock is inconsistent under this version | Not locked |
| pnpm | None | Lockfile `9.0`; pnpm `9.15.5` accepts frozen resolution, then fails on absent local override | Version not declared; compatible probe |
| Corepack | No config | Corepack `0.30.0`; default invocation fails signature verification | Not configured |
| Capacitor Android | `^6.0.0` | `6.2.2` | Locked resolution |
| Capacitor Core/CLI | `^6.0.0` | `6.2.2` | Locked resolution |
| Capacitor Preferences | `^6.0.0` | `6.0.4` | Locked resolution |
| Android Gradle Plugin | `8.2.1` | `8.2.1` | Explicit |
| Gradle wrapper | `8.2.1-all.zip` | `8.2.1` | Explicit |
| Android SDK | min 22, compile 34, target 34 | Same | Explicit |
| Build Tools | Historical report `34.0.0` | Not checked as installed | Historical only |
| TypeScript | `^5.5.3` | `5.9.3` in pnpm lock | Locked resolution |
| Vite | `^5.3.4` | `5.4.21` in pnpm lock | Locked resolution |
| React | `^18.3.1` | `18.3.1` | Locked resolution |
| React DOM | `^18.3.1` | `18.3.1` | Locked resolution |
| chess.js | `^1.0.0-beta.8` | `1.4.0` | Locked resolution |

## Files checked

- `src/package.json`
- `src/package-lock.json`
- `src/pnpm-lock.yaml`
- `build-config/package.json`
- `build-config/package-lock.json`
- `build-config/pnpm-lock.yaml`
- `src/android/gradle/wrapper/gradle-wrapper.properties`
- `src/android/build.gradle`
- `src/android/variables.gradle`
- `src/android/capacitor.settings.gradle`
- `README.md`
- `docs/BUILD_REPRODUCTION.md`
- `F1_BUILD_REPRODUCTION.md`
- historical commits `e7af810`, `98ecc88`, and current baseline ancestry

## Lockfile hashes

| File | SHA-256 |
|---|---|
| `src/package.json` | `8dea622939b15e6913efdc02bb20dffe3c6d457bd86d6745daa6bfa48633c8af` |
| `src/package-lock.json` | `7c7ee7ded25b6c43159eca1f064c00392ed9935683fd3a42aafd1322974fb0e5` |
| `src/pnpm-lock.yaml` | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` |
| `build-config/package.json` | `8dea622939b15e6913efdc02bb20dffe3c6d457bd86d6745daa6bfa48633c8af` |
| `build-config/package-lock.json` | `7c7ee7ded25b6c43159eca1f064c00392ed9935683fd3a42aafd1322974fb0e5` |
| `build-config/pnpm-lock.yaml` | `35763217e08d637b74a2617415ec9dc178fc17c3323708a1497e352d415f4748` |

## Authority conclusion

No explicit package-manager declaration exists. The project should be treated as **pnpm-intended but version-undetermined** for forensic purposes, based on the pnpm-specific override, v9 lockfile, generated `.pnpm` paths, and historical build-input provenance. The npm lockfile must not be silently discarded or regenerated; it independently fails `npm ci` under the tested npm version.


# Order 1.7 Addendum — Dependency Interface Lock

## Additional locked evidence

| Item | Evidence |
|---|---|
| Required override | `tar: file:../vendor/tar-compat` |
| Required local dependency alias | `tar-upstream: tar@7.5.22` |
| Published consumer | `@capacitor/cli@6.2.2` |
| Published consumer dependency | `tar: ^6.1.11` |
| Consumer call | `__importDefault(require('tar')).default.extract({ file, cwd })` |
| Disposable installer | pnpm `9.15.5` |
| Frozen-lock result | PASS; lockfile unchanged |
| Historical local package | NOT RECOVERED |

## Candidate interface findings

`tar@6.1.11` is a CommonJS package with a direct `.extract` export and satisfies the published Capacitor 6 expression, but it does not satisfy the frozen local-package edge. `tar@7.5.22` exposes named exports and `__esModule: true`; direct use fails the Capacitor 6 transpiled default-import expression. A naive re-export fails for the same reason. A synthetic wrapper that copies the upstream enumerable exports into a plain object passes both the frozen edge and the consumer interface.

The synthetic wrapper is a compatibility candidate only. It is not a historical toolchain declaration and must not be promoted to baseline provenance.

## External references

- [Capacitor CLI registry metadata](https://registry.npmjs.org/@capacitor%2fcli)
- [Capacitor CLI npm page](https://www.npmjs.com/package/@capacitor/cli)
- [Capacitor issue #8310](https://github.com/ionic-team/capacitor/issues/8310)
- [Capacitor pull request #8313](https://github.com/ionic-team/capacitor/pull/8313)
- [tar 6.1.11 registry metadata](https://registry.npmjs.org/tar/6.1.11)
- [tar 7.5.22 registry metadata](https://registry.npmjs.org/tar/7.5.22)
