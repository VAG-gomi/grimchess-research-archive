# Manifest Errata — Order 6.7B

**Date:** 2026-10-09
**Policy:** historical hash values are never rewritten. A discrepancy is documented with its status and explanation; a newer manifest existing does not "fix" an older record.
**Status vocabulary:** `STALE_HISTORICAL_RECORD` = older manifest superseded by a newer record; `CURRENT_MISMATCH` = a record disagreeing with the currently preserved file; `UNVERIFIABLE_RECORD` = no preserved file matches the recorded hash; `MATCH` = verified.
**Evidence labels:** OBSERVED / INFERRED / UNKNOWN.

## 1. Stale rows in the older freeze manifest (`research/RESEARCH_FREEZE_ORDER_6_SHA256.txt`)

| Path | Recorded hash (freeze manifest) | Available file | Actual hash (recomputed) | Status | Explanation |
|---|---|---|---|---|---|
| `research/ARTIFACT_INDEX.md` | `85b0e8cec4ddea9b4e23ee60f57b6ec87c9a78fdde328ee56838a926544061ba` | `research/ARTIFACT_INDEX.md` | `d832f9c6edaa262947355a3dc8f2a892ad52e938ad5e4d976db649d7d4872c1d` | STALE_HISTORICAL_RECORD | OBSERVED: recorded hash matches no committed state — the file has a single-commit history (`34b4b7c`) at `d832f9c6…`; INFERRED: the recorded value was captured from an uncommitted pre-freeze edit. The completion manifest records the current, verified hash. |
| `research/MANUS_SESSION_ARCHIVE.md` | `bcaeeae0532c8a5f9d80c32a0aa4cf776db84feefcf79e1cc6f54f41912d9dd6` | `research/MANUS_SESSION_ARCHIVE.md` | `a41de70d99e35d7c3ee48f02db67243a7f9dec88c1992cef605c94bb23e4c744` | STALE_HISTORICAL_RECORD | OBSERVED: recorded hash equals the `34b4b7c` freeze-tag state (verified via `git show 34b4b7c:research/MANUS_SESSION_ARCHIVE.md`); the file was revised after the freeze tag, before the completion manifest. Current hash verified MATCH against the completion manifest. |
| `research/NEW_MANUS_SESSION_BOOTSTRAP.md` | `17b42ef4ff15c0b9303541497743f32e9ddb20547a8753c2715871a8f91f6e78` | `research/NEW_MANUS_SESSION_BOOTSTRAP.md` | `295297a37b110905e3322a32f03812cdce8bf5923844d8b05cd34e7c652f5f05` | STALE_HISTORICAL_RECORD | OBSERVED: recorded hash equals the `34b4b7c` freeze-tag state; file revised pre-completion. Current hash verified MATCH against the completion manifest. |

The older freeze manifest otherwise verifies cleanly against current files: 14/14 repo-root-scoped rows (9 `order19/*`, `src/package.json`, `src/package-lock.json`, `src/pnpm-lock.yaml`, `src/src/simulator/GrimHybridSelector.ts` including the B1 selector hash `af789a…d9cb0`) and 32/32 research rows recompute MATCH (OBSERVED).

## 2. `StockfishAdapter.ts` — recorded hash with no preserved preimage

Recorded hash (verbatim from all three manifests): `5774b51a15b9fc17c86b08f5316ac914696854f33ad89eae5ff739a25476a90a` (64 hex chars; the 6.7B task statement's 65-char transcription was a typo — noted, no evidence affected).

| Manifest | Path as recorded | Available copies (all hashed) | Status | Explanation |
|---|---|---|---|---|
| `FORENSIC_MANIFEST.json` | `src/src/simulator/StockfishAdapter.ts` (bytes 6720) | working tree `c2ae1750d7f9f2edc82e6f2d45538d28ba4786380caf234737fcb42ab0051f55`; f1-forensic snapshot `b7f5a0a2…` (7041 B); old-forensic `3241e2fd…` (5023 B); SYNTHETIC_WORKSPACE identical to working tree | UNVERIFIABLE_RECORD | OBSERVED: no preserved copy matches. The preimage — the F1-instrumented tree at `/home/ubuntu/work/GrimChess-Current-Forensic-Instrumented/grimchess-mobile` — was never archived (that path exists only in the manifest). The F1 manifest's own `baseline_sha256 3241e2fd…` matches the preserved old-forensic copy, so provenance is sound. Closest copies differ by exactly 1 line (`parseAnalysis` return gains `rawUciOutput: result`); against the baseline, 36 changed lines of F1-style observational instrumentation. The recorded file was a third, unpreserved instrumented variant of the same change class. |
| `FORENSIC_MANIFEST.md` | `` `src/src/simulator/StockfishAdapter.ts` `` | same 4 copies | UNVERIFIABLE_RECORD | Same provenance as above (OBSERVED). |
| `forensic/GRIMCHESS_FORENSIC_F1_INSTRUMENTATION_MANIFEST.json` | `src/simulator/StockfishAdapter.ts` (change: `OBSERVATIONAL_LOGGING_AND_EXPORT`, `baseline_sha256: 3241e2fd…`) | NONE (instrumented tree not preserved) | UNVERIFIABLE_RECORD | OBSERVED: primary source of the hash; the only document naming the recorded file's tree and baseline. No preimage preserved. |

**Reconciliation note:** the Order-6 freeze manifest itself records `c2ae1750…` — the current working-tree hash — for `src/src/simulator/StockfishAdapter.ts` (OBSERVED, 14/14 MATCH above). The `5774b51a…` hash exists only in the F1-era forensic documents; the Order-6 freeze manifest never shared it. Impact is bounded: B1 hash, panel hashes, Stockfish engine assets, and APK hashes all verify cleanly.

## 3. Further mismatches — `FORENSIC_MANIFEST.json` internal inventory

| Path | Recorded hash | Actual hash (recomputed) | Status | Explanation |
|---|---|---|---|---|
| `README.md` | `12ce12ff29f89d97dbee17c8252ec84e8a11fb48932e46ff46ac864f24c19064` | `181d23e8fa50b1a5053bd51204722d9d40eb43a395d502aefbcb15f1823d91cf` | CURRENT_MISMATCH | OBSERVED: recorded value describes the unpreserved F1-instrumented tree, not the current archive tree (verified: `App.tsx bbcb9e95…` and `ForensicTrace.ts 04e91a30…` recorded here exactly equal the F1 instrumentation manifest's instrumented hashes). |
| `src/src/App.tsx` | `bbcb9e95b65f77f677787ac145199daa82add1e9db02fa606660834231397bbe` | `20e380e089d3b63c5aa55b465ec54122846e04270a5a0a2a2a21a96fdc23afc1` | CURRENT_MISMATCH | Same provenance — recorded value is the F1 instrumented hash (OBSERVED identical to the F1 instrumentation manifest entry). |
| `src/src/forensics/ForensicTrace.ts` | `04e91a30abf9472b6171368e6ee4fd310a50e33e5243d714fac633718ef2a8fd` | `592d8eddbbb39e9fecc3a3cac60938c90af4e282e7982e98c0dc4ce64a9d7d0f` | CURRENT_MISMATCH | Same (OBSERVED). |
| `src/src/simulator/index.ts` | `7c1e2de0f884ac48d73e667b0b15f51f39d5e20eb3a2e51aaa13c1b3f8368dde` | `8685feb8cb0c5db9dc60bd598df39c35ea5e2f02c7748d32afca66b74daf459e` | CURRENT_MISMATCH | INFERRED: same F1-instrumented-tree provenance (not separately listed in the F1 manifest). |
| `src/src/simulator/types.ts` | `612c0afd32840e55f77d70d8b7295d686b96c8f4840173bd924e75181764f659` | `45262d15078e01ede5850e47aef261c130970a8018750d2ab5f90952608e5e61` | CURRENT_MISMATCH | INFERRED: same F1-instrumented-tree provenance. |

These five rows are accurate-about-a-lost-tree, not verifiable-against-a-preserved-file — same bounded-impact verdict as §2.

Also OBSERVED: `.git/COMMIT_EDITMSG`, `.git/HEAD`, `.git/config`, `.git/index`, `.git/logs/HEAD` rows in `FORENSIC_MANIFEST.json` differ from the current `.git/` — STALE_HISTORICAL_RECORD, benign: git metadata snapshots from manifest-generation time; the repo's git history legitimately advanced afterward. Not archive content.

## 4. Cross-reference self-consistency (all OBSERVED)

- `FORENSIC_MANIFEST.json` → F1 manifest hash `f8a6a9c0f97cc0a4865e91a14659796096ec4dc257ab1bc7735def2f6c166dc2` == recomputed hash of `forensic/GRIMCHESS_FORENSIC_F1_INSTRUMENTATION_MANIFEST.json`: **MATCH**.
- F1 manifest `baseline_manifest_sha256 da485125a2ed5f91e971d69d2eedc3c63a7ea108497489807e3e7b73843ecbc1` == recomputed hash of `forensic/GRIMCHESS_CURRENT_FORENSIC_BASELINE_MANIFEST.json`: **MATCH**.
- The manifest documents themselves (`FORENSIC_MANIFEST.json`/`FORENSIC_MANIFEST.md`, 3 copies: root, f1 snapshot, SYNTHETIC_WORKSPACE) are byte-identical across copies and MATCH the completion manifest: **MATCH**.

## 5. Recovery supplemental manifest vs completion manifest (97 paths)

- OBSERVED: `research/ORDER_6_7A_SUPPLEMENTAL_MANIFEST.txt` (97 `RECOVERED_EXACT` rows) vs `research/RESEARCH_FREEZE_COMPLETE_SHA256.txt`: **97/97 digests agree**.
- OBSERVED: recomputed file hashes vs supplemental manifest records: **97/97 MATCH**.
- The 2 `RECOVERY_RECORD` rows (reconciliation TSV, recovery report) are absent from the completion manifest — expected: they are post-freeze records committed 2026-10-09, after the completion freeze.

## Net verdict

The completion manifest is fully self-consistent with the current tree for its scope. All identified discrepancies are stale-historical records or records of the unpreserved F1-instrumented tree — none is a tamper signal, and no historical hash was altered.
