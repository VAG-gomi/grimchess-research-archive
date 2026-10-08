# GrimChess — Order 1.8 Result

## Selected state

# **SYNTHETIC_RUNTIME_SUCCESS**

This is the highest state actually demonstrated in the disposable synthetic environment.

## Classification

```text
BASELINE TYPE:
Synthetic Compatibility Reconstruction

HISTORICAL tar-compat:
NOT RECOVERED

SYNTHETIC tar-compat:
CONFIRMED COMPATIBLE FOR TESTED INTERFACE

HISTORICAL F1 BUILD:
NOT REPRODUCED
```

## Demonstrated results

| Boundary | Result |
|---|---|
| Exact frozen dependency installation | PASS |
| Lockfile preservation | PASS; before and after SHA-256 identical |
| Dependency graph | PASS; `@capacitor/cli 6.2.2 → local tar-compat → tar-upstream 7.5.22` |
| Locked package versions | PASS; no upgrades |
| Repository tests | PASS; 38/38 tests |
| Web build | SUCCESS |
| Source maps | Present |
| Order 1 instrumentation in source/build | PRESERVED |
| Capacitor sync | SUCCESS |
| Android debug build | BLOCKED_BY_ENVIRONMENT; Android SDK unavailable |
| Web runtime smoke test | SUCCESS |
| Forensic transaction export | SUCCESS |
| Immediate decision architecture | PRESERVED; Stockfish-controlled |

## Runtime evidence

The disposable web build was served locally and exercised minimally. The application started, displayed the chessboard, accepted the legal human move `c2c4`, received the engine reply `e7e5`, applied that move, and remained responsive.

The exported trace contains 154 events, including:

```text
DECISION_STARTED
DECISION_ENGINE_RESULT: parsedBestMove = e7e5
DECISION_COMPLETED: moveApplicationResult = applied
```

The dependency-free controlled decision-boundary test also passed:

```json
{
  "status":"PASS",
  "selectedBy":"StockfishAdapter.getBestMove",
  "passedTo":"playUciMove",
  "externalArchitectureConsumedByDecision":false
}
```

The synthetic dependency did not alter the decision path.

## Android boundary

The Android build was attempted with the existing Gradle wrapper and configuration. It was blocked before compilation because the sandbox had no Android SDK location:

```text
SDK location not found. Define a valid SDK location with an ANDROID_HOME environment variable or by setting the sdk.dir path in android/local.properties.
```

This is classified as environmental evidence, not an application or synthetic-dependency failure. No APK was produced and no Android configuration was changed.

## What this order establishes

This order establishes that the accepted F1 source can be installed, tested, compiled into a web build, synchronized through Capacitor, and exercised in a minimal web runtime when supplied with the previously tested synthetic compatibility dependency.

It also establishes that the Order 1 instrumentation survives the build and that the immediate move-selection path remains:

```text
fenAfterPlayer
  → StockfishAdapter.getBestMove()
  → parsed bestmove
  → playUciMove()
  → fenAfterBot
```

External architecture output remains outside immediate move selection.

## What this order does not establish

It does not recover historical `tar-compat`, reproduce the historical F1 build environment, reproduce a historical APK, establish chess strength or Elo, or demonstrate Proto-Hybrid effectiveness. Functional equivalence in this synthetic environment must not be converted into historical provenance.

## Gate after Order 1.8

The dependency investigation is sufficiently resolved for controlled experimental work, subject to retaining the synthetic/historical distinction. Any future baseline measurement must be labeled as a synthetic experimental build and must preserve:

```text
B0 = Stockfish 16 + existing GrimChess source + NO external decision influence
```

Proto-Hybrid implementation remains outside this order and requires its own explicitly authorized order. No Proto-Hybrid logic was added here.
