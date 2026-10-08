# GrimChess — Order 1.7 Result

## Final result

**COMPATIBILITY_CONFIRMED; HISTORICAL PROVENANCE UNRESOLVED**

A disposable synthetic package can satisfy the exact dependency boundary recorded by the accepted F1 lockfile. With that package present at `vendor/tar-compat`, pnpm 9.15.5 installs the frozen lock without modifying the lockfile, and the published Capacitor CLI 6.2.2 extraction function executes successfully against a temporary archive.

This does not recover the original missing package. The candidate is not historical evidence, is not committed as an application dependency, and must not be treated as a repaired baseline.

## Evidence chain

The evidence chain is:

```text
committed pnpm override
  -> file:../vendor/tar-compat
  -> local package named tar
  -> tar-upstream alias to tar@7.5.22
  -> published @capacitor/cli@6.2.2
  -> tslib __importDefault(require('tar'))
  -> default.extract({ file, cwd })
  -> successful temporary archive extraction
```

The chain is behaviorally complete for the tested dependency interface. It is not historically complete because the original package contents, creation commit, author, provenance, and intended compatibility policy are absent.

## What this order proves

1. The prior installation obstruction was a missing local dependency artifact, not a lockfile-resolution contradiction once the required path is supplied.
2. The published Capacitor 6.2.2 consumer expects a CommonJS/default-compatible tar surface.
3. Direct `tar@7.5.22` is not compatible with that consumer expression.
4. A naive re-export of tar 7 is also not compatible.
5. A plain-object compatibility wrapper around tar 7 is compatible with both the frozen lock edge and the tested consumer expression.
6. The lockfile itself remained byte-stable during the successful disposable install.

## What this order does not prove

It does not prove that the synthetic wrapper is the historical `vendor/tar-compat` package. It does not prove that the package was created to address the later public Capacitor 7 tar issue. It does not prove a web or Android build. It does not establish a release environment, artifact reproducibility, or application behavior.

The public Capacitor sources are supporting context only. Issue [#8310](https://github.com/ionic-team/capacitor/issues/8310) and PR [#8313](https://github.com/ionic-team/capacitor/pull/8313) document a later tar export incompatibility and a named-import fix, but they do not identify GrimChess’s missing package.

## Repository safety

The experiment did not change:

- `package.json`, `package-lock.json`, or `pnpm-lock.yaml`;
- Stockfish JavaScript or WASM;
- NNUE assets;
- TypeScript/React decision code;
- Android/Gradle inputs;
- move-selection functions or runtime instrumentation.

All candidate files and installed dependencies were confined to `/tmp`.

## Next-order gate

Order 1.7 is complete. A future order may either:

- recover the actual vendor package from additional provenance evidence; or
- run a separately approved **synthetic compatibility repair experiment**, clearly labeled as synthetic and never merged into the forensic baseline without explicit approval.

No Proto-Hybrid implementation is authorized by this result.

## Status vocabulary

| Claim | Status |
|---|---|
| Frozen-lock compatible candidate exists | CONFIRMED |
| Candidate is historical | UNRESOLVED |
| Baseline dependency source recovered | NO |
| Production build reproduced | NO |
| Stockfish or NNUE changed | NO |
| Move selection changed | NO |
| Proto-Hybrid implemented | NO |
