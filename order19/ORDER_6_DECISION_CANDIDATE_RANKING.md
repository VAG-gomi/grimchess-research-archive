# ORDER 6 — Decision-Candidate Ranking

This ranking means **BEST CANDIDATE FOR NEXT CAUSAL EXPERIMENT** only. It does not mean strongest engine module, smartest module, or best chess mechanism. No ranked candidate is automatically implemented.

## 1. PredictionMap — strongest next candidate

**Why:** It is the only audited module whose documented input includes the existing candidate set and whose output is candidate-level (`uci`, `probability`, `expectedEvalCp`). Its `predict()` path can be isolated over a frozen snapshot without requiring an observed post-move outcome.

**Limitations:** Historical priors/map state are not fully established; probability semantics are unresolved; source does not select a move. A future experiment would need an explicit, separately identified ranking adapter and a declared state policy.

**Order 6 status:** `PARTIALLY_FEASIBLE`; do not implement here.

## 2. ParadoxEngine `beginPosition()` subset

**Why:** It wraps PredictionMap and preserves prediction identity and candidate context.

**Limitations:** The full engine is not a pre-decision architecture. `observeMove()`, contradiction detection, revision proposals, and validation are outcome-dependent. Only the prediction sub-operation could be isolated without semantic relocation.

**Order 6 status:** `PARTIALLY_FEASIBLE` only as a subset; do not treat the full ParadoxEngine as a selector.

## 3. MoveClassifier

**Why:** It has clear, deterministic scoring/classification logic and could provide a post-hoc candidate score in a new design.

**Limitations:** Its preserved contract classifies the move that was already played using before/after evaluations. It does not score all members of the immutable candidate set and is post-decision by construction.

**Order 6 status:** `NOT_FEASIBLE` for the requested snapshot-only pre-decision role.

## 4. ForceModel

**Why:** State transitions are deterministic and serializable.

**Limitations:** It consumes a MoveClassifier result after the move and tracks sequential history. It is not candidate-dependent and cannot select an existing candidate.

**Order 6 status:** `NOT_FEASIBLE`.

## 5. MapRevisionEngine

**Why:** It is the only audited component that can change future PredictionMap priors.

**Limitations:** It requires a post-decision contradiction and undocumented validation metrics. Its effect is future state update, not immediate candidate selection.

**Order 6 status:** `NOT_FEASIBLE` for a first causal experiment over one frozen snapshot.

## 6. ContradictionDetector

**Why:** Its thresholds and output categories are explicit.

**Limitations:** It requires the observed move and post-move evaluation. It detects surprise; it has no candidate-selection output.

**Order 6 status:** `NOT_FEASIBLE`.

## 7. Oracle

**Why:** Its external boundary is clear.

**Limitations:** It produces narration, depends on post-move context and an external API, and has no move-selection contract.

**Order 6 status:** `NOT_FEASIBLE`.

## Decision

Stop after this ranking. The evidence supports considering a narrowly defined PredictionMap experiment later, but does not authorize or justify implementing it now. Any future construction must first specify the map-state policy, probability interpretation, tie-breaking, and candidate-ranking adapter without claiming those semantics were historical behavior.
