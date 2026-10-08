# ORDER 4.1 Stability Report

- Raw evaluations: 300; expected 300.
- B0 score stability: 75/75.
- B1 score stability: 75/75.
- B0 bestmove/search-result stability: 75/75.
- B1 bestmove/search-result stability: 75/75.
- All runs reported `searchmovesSupported=true` and observed depth 16.
- Any disagreement would remain visible in the per-run `B0Runs` and `B1Runs` arrays; no disagreements were observed.

Mate scores were retained as `scoreType=MATE` with explicit `mateDistance` in the normalized results; the raw worker field `scoreValue` is preserved unchanged in the raw JSONL. No arbitrary CP conversion was performed.
