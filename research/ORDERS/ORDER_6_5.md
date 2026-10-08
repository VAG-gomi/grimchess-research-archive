MANUS ORDER 6.5

Research Freeze, GitHub Archive, and New-Session Bootstrap

STATUS

FREEZE ORDER.

This is NOT an experiment.

This order exists because the current Manus session is approaching its credit limit.

Do not perform Order 7.

Do not perform any new engineering experiment.

Do not activate PredictionMap.

Do not modify B1.

Do not modify Stockfish.

The sole purpose is to make the current research state completely portable to a future Manus session or a new Manus account.

---

1. Freeze point

The research must be frozen immediately after:

Order 6 — Historical GrimChess Module Causal Feasibility Audit

The current canonical experimental state is:

B0 baseline
→ immutable candidate snapshot
→ B1-FROZEN-001
→ live App decision-path integration
→ behavioural characterization
→ depth-16 reference evaluation
→ reference score delta
→ feature ablation
→ historical GrimChess module forensic audit
→ STOP

The next unexecuted experimental concept is:

Order 7 — PredictionMap Causal Selector Construction

Order 7 is NOT authorized in this session.

It must be marked:

NEXT EXPERIMENT — NOT EXECUTED

---

2. Master principle

The repository must become sufficient for a new researcher/agent to answer:

«What was done, why was it done, what was actually established, what remains unresolved, what must not be changed, and what experiment was next?»

A new Manus session must NOT need this conversation to understand the experimental state.

---

3. Create a canonical research archive

Create a top-level archive structure similar to:

research/
├── README.md
├── MASTER_RESEARCH_STATE.md
├── RESEARCH_TIMELINE.md
├── EXPERIMENT_REGISTRY.md
├── EVIDENCE_LEDGER.md
├── CLAIM_BOUNDARY.md
├── UNRESOLVED_QUESTIONS.md
├── DECISION_LOG.md
├── SESSION_HANDOFF.md
├── MANUS_SESSION_ARCHIVE.md
├── PROVENANCE/
│   ├── repository-history.md
│   ├── environment.md
│   └── source-manifest.md
├── ORDERS/
│   ├── ORDER_0.md
│   ├── ORDER_1.md
│   ├── ORDER_1_5.md
│   ├── ORDER_1_8.md
│   ├── ORDER_1_9.md
│   ├── ORDER_1_9_1.md
│   ├── ORDER_1_9_2.md
│   ├── ORDER_2.md
│   ├── ORDER_2_1.md
│   ├── ORDER_2_2.md
│   ├── ORDER_2_3.md
│   ├── ORDER_3.md
│   ├── ORDER_4.md
│   ├── ORDER_4_1.md
│   ├── ORDER_5.md
│   ├── ORDER_6.md
│   └── ORDER_7_NOT_EXECUTED.md
└── ARTIFACT_INDEX.md

Use the existing repository conventions where they are better than this proposed structure.

Do not duplicate large artifacts unnecessarily.

Prefer references to existing canonical files where possible.

---

4. Preserve every experimental order

Create a chronological order registry containing:

Order ID
Objective
Status
Source state
Changes made
Changes forbidden
Key evidence
Key result
Important failures
Artifacts
Hashes
Interpretation boundary
Next dependency

Statuses must distinguish:

EXECUTED
PARTIALLY_EXECUTED
VERIFIED
FROZEN
NOT_EXECUTED

Do not label an order completed if only part of it was executed.

---

5. Preserve the complete experimental chain

The master timeline must reconstruct:

Order 0
Forensic architecture reconstruction

↓
Order 1
Baseline instrumentation

↓
Order 1.5 / 1.7 / 1.8
Synthetic reproducibility recovery

↓
Order 1.9
B0 baseline

↓
Order 1.9.1
Evaluation-mode determination

↓
Order 1.9.2
Immutable candidate snapshot

↓
Order 2
Minimal external selector

↓
Order 2.1
Application-source boundary

↓
Order 2.2
Boundary verification / real-path gap

↓
Order 2.3
LIVE_RUNTIME_PATH_CONFIRMED

↓
Order 3
Behavioural characterization

↓
Order 4
Reference best-move agreement

↓
Order 4.1
Reference score delta

↓
Order 5
Feature ablation

↓
Order 6
Historical GrimChess module audit

↓
CURRENT FREEZE

---

6. Create MASTER_RESEARCH_STATE.md

This must be the primary entry document for a new Manus session.

It must state:

Current research hypothesis

External architectures surrounding a fixed capable substrate may produce measurable behavioural changes without modifying the base model parameters.

This remains a hypothesis.

Current computational demonstration

The GrimChess experiment has demonstrated:

fixed Stockfish substrate
+
immutable candidate boundary
+
external selector
+
actual App decision path
=
causally redirected move selection

Current B1 status

B1-FROZEN-001

SHA-256:

af789a49439ce57be7ef1016992261490f0af306b7c90d2c045aa444c57d9cb0

Current selector result

24/75 = 32.00% changed from HYBRID_B0
51/75 = 68.00% retained B0

Current reference result

Order 4:

B0 reference agreement = 60/75
B1 reference agreement = 49/75

Order 4.1:

changed positions = 24
reference-score gain = 4
reference-score loss = 18
reference-score neutral = 2
CP/CP mean delta = -47.7619

Current ablation result

Capture removal      = 22/75 changed
Check removal        = 11/75
Central removal      = 7/75
Development removal  = 3/75
Promotion removal    = 0/75
Castle removal       = 0/75

Current historical-module result

PredictionMap = PARTIALLY_FEASIBLE
all other audited modules = NOT_FEASIBLE

No historical module has been demonstrated to control the immediate bot move.

---

7. Create CLAIM_BOUNDARY.md

Separate claims into:

VERIFIED

- B1 is external to Stockfish.
- B1 uses immutable candidates.
- B1 performs no additional Stockfish search.
- B1 deterministically changes candidate selection.
- B1 reaches the actual App bot-turn path.
- B1's selected move reaches actual move application.
- Candidate membership and legality were preserved.
- The frozen Stockfish assets were not modified.
- Historical modules were not proven to control the immediate move.

OBSERVED

- 32% B1 intervention rate on the 75-position runtime-eligible panel.
- 65.3% versus 80.0% depth-16 bestmove agreement.
- Negative mean CP delta on changed CP/CP positions.
- Feature-specific ablation effects.

NOT ESTABLISHED

- improved chess strength
- Elo
- superiority over Stockfish
- historical F1 equivalence
- modern-model equivalence
- AGI
- biological equivalence
- dolphin-equivalent intelligence

This file must prevent future sessions from accidentally promoting observations into claims.

---

8. Create UNRESOLVED_QUESTIONS.md

Include at minimum:

1. Historical F1 runtime equivalence remains unproven.
2. Historical NNUE network identity remains unresolved.
3. Historical PredictionMap prior-state completeness remains unresolved.
4. PredictionMap probability semantics are not established as calibrated probabilities.
5. Historical PredictionMap immediate move selection is not demonstrated.
6. Search-state variation was observed previously but its cause remains unresolved.
7. The current B1 heuristic is behaviourally effective but reference-unfavourable.
8. No game-level performance evaluation has yet been performed.
9. No biological mechanism has yet been mapped into the computational system.

Do not turn these into solutions.

---

9. Create EXPERIMENT_REGISTRY.md

Include every experimental identifier.

At minimum:

B0 baseline
B1-FROZEN-001
B1-ABL-CAPTURE-001
B1-ABL-PROMOTION-001
B1-ABL-CHECK-001
B1-ABL-CASTLE-001
B1-ABL-CENTRAL-001
B1-ABL-DEVELOPMENT-001

For every identifier record:

purpose
status
implementation hash
parent experiment
whether it altered Stockfish
whether it altered candidates
whether it altered App wiring
whether reference data fed into it

---

10. Preserve all cryptographic manifests

Collect or reference every existing manifest from Orders 1.8 through 6.

Do not recompute hashes merely to replace existing evidence.

Preserve the historical hash records exactly.

Add a master manifest containing:

file
purpose
order
SHA-256
source/relation
frozen?

Include at least:

- Stockfish JS
- Stockfish WASM
- package.json
- package-lock
- pnpm-lock
- frozen snapshots
- 90-position panel
- runtime-eligible panel
- B1
- B1 ablations
- Order reports
- raw result JSONL
- decision traces
- call graphs
- forensic source commits

---

11. Preserve repository provenance

Record all relevant repository commits already established.

At minimum preserve:

grimchess-f1-forensic
grimchess-old-forensic
grimchess-version-examination

including:

- commit hash
- repository role
- whether historical or synthetic
- whether source is authoritative
- whether repository is analytical only

Explicitly preserve:

synthetic compatibility reconstruction
≠
historical F1 runtime

---

12. Preserve the implementation / evidence distinction

Create a permanent rule:

IMPLEMENTED
does not imply
EXECUTED

EXECUTED
does not imply
CAUSALLY SHOWN

CAUSALLY SHOWN
does not imply
IMPROVED PERFORMANCE

This rule must appear in the archive README.

---

13. Preserve the biological / Proto-Hybrid relationship

The archive must state:

Dolphin / biological intelligence research
        ↓
mechanism investigation
        ↓
possible future abstraction
        ↓
possible future external architecture
        ↓
controlled computational experiment

Do NOT state that dolphin cognition has been implemented in GrimChess.

It has not.

Do not allow future sessions to invent that connection.

---

14. Create SESSION_HANDOFF.md

This is the document a new Manus session should read first.

It must contain:

Current state

FREEZE AFTER ORDER 6

What has already been done

Short chronological summary of Orders 0–6.

What is frozen

All base engine assets, candidate snapshots, B1-FROZEN-001, etc.

What must not be repeated

Do not rerun historical archaeology unnecessarily.

Do not regenerate frozen candidate snapshots.

Do not retune B1.

Do not repeat completed orders unless specifically required for verification.

Next authorized research question

PredictionMap feasibility experiment

but:

NOT YET EXECUTED

Important warning

Any PredictionMap selector would be:

NEW CONSTRUCTION

not recovered historical GrimChess behaviour.

---

15. Preserve Manus work records

Look for any available:

- Manus-generated reports
- task outputs
- command transcripts
- build logs
- test logs
- source inspection notes
- execution records
- patches
- diffs
- generated files
- environment reports

Archive them wherever technically possible.

Do not claim that every internal Manus action has been preserved if no export exists.

Instead create:

MANUS_SESSION_ARCHIVE.md

that states exactly what records were available and what could not be exported.

---

16. Preserve the orders themselves

Each previous order provided to Manus must be archived as a text document.

Do not depend on the original conversation to reconstruct the experimental instructions.

Where an order was revised, preserve the final version actually given to Manus and identify it as such.

---

17. Create a new-session bootstrap message

Create:

NEW_MANUS_SESSION_BOOTSTRAP.md

It must begin conceptually:

«This repository is a frozen research archive. Read MASTER_RESEARCH_STATE.md, SESSION_HANDOFF.md, EXPERIMENT_REGISTRY.md, CLAIM_BOUNDARY.md, UNRESOLVED_QUESTIONS.md, and the relevant order reports before modifying anything.»

Then establish:

Do not assume historical GrimChess modules were causal.
Do not modify frozen evidence.
Do not begin Order 7 automatically.
Ask the repository state, not the previous Manus conversation, what has been established.

The bootstrap should point to the exact files a new Manus instance must read first.

---

18. Create ARTIFACT_INDEX.md

Create a searchable index:

Artifact
Order
Description
Canonical path
SHA-256
Status

Include all important JSONL, JSON, Markdown, TypeScript, JavaScript, manifests, reports and traces.

Do not omit raw evidence simply because a summary report exists.

---

19. Git history requirements

Commit the entire archival freeze as a dedicated commit.

Suggested commit message:

research: freeze after order 6 and archive proto-hybrid state

Tag the freeze if repository policy permits:

grimchess-research-freeze-order-6

Do not rewrite old commits.

Do not squash historical experimental commits.

Do not force-push destructive history.

---

20. Branch protection

Create a clearly named archival branch if practical:

research-freeze/order-6

Keep the main historical branches untouched.

The freeze branch should represent:

all evidence through Order 6
nothing from Order 7

---

21. Working-tree verification

Before final commit:

git status
git diff --check
git diff

Verify there are no accidental modifications to:

- Stockfish assets
- frozen snapshots
- B1-FROZEN-001
- B1 ablations
- historical source
- package locks

Any intentional archival additions should be clearly listed.

---

22. Final cryptographic manifest

Generate:

RESEARCH_FREEZE_ORDER_6_SHA256.txt

It must contain SHA-256 values for all critical archive artifacts.

---

23. Final freeze report

Produce:

RESEARCH_FREEZE_ORDER_6_REPORT.md

with:

Freeze date
Repositories
Commits
Branch/tag
Current research state
Completed orders
Frozen identifiers
Verified claims
Unresolved claims
Next proposed experiment
Explicitly unexecuted work
Archive completeness
Known archival limitations

---

24. HARD STOP

After completing the archive:

STOP.

Do NOT:

- run Order 7
- run a PredictionMap experiment
- modify B1
- create B1-FROZEN-002
- activate historical GrimChess modules
- regenerate candidates
- run new chess-strength experiments

No further computational experiment is authorized in this Manus session.

The session ends at:

ORDER 6 RESEARCH FREEZE

---

25. Final objective

The successful result of this order is not a chess result.

It is:

«A new Manus session can enter the repository cold and reconstruct the exact research state, evidence boundaries, frozen components, unresolved questions, and next experimental decision without depending on the previous Manus session's conversational memory.»

The repository is the canonical research state.

Conversation history is supplemental, not authoritative.