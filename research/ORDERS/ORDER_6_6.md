MANUS ORDER 6.6

Complete Research Materialisation and GitHub Preservation

STATUS

FINAL ARCHIVAL ORDER.

NO EXPERIMENT.

NO ORDER 7.

NO PREDICTIONMAP CONSTRUCTION.

NO B1 MODIFICATION.

NO STOCKFISH MODIFICATION.

The purpose of this order is to transform the current local freeze from a report archive into a reproducible source-and-evidence archive and publish that archive to GitHub.

---

1. Problem being corrected

The previous Order 6.5 created:

- Markdown research summaries
- manifests
- handoff documents
- local Git branch
- local tag
- local commit

However, this is insufficient by itself.

The archive MUST also preserve the actual:

SOURCE CODE
EXPERIMENT CODE
TEST CODE
CONFIGURATION
RAW EVIDENCE
PATCHES
BUILD / TEST OUTPUTS
TRACE FILES
SNAPSHOTS
REPOSITORY PROVENANCE

A hash without its corresponding file is not a reproducible archive.

---

2. Freeze point

The authoritative research stopping point remains:

ORDER 6 RESEARCH FREEZE

Order 7 remains:

NOT EXECUTED

Do not execute any portion of Order 7.

The current local freeze commit is:

34b4b7cc7b6e004b277433265426abdc716fde75

Do not rewrite that commit.

Create the archival completion as a new commit after it.

---

3. Preserve the exact historical repositories

Do NOT modify the authoritative repositories themselves.

Preserve exact source snapshots from:

grimchess-old-forensic
commit:
648d2df1ae1b75323b52ad56906b4ef487307f18

grimchess-f1-forensic
commit:
1d09c9a0efa27c0a61f97cf345ac8c909419d5fa

grimchess-version-examination
commit:
d3cd3d3125bc7264173cc3a4aaa120f495e172

Create immutable archive copies such as:

research/SOURCE_SNAPSHOTS/
├── grimchess-old-forensic/
│   └── 648d2df1ae1b75323b52ad56906b4ef487307f18/
├── grimchess-f1-forensic/
│   └── 1d09c9a0efa27c0a61f97cf345ac8c909419d5fa/
└── grimchess-version-examination/
    └── d3cd3d3125bc7264173cc4a3aaa120f495e172/

The copies must contain the actual source files, not merely hashes.

Prefer "git archive" or another exact commit extraction method.

Do NOT reconstruct source from the reports.

---

4. Preserve the complete synthetic workspace

Archive the actual synthetic workspace:

 /home/ubuntu/grimchess-order18-synthetic

into the GitHub archive.

Preserve:

- source files
- simulator files
- App.tsx
- StockfishAdapter.ts
- GrimHybridSelector.ts
- RuntimeDecisionBoundary.ts
- types
- tests
- test harnesses
- benchmark harnesses
- snapshot-generation tools
- selector analysis tools
- ablation tools
- reference-evaluation tools
- forensic instrumentation
- vendor/tar-compat synthetic dependency
- package.json
- package-lock
- pnpm-lock
- configuration files
- reproducibility scripts
- browser smoke instrumentation
- manifests

Do NOT include disposable dependency installations such as:

node_modules/

unless specifically required for provenance.

Do not replace source files with summaries.

---

5. Preserve experimental variants

Preserve actual implementation files for:

B1-FROZEN-001

B1-ABL-CAPTURE-001
B1-ABL-PROMOTION-001
B1-ABL-CHECK-001
B1-ABL-CASTLE-001
B1-ABL-CENTRAL-001
B1-ABL-DEVELOPMENT-001

For each variant archive:

source
identifier
SHA-256
parent variant
exact changed component
source location

The original B1 source must remain byte-identical.

---

6. Preserve source modifications as patches

The archive MUST contain machine-applicable diffs showing how the synthetic system differs from its frozen source baseline.

At minimum create:

research/PATCHES/
├── synthetic-vs-source/
│   └── synthetic-workspace.patch
├── order-2-selector.patch
├── order-2-1-runtime-boundary.patch
├── order-2-2-path-audit.patch
├── order-2-3-live-path.patch
├── order-3-characterisation.patch
├── order-4-reference.patch
├── order-4-1-score-reference.patch
└── order-5-ablation.patch

If exact per-order patches cannot be reconstructed, do NOT invent them.

Instead create:

ORDER_PATCH_AVAILABILITY.md

identifying which exact patches exist and which historical intermediate states are unavailable.

At minimum provide one machine-applicable complete:

source baseline
      ↓
current frozen synthetic source

patch.

---

7. Preserve raw experimental evidence

Do not archive only summary Markdown.

Preserve the actual machine-readable evidence files.

At minimum:

candidate snapshots
B0 position results
B1 position results
B1 selection audit
decision traces
runtime results
smoke traces
failure reports
Order 3 position results
Order 4 raw reference runs
Order 4 reference results
Order 4.1 raw reference score runs
Order 4.1 score results
Order 5 ablation results run 1
Order 5 ablation results run 2
Order 5 reference runs
Order 5 reference results
Order 6 dependency matrix
Order 6 causal status
Order 6 call graph

Preserve raw JSONL/JSON files exactly.

Do not convert raw JSONL into Markdown and discard the original.

---

8. Preserve browser and runtime proof

Archive the actual runtime proof for:

Order 2.3 browser smoke

including:

- exported browser trace
- event sequence
- selected move
- applied move
- after-FEN
- search count
- selection source
- B1 status
- snapshot identity
- relevant runtime logs

The archive must clearly distinguish:

DIRECT BROWSER EVIDENCE

from:

FROZEN-SNAPSHOT REPLAY

Do not present replay as browser execution.

---

9. Preserve build and test evidence

Archive actual outputs/logs for:

npm test
npm run build
npm run sync

and any relevant reproducibility commands.

Also preserve:

Android build blocked by missing Android SDK

if that evidence exists.

A blocked build must remain labelled blocked.

Do not convert it into a successful build.

---

10. Preserve environment evidence

Archive:

Node version
npm version
pnpm version
Java version
Gradle version
Android tooling
Capacitor version
TypeScript version
Vite version
React version
chess.js version

Also preserve the synthetic dependency-recovery information for:

vendor/tar-compat

including:

- source
- package manifest
- hashes
- why it exists
- which historical dependency could not be recovered

Explicitly state:

synthetic compatibility dependency
≠
historical dependency provenance

---

11. Preserve Stockfish assets as actual files

The archive must contain the exact Stockfish files represented by the recorded hashes:

stockfish-nnue-16-single.js
stockfish-nnue-16-single.wasm

with:

JS:
e2958bb89fc6ee0faedde87284bbb7e14da2ab224f06ca1bd82e62eaca87d00b

WASM:
a7acf7f20cb81d755b39b3dd42a4bdfd6e8c8d3d203d9fbdc525e40e1f68df08

Do not merely record these hashes.

The actual files must be preserved.

---

12. Preserve package and lock files

Archive the exact:

package.json
package-lock.json
pnpm-lock.yaml

with their recorded hashes.

Do not regenerate them merely for archival purposes.

---

13. Preserve the experimental panel

Archive the actual:

positions.json
RUNTIME_ELIGIBLE_PANEL.jsonl
candidate_snapshots.jsonl

and all cryptographic manifests.

The 90-position panel and 75-position derived eligible panel must both remain.

Do not replace the 90-position panel with the 75-position panel.

---

14. Preserve exact order instructions

The archive must contain the actual instructions used for:

Order 0
Order 1
Order 1.5
Order 1.7
Order 1.8
Order 1.9
Order 1.9.1
Order 1.9.2
Order 2
Order 2.1
Order 2.2
Order 2.3
Order 3
Order 4
Order 4.1
Order 5
Order 6
Order 6.5
Order 6.6
Order 7 NOT EXECUTED

If the exact historical text of an order is unavailable as an exportable file:

DO NOT fabricate a claim that it is verbatim.

Create:

ORDER_TEXT_PROVENANCE.md

with:

VERBATIM
RECONSTRUCTED FROM EVIDENCE
SUMMARY ONLY
UNAVAILABLE

for each order.

The existing reports may be used to reconstruct context, but must not be falsely labelled as verbatim historical instructions.

---

15. Create a proof-to-source map

Create:

research/PROOF_MAP.md

For each major result state:

order
source code
runtime artifact
raw evidence
hash
verification method

Example:

"B1 selected 24/75 different from HYBRID_B0"

→ Order 3
→ GrimHybridSelector source
→ ORDER_3_POSITION_RESULTS.jsonl
→ B1 hash
→ immutable snapshot hash
→ determinism report

The purpose is to let a new Manus session move from:

↓
evidence
↓
source
↓
implementation

without relying on conversational memory.

---

16. Create SOURCE_OF_TRUTH.md

State the authority hierarchy explicitly:

1. Actual source files and repository commits
2. Raw machine-readable experimental evidence
3. Cryptographic manifests
4. Build/test/runtime records
5. Analytical reports
6. Research summaries
7. Conversation memory

Conversation memory MUST NOT outrank source or raw evidence.

---

17. Create REPRODUCE_FROM_ZERO.md

A new Manus instance should be able to follow a concrete procedure:

1. Clone archive
2. Read SESSION_HANDOFF.md
3. Read MASTER_RESEARCH_STATE.md
4. Identify frozen source commit
5. Extract synthetic source
6. install declared dependencies
7. restore synthetic tar-compat if required
8. run tests
9. run build
10. inspect candidate snapshots
11. inspect B1 source
12. inspect Order 2–5 evidence
13. reproduce selector-only measurements where appropriate
14. verify hashes
15. DO NOT regenerate frozen evidence unless an explicit reproduction experiment is requested

Clearly distinguish:



from:



and:



---

18. GitHub repository

The archive must be published to GitHub.

Preferred dedicated repository:

VAG-gomi/grimchess-research-archive

If this repository does not yet exist and Manus has permission to create it, create it.

Do NOT modify:

VAG-gomi/grimchess-old-forensic
VAG-gomi/grimchess-f1-forensic
VAG-gomi/grimchess-version-examination

unless explicitly necessary for an independently documented reason.

The dedicated research archive should reference those repositories instead of mutating them.

---

19. GitHub structure

The GitHub repository should contain:

README.md

research/
SOURCE_SNAPSHOTS/
SYNTHETIC_WORKSPACE/
RAW_EVIDENCE/
PATCHES/
ORDERS/
PROVENANCE/
MANIFESTS/
BUILD_LOGS/
RUNTIME_PROOF/
VARIANTS/

Use the exact files already available.

Do not create decorative documentation instead of actual evidence.

---

20. GitHub README

The root README MUST immediately tell a new Manus session:

This is a frozen GrimChess Proto-Hybrid research archive.

Freeze point:
Order 6

Order 7:
NOT EXECUTED

The archive contains:
source
synthetic implementation
raw evidence
experimental variants
patches
runtime traces
build records
cryptographic manifests
research handoff

Then link to:

MASTER_RESEARCH_STATE.md
SESSION_HANDOFF.md
SOURCE_OF_TRUTH.md
PROOF_MAP.md
REPRODUCE_FROM_ZERO.md
EXPERIMENT_REGISTRY.md
CLAIM_BOUNDARY.md
UNRESOLVED_QUESTIONS.md

---

21. New Manus bootstrap must use GitHub

Update:

NEW_MANUS_SESSION_BOOTSTRAP.md

so it begins with the GitHub repository as the canonical entry point.

A new Manus session must be instructed to:

clone the archive
read the bootstrap
read the master state
read the evidence ledger
verify the freeze manifest
inspect source snapshots
only then interact with the user about the next experiment

It must explicitly state:

Order 7 has NOT been executed.
Do not infer that it has.

---

22. Cryptographic completeness

Create:

RESEARCH_FREEZE_COMPLETE_SHA256.txt

This manifest must hash:

- source snapshots
- synthetic source
- B1
- ablation variants
- raw evidence
- panels
- Stockfish assets
- lockfiles
- order files
- build logs
- runtime traces
- reports
- manifests

The manifest itself must also be hashed in a parent manifest.

---

23. File inventory

Create:

COMPLETE_FILE_INVENTORY.tsv

with columns:

path
file_type
order
role
source_commit
experimental_identifier
sha256
frozen
reproducible
historical_or_synthetic

This file must include actual files, not merely logical references.

---

24. Search for missing source/evidence

Before committing, recursively inspect the workspace and previous available directories for files referenced by reports but absent from the archive.

Specifically search for:

.ts
.tsx
.js
.json
.jsonl
.md
.patch
.log
.txt
.html

and relevant build/test outputs.

For every report-referenced artifact that cannot be found, add:

MISSING_FROM_ARCHIVE

to the archival limitation record.

Do not silently omit it.

---

25. Hash verification

Recalculate hashes only as a verification of the materialised files.

For each previously recorded hash:

expected hash
actual hash
status

All protected files must return:

MATCH

If a previously recorded hash cannot be reproduced from an available file:

UNRESOLVED

Do not overwrite the historical value.

---

26. Git integrity

After materialisation:

git status
git diff --check
git diff
git ls-files
git log --oneline
git tag
git remote -v

Verify:

working tree clean

after committing.

Do not rewrite the historical freeze commit.

---

27. Push to GitHub

This step is mandatory.

Push:

research-freeze/order-6

and the corresponding tag:

grimchess-research-freeze-order-6

to the GitHub archive repository.

Then create a new completion tag:

grimchess-research-archive-order-6-complete

Push that tag too.

If GitHub authentication or repository creation is unavailable:

DO NOT claim the archive has been published.

Report:

GITHUB_PUSH_BLOCKED

and preserve the exact local repository state.

---

28. Remote verification

After pushing, independently verify:

remote branch exists
remote tag exists
remote commit exists
working-tree commit SHA matches local

Record the GitHub repository URL and exact commit/tag in:

research/RESEARCH_FREEZE_GITHUB_RECORD.md

This file must include:

repository
branch
freeze commit
completion commit
freeze tag
completion tag
publication status
verification date

---

29. No false archival claims

Do NOT claim:

"all Manus internals preserved"

unless the exact records exist.

Use precise language:

SOURCE PRESERVED
RAW EVIDENCE PRESERVED
REPORT PRESERVED
COMMAND LOG PRESERVED
MANUS INTERNAL TRANSCRIPT UNAVAILABLE

The archive must explicitly distinguish missing internal Manus records from preserved repository evidence.

---

30. Final report

Create:

RESEARCH_ARCHIVE_COMPLETION_REPORT.md

It must answer:

1. What actual source files are preserved?
2. What raw evidence is preserved?
3. What experimental variants are preserved?
4. What exact historical commits are preserved?
5. What synthetic changes are preserved?
6. Which proof artifacts are reproducible?
7. Which records remain unavailable?
8. Where is the GitHub archive?
9. What is the canonical freeze commit?
10. What is the next unexecuted experiment?

---

31. Final freeze state

The final canonical state must read:

RESEARCH FREEZE:
ORDER 6

LAST EXECUTED:
ORDER 6

NEXT PROPOSED:
ORDER 7 — PredictionMap Causal Selector Construction

ORDER 7 STATUS:
NOT EXECUTED

---

32. HARD STOP

After GitHub publication and verification:

STOP.

Do not:

- execute Order 7
- inspect PredictionMap for new implementation purposes beyond archival verification
- modify B1
- create new selector versions
- generate new candidates
- run Stockfish experiments
- run reference experiments
- tune weights
- activate historical GrimChess modules

The research session is frozen.

---

33. Final success condition

This order is successful only when a completely new Manus session can:

clone GitHub
      ↓
read bootstrap
      ↓
read master state
      ↓
inspect exact source
      ↓
inspect raw evidence
      ↓
verify hashes
      ↓
understand every completed experimental boundary
      ↓
identify unresolved questions
      ↓
identify Order 7 as NOT EXECUTED

without requiring the previous Manus conversation as an essential source of truth.

That is the archival objective.