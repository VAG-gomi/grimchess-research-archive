# Unresolved Archival Gaps

**Date:** 2026-10-09
**Method:** mechanical verification of the git-cloned archive against its own manifests, plus the archive's explicitly admitted limitations.

## A. Explicitly admitted gaps (OBSERVED)

From `research/ORDER_6_6_ARCHIVAL_LIMITATIONS.md` — MISSING_FROM_ARCHIVE:

1. Complete original Manus conversation transcript — **MISSING**
2. Complete export of internal Manus command/tool/browser transcripts — **MISSING**
3. Verbatim instruction text for Orders 0–6 and Order 7, except the preserved Order 6.5 and 6.6 attachments — **MISSING** (corroborated by `research/ORDER_TEXT_PROVENANCE.md`: all other orders classified SUMMARY ONLY, i.e. reconstructed summaries, not verbatim)
4. Exact per-order intermediate Git commits/patches for Orders 2–5 — **MISSING** (corroborated by `research/ORDER_PATCH_AVAILABILITY.md`: "Exact per-order intermediate source states were not present as exportable Git commits or patch files"; "no patches are invented")
5. Standalone `npm test`, `npm run build`, `npm run sync` stdout/stderr logs as separate files — **MISSING** (only reports preserved, labelled as reports not logs)
6. A separately exported browser-session artifact bundle beyond the preserved JSONL traces and disposable harness files — **MISSING**

UNRESOLVED item: "The originally recorded version-examination hash in Order 6.6 contains a typo."

## B. Gaps found by independent mechanical verification (OBSERVED)

7. **97 of 761 completion-manifest entries absent from the git-cloned archive.**
   `research/RESEARCH_FREEZE_COMPLETE_SHA256.txt` lists 761 files (paths relative to `research/`). Recomputed SHA-256 of every listed file in the cloned tree: 664 MATCH, 0 MISMATCH, 97 FILE_MISSING.
   All 97 missing files are under `SYNTHETIC_WORKSPACE/src/android/` (83 files: Android/Capacitor project inputs, Gradle caches) and `SYNTHETIC_WORKSPACE/src/dist/` (14 files: `index.html`, bundled `assets/`, `order4/`, `order4_1/`, `order5_ref/` harness bundles).
   Root cause: `research/SYNTHETIC_WORKSPACE/.gitignore` lines 5 and 11 exclude `src/dist/order4/`, `src/dist/order4_1/`, `src/dist/order5_ref/`, `src/dist/index.html`, `src/dist/assets/`, and `src/android/` (the android tree is absent entirely; `ls` shows no such directory). The manifest was evidently generated before git exclusion, so the completion manifest's hashes for these files cannot be verified from a git clone. Stockfish engine assets (`src/dist/stockfish/*`, 4 files) ARE tracked and present. The archive's own intent (BUILD_ARTIFACT_MANIFEST: generated dependency dirs and intermediate build outputs intentionally excluded) explains the exclusion, but the manifest still listing them is an internal inconsistency: the completion manifest cannot be treated as fully verifiable from the published git archive.
   Classification: **MISSING** (referenced by manifest, absent from repo; hashes recorded but files unrecoverable from the archive).

8. **Version-examination commit identifier conflict (resolved against evidence).**
   - `research/ORDERS/ORDER_6_6.md` line 91: `d3cd3d3125bc7264173cc3a4aaa120f495e172` (40 chars, missing "88")
   - `research/ORDERS/ORDER_6_6.md` line 101: `d3cd3d3125bc7264173cc4a3aaa120f495e172` (further corrupted variant — `3cc4a` instead of `3cc3a`)
   - `research/ORDER_6_6_ARCHIVAL_LIMITATIONS.md` UNRESOLVED: repeats the typo `d3cd3d3125bc7264173cc3a4aaa120f495e172` while claiming it is "the intended commit" and "that exact commit is archived" — self-contradictory.
   - Authoritative evidence: the archived snapshot directory is `research/SOURCE_SNAPSHOTS/grimchess-version-examination/d3cd3d3125bc726417388cc3a4aaa120f495e172/` (OBSERVED on disk); `order19/ORDER_6_CRYPTO_MANIFEST.txt` line 16 records `grimchess-version-examination: d3cd3d3125bc726417388cc3a4aaa120f495e172`; `research/PROVENANCE/repository-history.md` records the same; `research/RESEARCH_FREEZE_GITHUB_RECORD.md` states it "was resolved locally as d3cd3d3125bc726417388cc3a4aaa120f495e172; the discrepant recorded text is documented as unresolved rather than silently substituted."
   Resolution: the true archived commit is `d3cd3d3125bc726417388cc3a4aaa120f495e172`. The "unresolved" item in the limitations document is stale/confused — the discrepancy was resolved by the github record and the crypto manifest. What remains genuinely unknown is the *original* typo'd string's origin; it does not affect recoverability.
   Classification: **PRESENT_AND_VERIFIED** (snapshot present at the corrected commit id) with a documented identifier discrepancy.

9. **Order text coverage gap.**
   `research/ORDERS/` contains no `ORDER_1_6.md` and no `ORDER_1_7.md`, although root result files `ORDER_1_6_RESULT.md` and `ORDER_1_7_RESULT.md` exist, and `research/ORDER_TEXT_PROVENANCE.md` has no row for Order 1.6 at all (it jumps from 1.5 to 1.7) and no row for plain Order 1. This is a provenance-table gap, not a loss of result evidence (the result files are present).
   Classification: **MISSING** (order instruction text for 1.6; 1.6 row absent from provenance table).

10. **Completion-report supersession by remote metadata commits (resolved, not a gap).**
    The local checkout's `research/RESEARCH_ARCHIVE_COMPLETION_REPORT.md` says "FINAL COMPLETION TAG PENDING", but the completion tag `grimchess-research-archive-order-6-complete` -> `3328f0c` exists (OBSERVED via `git rev-parse`). The remote branch tip `7729145` (read-only, via `git show origin/research-freeze/order-6:...`) carries newer metadata-only commits dated 2026-10-09: `RESEARCH_FREEZE_GITHUB_RECORD.md` now states "Publication status: complete; remote branch and both tags independently verified", and the remote completion report says "COMPLETE — LOCAL MATERIALISATION AND GITHUB PUBLICATION VERIFIED". Those commits touch only metadata files (COMPLETE_FILE_INVENTORY.tsv, RESEARCH_FREEZE_COMPLETE_SHA256.txt, RESEARCH_FREEZE_GITHUB_RECORD.md, RESEARCH_ARCHIVE_COMPLETION_REPORT.md); freeze and completion tags remain immutable at their recorded targets. The local HEAD's older text is therefore superseded, not evidence of incompleteness.
    Classification: **NOT_APPLICABLE** as a content gap (publication-status record; local file is the checkout's historical state).

11. **Freeze tag vs materialisation split.**
    The freeze tag `grimchess-research-freeze-order-6` -> `34b4b7c` contains only 264 tracked files (reports/docs/manifests); `research/SOURCE_SNAPSHOTS/`, `research/SYNTHETIC_WORKSPACE/`, `research/VARIANTS/`, and most `research/RAW_EVIDENCE/` were added in the materialisation commit `99c1a18` (894 files). The completion tag `grimchess-research-archive-order-6-complete` -> `3328f0c` (895 files) is the commit that contains the full archive. Anyone validating from the freeze tag alone would miss the snapshots and synthetic workspace.
    Classification: **NOT_APPLICABLE** as a "gap" (by design, documented in the completion report), but an important verification boundary to record.

12. **Stale `StockfishAdapter.ts` hash in forensic manifests (OBSERVED).**
    `FORENSIC_MANIFEST.json` (line 1706), `FORENSIC_MANIFEST.md` (line 761), and `forensic/GRIMCHESS_FORENSIC_F1_INSTRUMENTATION_MANIFEST.json` (line 19) all record `5774b51a15b9fc17c86b08f5316ac914696854f33ad89eae5ff739a25476a90a` for `src/src/simulator/StockfishAdapter.ts`. Independently recomputed this session: the working tree and synthetic-workspace copies hash `c2ae1750d7f9f2edc82e6f2d45538d28ba4786380caf234737fcb42ab0051f55`; the archived F1 snapshot copy hashes `b7f5a0a25b16ea9adb4c8830b7090277afec6b8a622c5994648869fd8f195d38`. **No file in the repository hashes to the recorded value.** Diff between the snapshot copy and the tree copy: exactly one line (line 165 adds `rawUciOutput: result` to the parse-result return). The one-line edit's provenance is UNKNOWN — no archive record explains when or why it was made, and the manifest was not re-hashed.
    Classification: **PRESENT_BUT_UNVERIFIED** (file present; its recorded manifest hash unverifiable against any preserved copy). Impact: bounded — the file is source, its content is readable, and all other frozen identifiers (B1 hash, panel hashes, Stockfish asset hashes, APK hashes) verify cleanly. It does not affect the Order 2–6 experimental evidence, but it means the forensic manifest cannot be used to authenticate this file.

13. **Three stale hashes in the Order-6 freeze manifest (OBSERVED).**
    `research/RESEARCH_FREEZE_ORDER_6_SHA256.txt` records older hashes for three files that were edited between the freeze commit (`34b4b7c`) and the completion commit (`3328f0c`): `research/ARTIFACT_INDEX.md` (freeze `85b0e8ce…`, actual `d832f9c6…`), `research/MANUS_SESSION_ARCHIVE.md` (freeze `bcaeea…`, actual `a41de70d…`), `research/NEW_MANUS_SESSION_BOOTSTRAP.md` (freeze `17b42ef4…`, actual `295297a3…`). The completion manifest (`RESEARCH_FREEZE_COMPLETE_SHA256.txt`) carries the current, verified hashes. INFERRED: freeze manifest was computed before final edits; not re-issued. Impact: bounded — the current hashes verify; the freeze manifest must not be used alone to authenticate those three files.
    Classification: **PRESENT_AND_VERIFIED** (against the completion manifest), with stale freeze-manifest records noted.

## C. What is confirmed present (OBSERVED)

- 664/761 completion-manifest files verified byte-identical by SHA-256 (0 mismatches).
- Parent-manifest chain intact: `RESEARCH_FREEZE_COMPLETE_PARENT_SHA256.txt` records `b394dd7276b42875a3587b76be38d63687327139104a42862b2aec104e956f84` for the completion manifest — recomputed SHA-256 of the file matches exactly.
- Freeze tag (`34b4b7c`), materialisation commit (`99c1a18`), completion tag (`3328f0c`), and final verification commits (`3b8b980`, `df78df7`, `7729145`) all resolve; tags point at the recorded commits.
- B1 implementation hash `af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0` recorded consistently across Order 2/2.1/2.2 crypto manifests, Order 2 artifact manifest, Order 3 determinism report/JSON, and selection-distribution JSON.
- Raw JSONL evidence present for Orders 1.9–5 and 6 audit artifacts (see `SOURCE_AND_EVIDENCE_CLOSURE.tsv` for per-file classification).

## D. Items impossible to establish

- Whether the verbatim historical order instructions (Orders 0–6, 7) ever existed in exportable form — only summaries are preserved.
- Whether the Order 2–5 intermediate source states differed from what the final synthetic tree implies — no per-order diffs exist, so order-level changes cannot be replayed exactly; the preserved `research/PATCHES/synthetic-vs-source/synthetic-workspace.patch` is a full snapshot diff, not a per-order history.
- Any claim dependent on the missing Manus internal transcripts or standalone build/test logs.
