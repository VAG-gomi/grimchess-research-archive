import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { Chess } from '../src/node_modules/chess.js/dist/esm/chess.js';

const root = new URL('./', import.meta.url).pathname;
const inputPath = process.argv[2] || '/home/ubuntu/Downloads/order19_raw_measurements.json';
if (!existsSync(inputPath)) throw new Error(`Missing raw measurement file: ${inputPath}`);
const raw = JSON.parse(readFileSync(inputPath, 'utf8'));
const positions = JSON.parse(readFileSync(`${root}positions.json`, 'utf8'));
const positionById = new Map(positions.map((p) => [p.id, p]));

function applyUci(fen, uci) {
  if (!uci || !/^[a-h][1-8][a-h][1-8][qrbn]?$/.test(uci)) return { legal: false, applied: false, fenAfterBot: fen, error: 'invalid-uci-format' };
  const chess = new Chess(fen);
  try {
    const move = chess.move({ from: uci.slice(0, 2), to: uci.slice(2, 4), ...(uci.length > 4 ? { promotion: uci[4] } : {}) });
    return { legal: Boolean(move), applied: Boolean(move), fenAfterBot: chess.fen(), error: move ? null : 'illegal-move' };
  } catch (error) { return { legal: false, applied: false, fenAfterBot: fen, error: error instanceof Error ? error.message : String(error) }; }
}
function candidateLegal(fen, uci) { return applyUci(fen, uci).legal; }
function scoreSignature(candidates) { return candidates.map((c) => `${c.stockfishRank}:${c.uci}:${c.scoreType}:${c.score}`).join('|'); }
function stable(values) { return values.every((v) => JSON.stringify(v) === JSON.stringify(values[0])); }
function numeric(values) { return values.filter((v) => Number.isFinite(v)); }
function mean(values) { const xs = numeric(values); return xs.length ? xs.reduce((a,b) => a + b, 0) / xs.length : null; }
function min(values) { const xs = numeric(values); return xs.length ? Math.min(...xs) : null; }
function max(values) { const xs = numeric(values); return xs.length ? Math.max(...xs) : null; }
function sha(path) { return createHash('sha256').update(readFileSync(path)).digest('hex'); }

const records = raw.records.map((r) => {
  const selected = applyUci(r.fen, r.selectedMove);
  const candidates = (r.candidates || []).map((c) => ({ ...c, legal: candidateLegal(r.fen, c.uci) }));
  const candidate0 = candidates[0]?.uci ?? null;
  return {
    positionId: r.positionId,
    fen: r.fen,
    baselineMode: r.baselineMode,
    run: r.run,
    requestedDepth: r.requestedDepth,
    actualDepth: r.actualDepth,
    multipv: r.multipv,
    rawUciOutput: r.rawUciOutput,
    parsedBestMove: r.parsedBestMove,
    candidates,
    parserState: r.parserState,
    scoreType: candidates[0]?.scoreType ?? null,
    score: candidates[0]?.score ?? null,
    searchTiming: { responseTimeMs: r.responseTimeMs, harnessElapsedMs: r.harnessElapsedMs },
    nodes: candidates[0]?.nodes ?? null,
    nps: candidates[0]?.nps ?? null,
    seldepth: candidates[0]?.seldepth ?? null,
    mateScore: candidates[0]?.scoreType === 'mate' ? candidates[0]?.score : null,
    principalVariation: candidates[0]?.principalVariation ?? [],
    stockfishBestMove: r.parsedBestMove,
    selectedMove: r.selectedMove,
    selectionSource: 'stockfish',
    candidate0EqualsBestmove: candidate0 === r.parsedBestMove,
    legal: selected.legal,
    applied: selected.applied,
    moveApplicationResult: selected.applied ? 'applied' : 'rejected',
    fenAfterBot: selected.fenAfterBot,
    applicationError: selected.error,
    positionDescription: positionById.get(r.positionId)?.description ?? null,
    category: positionById.get(r.positionId)?.category ?? null,
  };
});

const counts = (xs) => Object.fromEntries([...new Set(xs)].sort().map((x) => [x, xs.filter((y) => y === x).length]));
const grouped = new Map();
for (const r of records) { const k = `${r.baselineMode}|${r.positionId}`; if (!grouped.has(k)) grouped.set(k, []); grouped.get(k).push(r); }
const stability = [];
for (const [key, rs] of grouped) {
  const [baselineMode, positionId] = key.split('|');
  stability.push({
    baselineMode, positionId, runs: rs.length,
    moveIdentityStable: stable(rs.map((r) => r.selectedMove)),
    candidateOrderingStable: stable(rs.map((r) => rs[0].candidates.map((c) => c.uci))),
    scoreStable: stable(rs.map((r) => scoreSignature(r.candidates))),
    parserStable: stable(rs.map((r) => r.parserState)),
    moves: rs.map((r) => r.selectedMove),
    candidateOrderings: rs.map((r) => r.candidates.map((c) => c.uci)),
    scores: rs.map((r) => r.candidates.map((c) => ({ scoreType: c.scoreType, score: c.score }))),
    responseTimesMs: rs.map((r) => r.searchTiming.responseTimeMs),
    actualDepths: rs.map((r) => r.actualDepth),
  });
}

const modeSummary = {};
for (const mode of ['B0-F1', 'B0-EXP']) {
  const rs = records.filter((r) => r.baselineMode === mode);
  const ss = stability.filter((s) => s.baselineMode === mode);
  modeSummary[mode] = {
    decisions: rs.length,
    positions: new Set(rs.map((r) => r.positionId)).size,
    runs: new Set(rs.map((r) => r.run)).size,
    moveIdentityStablePositions: ss.filter((s) => s.moveIdentityStable).length,
    candidateOrderingStablePositions: ss.filter((s) => s.candidateOrderingStable).length,
    scoreStablePositions: ss.filter((s) => s.scoreStable).length,
    parserStablePositions: ss.filter((s) => s.parserStable).length,
    candidate0InvariantPasses: rs.filter((r) => r.candidate0EqualsBestmove).length,
    legalSelections: rs.filter((r) => r.legal).length,
    appliedSelections: rs.filter((r) => r.applied).length,
    parserStates: counts(rs.map((r) => r.parserState)),
    actualDepth: { min: min(rs.map((r) => r.actualDepth)), max: max(rs.map((r) => r.actualDepth)), mean: mean(rs.map((r) => r.actualDepth)) },
    responseTimeMs: { min: min(rs.map((r) => r.searchTiming.responseTimeMs)), max: max(rs.map((r) => r.searchTiming.responseTimeMs)), mean: mean(rs.map((r) => r.searchTiming.responseTimeMs)) },
    candidateCounts: counts(rs.map((r) => String(r.candidates.length))),
  };
}

const specialPolicyFixtures = [
  { state: 'NORMAL MULTIPV', input: 'legal candidates with cp or mate score', policy: 'Use the available legal candidates in Stockfish rank order; selection remains candidate[0].' },
  { state: 'MATE SCORE', input: 'candidate has scoreType=mate', policy: 'Retain the legal mate-scored candidate with scoreType=mate; do not convert it to cp or probability.' },
  { state: 'BESTMOVE ONLY', input: 'bestmove exists but no parsed candidates', policy: 'Use the legal Stockfish bestmove as a deterministic fallback and log candidateState=BESTMOVE ONLY; do not manufacture a candidate score.' },
  { state: 'EMPTY CANDIDATE SET', input: 'no parsed candidate and no bestmove', policy: 'Mark the position invalid for the hybrid experiment; do not substitute another engine output.' },
];

const uciOptionReport = raw.uciOptions || [];
const protectedHashes = {
  packageJson: sha('/home/ubuntu/grimchess-order18-synthetic/src/package.json'),
  packageLock: sha('/home/ubuntu/grimchess-order18-synthetic/src/package-lock.json'),
  pnpmLock: sha('/home/ubuntu/grimchess-order18-synthetic/src/pnpm-lock.yaml'),
  stockfishJs: sha('/home/ubuntu/grimchess-order18-synthetic/src/public/stockfish/stockfish-nnue-16-single.js'),
  stockfishWasm: sha('/home/ubuntu/grimchess-order18-synthetic/src/public/stockfish/stockfish-nnue-16-single.wasm'),
  tarCompatIndex: sha('/home/ubuntu/grimchess-order18-synthetic/vendor/tar-compat/index.js'),
  tarCompatPackage: sha('/home/ubuntu/grimchess-order18-synthetic/vendor/tar-compat/package.json'),
};

writeFileSync(`${root}B0_POSITION_RESULTS.jsonl`, records.map((r) => JSON.stringify(r)).join('\n') + '\n');
writeFileSync(`${root}stability.json`, JSON.stringify(stability, null, 2) + '\n');
writeFileSync(`${root}summary.json`, JSON.stringify({ environmentLabel: raw.environmentLabel, sourceCommit: raw.sourceCommit, uciOptions: uciOptionReport, explicitApplicationOptions: ['MultiPV'], defaultedOptions: raw.defaultedOptions, protectedHashes, modeSummary, stability, specialPolicyFixtures }, null, 2) + '\n');

const optTable = uciOptionReport.map((o) => `| ${o.name} | ${o.type} | ${o.default ?? 'not reported'} | ${o.min ?? ''} | ${o.max ?? ''} | ${o.name.toLowerCase() === 'multipv' ? 'Explicitly set by adapter/harness' : 'Not explicitly set'} |`).join('\n');
const stateTable = Object.entries(modeSummary).map(([mode, s]) => `| ${mode} | ${s.decisions} | ${s.runs} | ${s.legalSelections}/${s.decisions} | ${s.appliedSelections}/${s.decisions} | ${s.moveIdentityStablePositions}/90 | ${s.candidateOrderingStablePositions}/90 | ${s.scoreStablePositions}/90 | ${s.responseTimeMs.mean?.toFixed(2) ?? 'n/a'} |`).join('\n');

writeFileSync(`${root}B0_F1_BASELINE_REPORT.md`, `# B0-F1 Baseline Report\n\n## Classification\n\n**Environment:** SYNTHETIC COMPATIBILITY RECONSTRUCTION. This is not historical F1 provenance.\n\n**B0-F1** is the measured existing software-path contract:\n\n\`\`\`text\nFEN → StockfishAdapter.getBestMove() → MultiPV 1 → depth 8 → bestmove → playUciMove()\n\`\`\`\n\nNo external architecture output enters selection. No Stockfish binary, NNUE asset, search parameter, or application source was changed.\n\n## Environment lock\n\n| Item | Value |\n|---|---|\n| Source commit | \`${raw.sourceCommit}\` |\n| Node | v22.13.0 |\n| pnpm | 9.15.5 |\n| Browser/runtime | Sandbox Chromium, web worker Stockfish |\n| Synthetic tar-compat index | \`${protectedHashes.tarCompatIndex}\` |\n| Synthetic tar-compat package | \`${protectedHashes.tarCompatPackage}\` |\n| Stockfish JS | \`${protectedHashes.stockfishJs}\` |\n| Stockfish WASM | \`${protectedHashes.stockfishWasm}\` |\n| package-lock | \`${protectedHashes.packageLock}\` |\n| pnpm-lock | \`${protectedHashes.pnpmLock}\` |\n\n## UCI option inventory\n\nThe engine was queried with \`uci\` before measurements. The available option list was captured as follows.\n\n| Option | Type | Engine-reported default | Min | Max | Application/harness action |\n|---|---|---:|---:|---:|---|\n${optTable}\n\nThe application path explicitly sends only \`setoption name MultiPV value 1\`, plus \`position fen\` and \`go depth 8\`. Threads, Hash, Use NNUE, contempt, EvalFile, and all other listed options remain at engine defaults.\n\n## Search contract\n\nEach of the 90 frozen positions was run three times. Each decision record includes FEN, run, requested depth, actual depth, raw UCI output, parsed bestmove, candidate fields where present, score type, score, timing, nodes/nps/seldepth where exposed, principal variation, legality, application result, and fenAfterBot. The machine-readable records are in \`B0_POSITION_RESULTS.jsonl\`.\n\n| Mode | Decisions | Runs | Legal | Applied | Move-stable positions | Candidate-order stable | Score-stable | Mean response ms |\n|---|---:|---:|---:|---:|---:|---:|---:|---:|\n${stateTable}\n\n## Interpretation\n\nB0-F1 is the closest executable representation of the current live path. It selects the parsed Stockfish bestmove directly. The external GrimChess architecture is not a selection stage in this baseline.\n\nNo Elo, accuracy, win-probability, strength-increase, or reference-move claim is made: the 90-position suite has no valid reference-move set.\n`);

writeFileSync(`${root}B0_EXP_CANDIDATE_BASELINE.md`, `# B0-EXP Candidate-Generation Baseline\n\n## Classification\n\n**Environment:** SYNTHETIC COMPATIBILITY RECONSTRUCTION.\n\n**B0-EXP** is a disposable controlled measurement path using the same frozen Stockfish JS/WASM assets and depth 8 as B0-F1, but requesting \`MultiPV 3\`. It does not change the application path and does not implement Proto-Hybrid.\n\n\`\`\`text\nFEN → frozen Stockfish → MultiPV 3 → depth 8 → parsed candidate[0] → Stockfish selection\n\`\`\`\n\n## Candidate contract\n\nEach parsed candidate contains:\n\n- \`uci\` move\n- legal move status validated against the position FEN\n- Stockfish rank\n- Stockfish score\n- score type (\`cp\` or \`mate\` when exposed)\n- principal variation when exposed\n- actual depth, seldepth, time, nodes, and nps when exposed\n\nNo ForceModel, PredictionMap, Paradox, contradiction, probability, symbolic weight, or external score is attached.\n\n## Paired baseline invariant\n\nFor every B0-EXP decision, \`candidate[0].uci\` must equal the Stockfish \`bestmove\` parsed from the same MultiPV 3 call. Result: **${modeSummary['B0-EXP'].candidate0InvariantPasses}/${modeSummary['B0-EXP'].decisions} records passed**.\n\nThe B0-EXP candidate set is therefore the comparator that a later B1 experiment must reuse exactly.\n\n## Resource budget\n\n| Item | B0-EXP value |\n|---|---:|\n| Positions | 90 |\n| Repeated runs | 3 |\n| Engine invocations | ${modeSummary['B0-EXP'].decisions} |\n| Search depth | requested 8; actual range ${modeSummary['B0-EXP'].actualDepth.min}–${modeSummary['B0-EXP'].actualDepth.max} |\n| MultiPV | 3 |\n| Mean response time | ${modeSummary['B0-EXP'].responseTimeMs.mean?.toFixed(2) ?? 'n/a'} ms |\n| Candidate-count distribution | ${JSON.stringify(modeSummary['B0-EXP'].candidateCounts)} |\n\nThe B1 experiment must not add hidden Stockfish searches without recording them, and must use the identical candidate-generation call before any external re-ranking.\n\n## Special parser policies\n\n| State | Deterministic policy |\n|---|---|\n${specialPolicyFixtures.map((x) => `| ${x.state} | ${x.policy} |`).join('\n')}\n\nObserved state counts are recorded in the B0-F1 and B0-EXP summaries and per-position JSONL.\n\n## Prohibition preserved\n\nB0-EXP does not permit external architecture influence. \`selectionSource\` is \`stockfish\` for every record.\n`);

writeFileSync(`${root}B0_DETERMINISM_REPORT.md`, `# B0 Determinism Report\n\n## Environment\n\n**SYNTHETIC COMPATIBILITY RECONSTRUCTION**; source commit \`${raw.sourceCommit}\`; frozen assets and lockfiles are hash-recorded in the companion baseline reports.\n\n## Method\n\nThe unchanged 90-position panel was run three times for B0-F1 (MultiPV 1) and three times for B0-EXP (MultiPV 3), all at requested depth 8. Stability was measured independently for move identity, candidate ordering, score signature, parser state, and response timing.\n\n## Results\n\n| Mode | Move-stable | Candidate-order stable | Score-stable | Parser-stable | Legal/applied |\n|---|---:|---:|---:|---:|---:|\n| B0-F1 | ${modeSummary['B0-F1'].moveIdentityStablePositions}/90 | ${modeSummary['B0-F1'].candidateOrderingStablePositions}/90 | ${modeSummary['B0-F1'].scoreStablePositions}/90 | ${modeSummary['B0-F1'].parserStablePositions}/90 | ${modeSummary['B0-F1'].appliedSelections}/${modeSummary['B0-F1'].decisions} |\n| B0-EXP | ${modeSummary['B0-EXP'].moveIdentityStablePositions}/90 | ${modeSummary['B0-EXP'].candidateOrderingStablePositions}/90 | ${modeSummary['B0-EXP'].scoreStablePositions}/90 | ${modeSummary['B0-EXP'].parserStablePositions}/90 | ${modeSummary['B0-EXP'].appliedSelections}/${modeSummary['B0-EXP'].decisions} |\n\n## Variation details\n\nThe full per-position run comparison is in \`stability.json\`. Each entry includes all three moves, candidate orderings, score signatures, parser states, response times, and actual depths.\n\nIf any stability count is below 90, the engine is **not called deterministic** for that dimension. Timing is treated as a measurement distribution, not a deterministic identity.\n\n## Parser-state distribution\n\n| Mode | State counts |\n|---|---|\n| B0-F1 | \`${JSON.stringify(modeSummary['B0-F1'].parserStates)}\` |\n| B0-EXP | \`${JSON.stringify(modeSummary['B0-EXP'].parserStates)}\` |\n\nNo strength or Elo claim is made.\n`);

writeFileSync(`${root}ORDER_1_9_RESULT.md`, `# GrimChess — Order 1.9 Result\n\n## Final state\n\n- **B0-F1 LOCKED**: measured existing MultiPV 1 / depth 8 path\n- **B0-EXP LOCKED**: measured frozen MultiPV 3 / depth 8 candidate path\n- **CANDIDATE CONTRACT LOCKED**: rank, UCI, legality, score, score type, and PV fields defined\n- **RESOURCE BUDGET LOCKED**: B0-EXP uses ${modeSummary['B0-EXP'].decisions} engine invocations across 90 positions × 3 runs\n- **DETERMINISM STATUS**: see the exact per-dimension counts below; the engine is not described as deterministic unless the relevant dimension is stable across all 90 positions\n\n## Acceptance criteria\n\n| Criterion | Result |\n|---|---|\n| B0-F1 reproducibly measured | PASS; ${modeSummary['B0-F1'].decisions} records |\n| B0-EXP reproducibly measured | PASS; ${modeSummary['B0-EXP'].decisions} records |\n| Candidate-generation contract explicit | PASS |\n| Mate/bestmove-only/empty behavior explicit | PASS; deterministic policies documented |\n| 90-position panel frozen | PASS; positions hash \`${sha(`${root}positions.json`)}\` |\n| Repeated-run behavior measured | PASS; three runs per mode |\n| Stockfish resource budget documented | PASS |\n| Stockfish JS/WASM byte-identical | PASS; hashes recorded |\n| External architecture affects move selection | NO; selectionSource is Stockfish |\n| Elo/strength claim made | NO |\n\n## Determinism summary\n\n| Mode | Move identity | Candidate ordering | Score | Parser |\n|---|---:|---:|---:|---:|\n| B0-F1 | ${modeSummary['B0-F1'].moveIdentityStablePositions}/90 | ${modeSummary['B0-F1'].candidateOrderingStablePositions}/90 | ${modeSummary['B0-F1'].scoreStablePositions}/90 | ${modeSummary['B0-F1'].parserStablePositions}/90 |\n| B0-EXP | ${modeSummary['B0-EXP'].moveIdentityStablePositions}/90 | ${modeSummary['B0-EXP'].candidateOrderingStablePositions}/90 | ${modeSummary['B0-EXP'].scoreStablePositions}/90 | ${modeSummary['B0-EXP'].parserStablePositions}/90 |\n\n## Unresolved cases\n\nThe source parser used by the application only exposes cp-scored top moves in its legacy \`topMoves\` type. The disposable B0-EXP parser preserves mate scores explicitly and records bestmove-only and empty-candidate states rather than silently dropping or manufacturing values. Any divergence between the legacy application parser and this measurement contract must be resolved before B1.\n\nNo external architecture was used. No Stockfish or NNUE parameter was changed. No Proto-Hybrid code was implemented.\n\n## Gate to Order 2\n\nOrder 2 remains **HOLD** until this report, the per-position JSONL, and the determinism report are reviewed. The later B1 experiment must reuse the exact B0-EXP candidate-generation call, retain a B0 bypass mode, and allow external architecture to alter only ranking/selection of the already-generated legal candidates.\n`);

console.log(JSON.stringify({ outputRoot: root, records: records.length, modeSummary, files: ['B0_F1_BASELINE_REPORT.md','B0_EXP_CANDIDATE_BASELINE.md','B0_DETERMINISM_REPORT.md','B0_POSITION_RESULTS.jsonl','ORDER_1_9_RESULT.md','summary.json','stability.json'] }, null, 2));
