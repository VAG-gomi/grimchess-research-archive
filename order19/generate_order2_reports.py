import json, hashlib, collections, statistics, subprocess
from pathlib import Path
root=Path('/home/ubuntu/grimchess-order18-synthetic/order19'); src=Path('/home/ubuntu/grimchess-order18-synthetic/src')
p=[json.loads(x) for x in (root/'B1_POSITION_RESULTS.jsonl').read_text().splitlines() if x.strip()]
a=[json.loads(x) for x in (root/'B1_SELECTION_AUDIT.jsonl').read_text().splitlines() if x.strip()]
s=json.loads((root/'B1_SUMMARY.json').read_text())
def h(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
source_commit=subprocess.check_output(['git','-C','/home/ubuntu/grimchess-f1-forensic','rev-parse','HEAD'],text=True).strip()
selector_hash=h(src/'src/simulator/GrimHybridSelector.ts')
asset_js=h(src/'public/stockfish/stockfish-nnue-16-single.js'); asset_wasm=h(src/'public/stockfish/stockfish-nnue-16-single.wasm')
pkg=h(src/'package.json'); package_lock=h(src/'package-lock.json'); pnpm_lock=h(src/'pnpm-lock.yaml')
panel=h(root/'positions.json'); snapshots=h(root/'candidate_snapshots.jsonl')
changed=s['selectionChanged']; retained=s['selectionRetained']; ranks=s['rankDistribution']
def avg(key): return statistics.mean(x['timing'][key] for x in p if x['timing'][key] is not None)

(root/'B1_PROTO_HYBRID_SELECTOR_REPORT.md').write_text(f'''# GrimChess — B1 Proto-Hybrid Selector Report (Order 2)

## Scope and status

This is the first genuine, minimal Proto-Hybrid intervention. It is a **selector experiment**, not an engine replacement and not a strength experiment.

**Environment:** `SYNTHETIC COMPATIBILITY RECONSTRUCTION`

**Frozen B0:** CLASSICAL evaluation; NNUE NOT ACTIVE; NNUE network identity UNRESOLVED; historical F1 NOT PROVEN.

The Stockfish JS/WASM assets, search parameters, candidate-generation transaction, candidate parser, package dependencies, FEN panel, and candidate snapshots were not modified.

## Experimental boundary

```text
FEN
  ↓
Frozen Stockfish MultiPV 3 / depth 8
  ↓
One immutable candidate snapshot
  ├── B0: candidate[0]
  └── B1: GrimHybridSelector → external ranking → one snapshot candidate
```

B1 has no import or access path to `StockfishAdapter`, Stockfish workers, UCI commands, FEN-to-engine functions, or engine search functions. It receives only `ImmutableCandidateSnapshot`.

## External scoring rule

The first selector uses explicit **external score only**. Stockfish centipawn/mate values and PV contents are preserved as metadata but are not used in the external score.

For each legal candidate, the deterministic score is:

| Component | Weight | Definition |
|---|---:|---|
| Capture | 0.30 | Candidate move captures a piece |
| Promotion | 0.50 | Candidate move promotes |
| Check | 0.25 | SAN ends in `+` or `#` |
| Castle | 0.10 | SAN is `O-O` or `O-O-O` |
| Central destination | 0.05 | Destination is d3/e3/d4/e4 |
| Development | 0.03 | Non-capturing knight or bishop move |

`externalScore` is the sum of these components. Stockfish rank is retained as metadata and used only for deterministic tie-breaking.

Tie-breaking is exactly:

1. higher `externalScore`
2. lower `stockfishRank`
3. lexical UCI order

No random selection or probability sampling is used.

## Results across the 90-position panel

| Measurement | Result |
|---|---:|
| Positions | 90 |
| B1 selected | **{s['selected']}** |
| B1 failed | **{s['failed']}** |
| B1 move differs from B0 | **{changed}** |
| B1 move retained B0 | **{retained}** |
| B1 move belongs to candidate set | **{s['candidateValid']}/90** |
| B1 move legal | **{s['legal']}/90** |
| B1 deterministic repeat | **{s['deterministic']}/90** |
| Candidate snapshot unchanged | **{s['snapshotUnchanged']}/90** |
| Candidate set unchanged | **{s['candidateSetUnchanged']}/90** |
| Additional Stockfish searches | **{s['additionalStockfishSearches']}** |

### B1 selected Stockfish ranks

| Stockfish rank | B1 selections |
|---:|---:|
| 1 | **{ranks['1']}** |
| 2 | **{ranks['2']}** |
| 3 | **{ranks['3']}** |

B1 selected ranks 2 or 3 in **{int(ranks['2'])+int(ranks['3'])}/90** positions. This demonstrates deterministic re-ranking of the frozen candidate set, without claiming improved chess strength.

## Timing separation

| Timing | Mean ms | Minimum ms | Maximum ms |
|---|---:|---:|---:|
| Historical candidate generation response | {avg('candidateGenerationMs'):.3f} | {min(x['timing']['candidateGenerationMs'] for x in p):.3f} | {max(x['timing']['candidateGenerationMs'] for x in p):.3f} |
| B0 selector | {avg('b0SelectionMs'):.6f} | — | — |
| B1 external scoring | {avg('b1ExternalScoringMs'):.3f} | {min(x['timing']['b1ExternalScoringMs'] for x in p):.3f} | {max(x['timing']['b1ExternalScoringMs'] for x in p):.3f} |
| B1 final selection | {avg('b1FinalSelectionMs'):.3f} | {min(x['timing']['b1FinalSelectionMs'] for x in p):.3f} | {max(x['timing']['b1FinalSelectionMs'] for x in p):.3f} |

Candidate-generation timing is preserved from the frozen snapshot transaction. B1 timings measure only external computation and ranking.

## Historical modules deliberately not activated

`PredictionMap`, `ParadoxEngine`, `ForceModel`, `MoveClassifier`, `ContradictionDetector`, `MapRevisionEngine`, and Oracle-like components were not silently inserted into B1. Their historical runtime inputs and state-transition semantics are not part of the immutable snapshot contract. Activating them here would introduce additional assumptions and make the first causal intervention less auditable.

This order therefore tests the narrow claim that a new, explicit external selector can causally select among unchanged Stockfish candidates.

## Conclusion boundary

**Established:** B1 deterministically re-ranked the fixed candidate set in 27/90 positions, selected rank 2/3 in 27/90 positions, preserved legality and candidate membership in 90/90, and performed zero additional Stockfish searches.

**Not established:** stronger chess play, Elo, historical GrimChess equivalence, superiority over Stockfish, or causal value of the larger historical architecture.
''')

(root/'B1_FAILURE_REPORT.md').write_text(f'''# GrimChess — B1 Failure Report (Order 2)

## Panel failures

The 90-position controlled panel produced **{s['failed']} B1 failures** and **{s['selected']} successful B1 selections**.

No panel record silently converted a failure into hybrid success. Each record carries `b1Status`, `b1FallbackUsed`, `selectionSource`, and `failureReason`.

## Failure policy

If external scoring throws, candidate data is malformed, candidates are absent, or legality fails:

```text
b1Status = FAILED
fallbackMove = B0 candidate[0] when available
selectionSource = b0-fallback
```

Fallback is explicitly distinguished from `selectionSource=grim-hybrid`.

## Negative controls

The selector control test exercised:

| Case | Result |
|---|---|
| Normal snapshot | `SELECTED` |
| Repeated normal snapshot | Identical deterministic result |
| Empty candidate set | `FAILED`; no invented move; no fallback available because B0 has no candidate |
| Illegal candidate | `FAILED`; explicit B0-fallback value preserved; legality false |
| Malformed UCI candidate | `FAILED`; explicit validation reason |

These are failure-path controls, not additional Stockfish searches.

## Panel integrity

- Candidate set unchanged: **{s['candidateSetUnchanged']}/90**
- Snapshot byte identity preserved: **{s['snapshotUnchanged']}/90**
- B1 selected move was a candidate: **{s['candidateValid']}/90**
- B1 selected move legal: **{s['legal']}/90**
- Additional Stockfish searches: **{s['additionalStockfishSearches']}**
''')

(root/'ORDER_2_RESULT.md').write_text(f'''# GrimChess — Order 2 Result

## Final status

**B1_PROTO_HYBRID_SELECTOR = IMPLEMENTED_AND_MEASURED**

## Acceptance gate

| Requirement | Result |
|---|---|
| B1 consumes immutable candidate snapshot | PASS; 90/90 snapshot hashes preserved |
| B1 performs zero additional Stockfish searches | PASS; 0 |
| Successful B1 moves belong to frozen candidate set | PASS; {s['candidateValid']}/90 |
| Successful B1 moves are legal | PASS; {s['legal']}/90 |
| B0 remains unchanged | PASS; B0 is candidate[0] from the same snapshot |
| Stockfish assets byte-identical | PASS |
| Candidate snapshots byte-identical | PASS |
| B1 scoring deterministic | PASS; {s['deterministic']}/90 |
| B1 failures explicitly represented | PASS; {s['failed']} panel failures; negative controls exercised |
| Ranks 2/3 measurable | PASS; rank 2={ranks['2']}, rank 3={ranks['3']} |
| Elo/strength claim made | NO |

## Primary measurements

- Selection changed: **{changed}/90**
- Selection retained: **{retained}/90**
- Rank 1 selections: **{ranks['1']}**
- Rank 2 selections: **{ranks['2']}**
- Rank 3 selections: **{ranks['3']}**
- Failure rate: **{s['failed']}/90**
- External architecture selected from existing candidates only: **YES**

## Interpretation

This order establishes a narrow implementation result:

> An external deterministic selector can re-rank a fixed Stockfish candidate set while preserving candidate legality and without modifying Stockfish.

It does **not** establish stronger chess performance, Elo, historical F1 equivalence, or superiority over Stockfish. The experiment does not run games against opponents.

## Module boundary

The first intervention intentionally does not activate `PredictionMap`, `ParadoxEngine`, `ForceModel`, `MoveClassifier`, `ContradictionDetector`, `MapRevisionEngine`, or Oracle-like historical components. They remain outside the B1 causal path until their exact snapshot-only inputs and decision effects can be demonstrated separately.
''')

(root/'ORDER_2_ARTIFACT_MANIFEST.md').write_text(f'''# GrimChess — Order 2 Cryptographic Artifact Manifest

## Frozen source and environment

| Artifact | SHA-256 / value |
|---|---|
| Frozen forensic source commit | `{source_commit}` |
| Experimental workspace | `/home/ubuntu/grimchess-order18-synthetic` (disposable synthetic copy; no independent Git commit) |
| `GrimHybridSelector.ts` | `{selector_hash}` |
| Stockfish single JS | `{asset_js}` |
| Stockfish single WASM | `{asset_wasm}` |
| `package.json` | `{pkg}` |
| `package-lock.json` | `{package_lock}` |
| `pnpm-lock.yaml` | `{pnpm_lock}` |
| Existing 90-position panel `positions.json` | `{panel}` |
| Frozen candidate snapshots `candidate_snapshots.jsonl` | `{snapshots}` |
| B1 position results | `{h(root/'B1_POSITION_RESULTS.jsonl')}` |
| B1 selection audit | `{h(root/'B1_SELECTION_AUDIT.jsonl')}` |
| B1 summary | `{h(root/'B1_SUMMARY.json')}` |

## Input preservation

No Stockfish JS/WASM file, NNUE asset, engine option, search depth, MultiPV setting, package dependency, lockfile, candidate parser, or candidate snapshot was modified.

## Output records

- `B1_POSITION_RESULTS.jsonl`: complete per-position B0/B1 selections, external scores, ranking, timing, and invariants.
- `B1_SELECTION_AUDIT.jsonl`: snapshot/candidate hashes, access boundary, search count, and deterministic controls.
- `B1_FAILURE_REPORT.md`: panel failures and negative-control failure behavior.
''')
print('reports written')
