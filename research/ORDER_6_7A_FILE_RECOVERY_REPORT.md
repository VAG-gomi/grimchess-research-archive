# Order 6.7A File Recovery Report

## Scope

Archival recovery only. No experiment was run; Order 7 was not executed; B1, Stockfish, candidate snapshots, historical repositories, canonical branch, and existing tags were not modified.

## Initial state

- Original workspace: `/home/ubuntu/grimchess-order18-synthetic`
- Canonical remote branch checked: `origin/research-freeze/order-6`
- Canonical branch at inspection: `77291452a6df18f39bb2ce14add1d0fd75fc2d2d`
- Freeze tag at inspection: `34b4b7cc7b6e004b277433265426abdc716fde75`
- Completion tag at inspection: `3328f0cd6fec8405ac4f9d16e2611df343e6ad7a`
- Original completion-manifest entries: **761**
- Entries present in remote tree: **664**
- Missing remote entries: **97**
- Missing Android entries: **83**
- Missing distribution entries: **14**

The local original workspace contained exact copies of all 97 missing entries.

## Recovery

- Recovery source: original workspace paths under `/home/ubuntu/grimchess-order18-synthetic/src/`
- Recovered exact files: **97**
- Recovered from other preserved copies: **0**
- Remaining missing/unavailable: **0**
- Recovery branch: `archive-correction/order-6.7a-file-recovery`
- Recovery commit: `14be8e8bc31d59143b9050cfc27b48cc289df6c6`
- Follow-up metadata commit: records this report and publication verification.

Every recovered file was copied byte-for-byte and checked against the expected SHA-256 from the unchanged original completion manifest.

## Verification boundary

This recovery resolves the remote-tree materialisation gap only. It does not alter the original completion manifest, repair unrelated historical hash records, regenerate distribution files, rebuild Android, or claim that unavailable Manus internal records were recovered.
