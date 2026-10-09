# Next Research Action

**Date:** 2026-10-09
**Basis:** repository evidence only (no conversation history consulted)

## The next proposed research action

**Order 7 — PredictionMap Causal Selector Construction**

Archive statement (OBSERVED): `research/ORDERS/ORDER_7_NOT_EXECUTED.md` —

> "**STATUS: NOT EXECUTED.** This is the next proposed experiment only. It was not implemented, activated, measured, or wired into the App. Any future selector built around PredictionMap would be **NEW CONSTRUCTION**, not recovered historical GrimChess behavior."

Corroborating sources (OBSERVED):

- `README.md`: "Order 7 — PredictionMap Causal Selector Construction: **NOT EXECUTED**"
- `research/MASTER_RESEARCH_STATE.md`, section "Next experiment": "PredictionMap Causal Selector Construction — NOT EXECUTED. Any future PredictionMap selector would be new construction, not recovered historical GrimChess behaviour."
- `research/RESEARCH_ARCHIVE_COMPLETION_REPORT.md`: "Next proposed: Order 7 — PredictionMap Causal Selector Construction; Order 7 status: **NOT EXECUTED**"
- `research/EXPERIMENT_REGISTRY.md` row `ORDER_7_NOT_EXECUTED`: status `NOT_EXECUTED`; "Requires new authorization after freeze review."
- `research/DECISION_LOG.md`: "Do not execute Order 7 in this session: hard stop." and "Future candidate: PredictionMap, but only as a new, explicitly labelled construction after review."

## Why it follows chronologically

Order 6 was a **feasibility audit** of historical GrimChess modules as candidates for a snapshot-only pre-decision causal selector (OBSERVED: `order19/ORDER_6_HISTORICAL_MODULE_AUDIT.md`, `research/RAW_EVIDENCE/ORDER_6_CAUSAL_STATUS.json`, `ORDER_6_MODULE_DEPENDENCY_MATRIX.json`). Its result (OBSERVED in `research/MASTER_RESEARCH_STATE.md`):

> "Order 6: PredictionMap PARTIALLY_FEASIBLE; all other audited modules NOT_FEASIBLE for a snapshot-only pre-decision selector."

Order 7 is the direct chronological successor: it would **construct** the selector that Order 6 only audited for feasibility. Order 6 deliberately did not activate modules (DECISION_LOG: "Do not activate historical modules: their feasibility audit did not show a complete pre-decision causal contract."). The audit left exactly one candidate module (PredictionMap) partially feasible — so the next action is to attempt a new construction around it, explicitly labelled as new construction rather than recovered historical behaviour.

No other proposed experiment is recorded anywhere in the archive (INFERRED from absence in `EXPERIMENT_REGISTRY.md`, `RESEARCH_TIMELINE.md`, and all order documents).

## Unresolved prerequisites (from `research/UNRESOLVED_QUESTIONS.md`, OBSERVED)

1. **Historical PredictionMap prior-state completeness remains unresolved.** A causal selector needs the prior-state contract the audit found incomplete.
2. **PredictionMap probability semantics are not established as calibrated probabilities.** A selector ranking moves on PredictionMap outputs needs calibrated semantics.
3. **Historical PredictionMap immediate move selection is not demonstrated.** Order 6 established only partial feasibility, not that any historical module ever controlled the immediate move.
4. **The next PredictionMap construction requires explicit state, probability, tie-breaking, and ranking policies.** (UNRESOLVED_QUESTIONS.md item 10) — the construction contract itself is undefined.

## Distinguishing executed from proposed

| Work | Status | Evidence |
|---|---|---|
| Order 6 feasibility audit of PredictionMap | VERIFIED / FROZEN | `order19/ORDER_6_HISTORICAL_MODULE_AUDIT.md`, `RAW_EVIDENCE/ORDER_6_CAUSAL_STATUS.json` |
| Order 7 construction of a PredictionMap causal selector | NOT_EXECUTED | `research/ORDERS/ORDER_7_NOT_EXECUTED.md` + five corroborating sources above |

No source file, commit, patch, or raw-evidence file for a PredictionMap selector exists in the archive (INFERRED from file inventory: `research/SYNTHETIC_WORKSPACE/src/src/simulator/paradox/` and variant dirs contain only the Order 5 ablation variants and Order 2–5 selectors; no PredictionMap implementation found).

## Authorization state

The archive records a hard stop: "Do not execute Order 7 in this session" (DECISION_LOG.md). Any future execution requires new, explicit authorization **after freeze review**, and its result must be labelled **new construction, not recovered historical GrimChess behaviour**. This validation mission executed nothing and modified no frozen artifact.

**Hard stop observed:** no Order 7 work was performed in this reconstruction.
