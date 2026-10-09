// Order 7 — PM-E0 primary experiment (implementation identifier PM-HYBRID-001).
// Condition: preserved PredictionMap calculation with an explicitly empty
// pattern-record state, over the 75 frozen runtime-eligible snapshots.
// - Imports the PRESERVED PredictionMap.ts / LiveAdapter.ts (unmodified).
// - Fresh PredictionMap instance per position; applyRevision() never called.
// - Explicit fixed `now` (wall-clock excluded from determinism by design).
// - Declared mate-score input mapping (experimental declaration, NOT historical):
//     cp   -> evalCp = score (frozen value, exact)
//     mate -> evalCp = sign(score) * (MATE_CP_BASE - MATE_CP_STEP * |score|)
//   preserving frozen rank order and mate-distance ordering.
// Usage: node order7_pm_e0.mjs --panel <jsonl> --results <out.jsonl> --audit <out.jsonl> --run-id <id>
import { register } from 'node:module';
import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';

register('file:///home/hatch/workspace/grimchess-coldstart/repo/order19/ts_ext_loader.mjs');

const { PredictionMap, patternKey } = await import(
  '/home/hatch/workspace/grimchess-coldstart/repo/src/src/simulator/paradox/PredictionMap.ts');
const { featuresFromFen } = await import(
  '/home/hatch/workspace/grimchess-coldstart/repo/src/src/simulator/paradox/LiveAdapter.ts');
const { selectCandidate } = await import(
  '/home/hatch/workspace/grimchess-coldstart/repo/order19/order7_pm_adapter.mjs');

const IMPLEMENTATION_ID = 'PM-HYBRID-001';
const CONDITION_ID = 'PM-E0';
const MAP_VERSION = 'v1';
const FIXED_NOW = 0; // explicit fixed timestamp; wall-clock excluded from determinism by design
const MATE_CP_BASE = 100000;
const MATE_CP_STEP = 10;

function stableStringify(v) {
  if (v === null || typeof v !== 'object') return JSON.stringify(v);
  if (Array.isArray(v)) return '[' + v.map(stableStringify).join(',') + ']';
  return '{' + Object.keys(v).sort().map((k) => JSON.stringify(k) + ':' + stableStringify(v[k])).join(',') + '}';
}
const sha256 = (s) => createHash('sha256').update(s, 'utf8').digest('hex');

function mapEval(candidate) {
  if (candidate.scoreType === 'cp') return { evalCp: candidate.score, mapping: 'cp-exact' };
  if (candidate.scoreType === 'mate') {
    const s = candidate.score;
    const evalCp = Math.sign(s || 1) * (MATE_CP_BASE - MATE_CP_STEP * Math.abs(s));
    return { evalCp, mapping: 'mate-declared' };
  }
  throw new Error(`unknown scoreType ${candidate.scoreType}`);
}

const args = Object.fromEntries(
  process.argv.slice(2).map((a, i, arr) => a.startsWith('--') ? [a.slice(2), arr[i + 1]] : []).filter((p) => p[0]));
const panel = readFileSync(args.panel, 'utf8').trim().split('\n').map((l) => JSON.parse(l));
const runId = args['run-id'] || 'PM-E0/run1';

const EMPTY_STATE = [];
const stateHash = sha256(stableStringify(EMPTY_STATE));

const results = [];
const audits = [];
for (const row of panel) {
  if (!Array.isArray(row.candidates) || row.candidates.length === 0) {
    throw new Error(`refusing empty candidate set at ${row.positionId}`);
  }
  const inputCandidates = row.candidates.map((c) => {
    const m = mapEval(c);
    return { uci: c.uci, stockfishRank: c.stockfishRank, score: c.score, scoreType: c.scoreType, evalCp: m.evalCp, evalMapping: m.mapping };
  });
  const rankByUci = new Map(inputCandidates.map((c) => [c.uci, c.stockfishRank]));
  const inputUcis = new Set(inputCandidates.map((c) => c.uci));
  const features = featuresFromFen(row.fen); // preserved semantics
  const pKey = patternKey(features);
  const inputHash = sha256(stableStringify({
    condition: CONDITION_ID, implementation: IMPLEMENTATION_ID, mapVersion: MAP_VERSION,
    positionId: row.positionId, fen: row.fen, patternKey: pKey, features,
    candidates: inputCandidates.map((c) => ({ uci: c.uci, stockfishRank: c.stockfishRank, evalCp: c.evalCp })),
    stateHash, now: FIXED_NOW,
  }));
  const pm = new PredictionMap([], MAP_VERSION); // fresh instance; no priors; no mutation across positions
  const snapshot = pm.predict(
    row.fen, features,
    inputCandidates.map((c) => ({ uci: c.uci, evalCp: c.evalCp })),
    FIXED_NOW);
  if (snapshot.id !== `${MAP_VERSION}-p1`) throw new Error(`unexpected sequence state at ${row.positionId}: ${snapshot.id}`);
  const sel = selectCandidate(snapshot, rankByUci, inputUcis);
  const b0Uci = row.candidates[0].uci; // HYBRID_B0 = candidate[0] (rank 1, verified)
  const outputHash = sha256(stableStringify({
    probabilities: snapshot.candidates.map((c) => ({ uci: c.uci, probability: c.probability })),
    rankingOrder: sel.rankingOrder, selectedUci: sel.selectedUci,
  }));
  audits.push({
    positionId: row.positionId, runId, condition: CONDITION_ID, implementation: IMPLEMENTATION_ID,
    fen: row.fen, features, patternKey: pKey, featureProvenance: 'featuresFromFen preserved (LiveAdapter.ts)',
    stateHash, stateDescription: 'explicit empty pattern-record array []',
    inputCandidates, inputHash, predictionId: snapshot.id, mapVersion: snapshot.mapVersion,
  });
  results.push({
    positionId: row.positionId, runId, condition: CONDITION_ID, implementation: IMPLEMENTATION_ID,
    inputHash, stateHash, outputHash,
    probabilityVector: snapshot.candidates.map((c) => ({ uci: c.uci, probability: c.probability, expectedEvalCp: c.expectedEvalCp, source: c.source })),
    confidence: snapshot.confidence,
    rankingOrder: sel.rankingOrder, tieAtTop: sel.tieAtTop, tiedUcis: sel.tiedUcis, tieBreakRule: sel.tieBreakRule,
    selectedUci: sel.selectedUci, selectedProbability: sel.selectedProbability,
    selectedStockfishRank: rankByUci.get(sel.selectedUci),
    b0Uci, sameAsB0: sel.selectedUci === b0Uci,
    membershipValidated: true,
  });
}
writeFileSync(args.results, results.map((r) => JSON.stringify(r)).join('\n') + '\n');
writeFileSync(args.audit, audits.map((r) => JSON.stringify(r)).join('\n') + '\n');
console.log(`done run=${runId} positions=${results.length} results=${args.results} audit=${args.audit}`);
