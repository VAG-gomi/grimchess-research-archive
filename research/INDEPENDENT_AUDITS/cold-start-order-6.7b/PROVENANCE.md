# Provenance — Independent Cold-Start Audit Records (Order 6.7C)

**Order:** 6.7C — Preserve Independent Cold-Start Audit Without Overwriting Existing Records
**Date:** 2026-10-09
**Scope:** archival only. No experimental implementation modified; Order 7 remains NOT EXECUTED.

## Commit identities

| Record | Commit (full SHA-1) | Parent | Branch | Remote state |
|---|---|---|---|---|
| Original cold-start validation (10 deliverables) | `4ad32563f07254451152f0ba7d768046f5b40c3e` | `3328f0cd6fec8405ac4f9d16e2611df343e6ad7a` (completion tag) | `reconstruction/cold-start-validation` (local) | Local-only; files preserved byte-for-byte in this consolidated branch |
| Independent Order 6.7B verification (6 records) | `1d267e40192994c4ab2a1b251e95bb52e6c8530f` | `71bc52263972bb243724457044256b4d89156e5d` (6.7A recovery head) | `archive-correction/order-6.7b-independent-verification` (local) | Published by 6.7C as `archive-correction/cold-start-independent-audit-original` → `1d267e40192994c4ab2a1b251e95bb52e6c8530f` (remote verified) |
| Older Manus Order 6.7A recovery | `14be8e8bc31d59143b9050cfc27b48cc289df6c6` | `77291452a6df18f39bb2ce14add1d0fd75fc2d2d` | `archive-correction/order-6.7a-file-recovery` | Remote (pre-existing) |
| Older Manus Order 6.7A metadata | `71bc52263972bb243724457044256b4d89156e5d` | `14be8e8bc31d59143b9050cfc27b48cc289df6c6` | `archive-correction/order-6.7a-file-recovery` | Remote head (pre-existing) |
| Older Manus Order 6.7B verification | `753f8ae17fc87aae43204ccf251cb7108c71705e` | `71bc52263972bb243724457044256b4d89156e5d` | `archive-correction/order-6.7b-independent-verification` | Remote (pre-existing) |
| Older Manus Order 6.7B publication metadata | `17654eddc65dc36ee42e4162712d4b63390a077e` | `753f8ae17fc87aae43204ccf251cb7108c71705e` | `archive-correction/order-6.7b-independent-verification` | Remote head (pre-existing); base of this consolidated branch |

No force-push, overwrite, reset, or history rewrite was performed on any branch.

## Copied documents — exact sources

Every file under `cold-start-reconstruction/` and `order-6.7b-verification/` was
extracted with `git show <commit>:<path>` and verified byte-for-byte: the
`git hash-object` of each written file equals the source blob hash. All 16 are
classified **copied byte-for-byte** (not newly authored, not edited).

### cold-start-reconstruction/ — from `4ad32563f07254451152f0ba7d768046f5b40c3e`

| File | Source path in 4ad3256 | SHA-256 |
|---|---|---|
| COLD_START_RESEARCH_RECONSTRUCTION.md | (repo root) COLD_START_RESEARCH_RECONSTRUCTION.md | d70a943259f3aa088893a18832f4466dd81a451765c624a47be7e1f229060411 |
| ORDER_CHRONOLOGY.tsv | (repo root) ORDER_CHRONOLOGY.tsv | e89417754701f93903510fb83c8d523924475b2e7f804559560e6a0e1aab0dd2 |
| SOURCE_AND_EVIDENCE_CLOSURE.tsv | (repo root) SOURCE_AND_EVIDENCE_CLOSURE.tsv | e870718f71a246ed6f8e347539a77966ea4e83b31ed5b6f46371d976db9c2834ca |
| CLAIM_TO_PROOF_MAP.md | (repo root) CLAIM_TO_PROOF_MAP.md | 9b1b793b7c786b17a8c726480f0393e28f5ae4f90dadc71961fb141c7d028077 |
| RECONSTRUCTION_FILE_MANIFEST.tsv | (repo root) RECONSTRUCTION_FILE_MANIFEST.tsv | b043247afea39574fc8f4110aec67de5ca46a3e373797e9d8d968d7698f2cda9 |
| RECONSTRUCTION_HASH_VERIFICATION.tsv | (repo root) RECONSTRUCTION_HASH_VERIFICATION.tsv | fd5643ff1c0b4c41a50f17de5064c4e67b206cfae8cfae9eff34dca4afc1e0d2 |
| ORDER_BY_ORDER_RECONSTRUCTION_LOG.md | (repo root) ORDER_BY_ORDER_RECONSTRUCTION_LOG.md | 963397d68411c5d60ef9fa44dba89345fffc5f7e7e929253cd9567da6cd7b3bc |
| BUILD_AND_TEST_REPRODUCTION_REPORT.md | (repo root) BUILD_AND_TEST_REPRODUCTION_REPORT.md | db882dae968efbedccc770bfb7c71a1c4fcc1240314f9938f3583b9321cfa1ba |
| UNRESOLVED_ARCHIVAL_GAPS.md | (repo root) UNRESOLVED_ARCHIVAL_GAPS.md | 0c84b696f39df9c9bf879cfad350846fe2e87ed9ddb136ad01f645915129aa51 |
| NEXT_RESEARCH_ACTION.md | (repo root) NEXT_RESEARCH_ACTION.md | 0b0e32b50f713cd59565d81989d3c8ac5dafec237a51c8583129f876c7f25079 |

SHA-256 values above are recorded in
`SUPPLEMENTAL_MANIFEST_SHA256.txt` (this directory), which is the authoritative
machine-readable list — the table here is a human-readable index of it.

### order-6.7b-verification/ — from `1d267e40192994c4ab2a1b251e95bb52e6c8530f`

| File | Source path in 1d267e4 | Classification |
|---|---|---|
| COLD_START_DISCREPANCY_REGISTER.md | research/COLD_START_DISCREPANCY_REGISTER.md | copied byte-for-byte |
| ARCHIVE_FILE_CLOSURE_REPORT.md | research/ARCHIVE_FILE_CLOSURE_REPORT.md | copied byte-for-byte |
| MANIFEST_ERRATA.md | research/MANIFEST_ERRATA.md | copied byte-for-byte |
| ORDER_COUNT_RECONCILIATION.md | research/ORDER_COUNT_RECONCILIATION.md | copied byte-for-byte |
| ORDER_6_7B_COMPLETION_REPORT.md | research/ORDER_6_7B_COMPLETION_REPORT.md | copied byte-for-byte |
| ORDER_2_3_INTERPRETATION_ERRATA.md | research/ORDER_2_3_INTERPRETATION_ERRATA.md | copied byte-for-byte |

SHA-256 values: see `SUPPLEMENTAL_MANIFEST_SHA256.txt`.

## Newly authored consolidation metadata

| File | Classification |
|---|---|
| `research/INDEPENDENT_AUDITS/cold-start-order-6.7b/PROVENANCE.md` (this file) | newly authored as consolidation metadata |
| `research/INDEPENDENT_AUDITS/cold-start-order-6.7b/SESSION_COMPARISON.md` | newly authored as consolidation metadata |
| `research/INDEPENDENT_AUDITS/cold-start-order-6.7b/SUPPLEMENTAL_MANIFEST_SHA256.txt` | newly authored (mechanical hashes of the 16 copied files) |
| `research/ORDER_6_7C_COMPLETION_REPORT.md` | newly authored as consolidation metadata |

## What was NOT touched

- Root-level reports published by the older session on this branch
  (`research/ORDER_6_7B_COMPLETION_REPORT.md`,
  `research/COLD_START_DISCREPANCY_REGISTER.md`,
  `research/ARCHIVE_FILE_CLOSURE_REPORT.md`,
  `research/MANIFEST_ERRATA.md`,
  `research/ORDER_COUNT_RECONCILIATION.md`,
  `research/ORDER_2_3_INTERPRETATION_ERRATA.md`,
  `research/ORDER_6_7B_FULL_MANIFEST_RECONCILIATION.tsv`) — preserved exactly as published at `17654ed`.
- Historical manifests (`research/RESEARCH_FREEZE_COMPLETE_SHA256.txt`,
  `research/RESEARCH_FREEZE_ORDER_6_SHA256.txt`, forensic manifests) — not rewritten.
- Canonical freeze branch `research-freeze/order-6`, freeze tag,
  completion tag, B1, Stockfish assets, candidate snapshots, historical source
  snapshots, frozen experimental results — unchanged.

## Session differences

Documented in `SESSION_COMPARISON.md`. Where the two sessions' reports differ
(order-count framing; Order 2.3 errata sourcing; StockfishAdapter record
framing), both versions are preserved and the reason for each discrepancy is
recorded. Neither report was silently preferred.
