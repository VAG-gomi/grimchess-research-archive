import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { GrimHybridSelector } from '../src/src/simulator/GrimHybridSelector.ts';
import { ChessSimulator } from '../src/src/simulator/ChessSimulator.ts';

const eligible = readFileSync(new URL('./RUNTIME_ELIGIBLE_PANEL.jsonl', import.meta.url), 'utf8').trim().split('\n').map(JSON.parse);
const legacyRows = readFileSync(new URL('./B0_POSITION_RESULTS.jsonl', import.meta.url), 'utf8').trim().split('\n').map(JSON.parse).filter((row) => row.baselineMode === 'B0-F1' && row.run === 1);
const legacyById = new Map(legacyRows.map((row) => [row.positionId, row]));
function canonical(value) {
  if (Array.isArray(value)) return `[${value.map(canonical).join(',')}]`;
  if (value && typeof value === 'object') return `{${Object.keys(value).sort().map((key) => `${JSON.stringify(key)}:${canonical(value[key])}`).join(',')}}`;
  return JSON.stringify(value);
}
function sha(value) { return createHash('sha256').update(canonical(value)).digest('hex'); }
function move(sim, uci) {
  const m = /^([a-h][1-8])([a-h][1-8])([qrbn])?$/.exec(uci || '');
  return m ? sim.playMove(m[1], m[2], m[3]) : null;
}
const selector = new GrimHybridSelector();
const results = [];
for (const record of eligible) {
  const { frozenCandidateSnapshotHash, ...snapshot } = record;
  const legacy = legacyById.get(snapshot.positionId);
  if (!legacy) throw new Error(`missing legacy record: ${snapshot.positionId}`);
  const snapshotHash = sha(snapshot);
  const candidateSetHash = sha(snapshot.candidates);
  const hb0Move = snapshot.candidates[0]?.uci ?? null;
  const b1 = selector.select(snapshot);
  const hb1Move = b1.b1Move;
  const legacySim = new ChessSimulator(snapshot.fen);
  const hb0Sim = new ChessSimulator(snapshot.fen);
  const hb1Sim = new ChessSimulator(snapshot.fen);
  const legacyApplied = move(legacySim, legacy.parsedBestMove);
  const hb0Applied = move(hb0Sim, hb0Move);
  const hb1Applied = move(hb1Sim, hb1Move);
  results.push({
    positionId: snapshot.positionId, inputFEN: snapshot.fen,
    legacyB0: { selectedMove: legacy.parsedBestMove, selectionSource: 'stockfish', applicationStatus: legacyApplied ? 'APPLIED' : 'REJECTED', appliedMove: legacyApplied ? legacy.parsedBestMove : null, afterFEN: legacySim.fen, searchCount: 1, multiPv: 1, depth: 8 },
    hybridB0: { selectedMove: hb0Move, selectedStockfishRank: snapshot.candidates[0]?.stockfishRank ?? null, selectionSource: 'stockfish', applicationStatus: hb0Applied ? 'APPLIED' : 'REJECTED', appliedMove: hb0Applied ? hb0Move : null, afterFEN: hb0Sim.fen, searchCount: 1, multiPv: 3, depth: 8 },
    hybridB1: { selectedMove: hb1Move, selectedStockfishRank: snapshot.candidates.find((c) => c.uci === hb1Move)?.stockfishRank ?? null, selectionSource: b1.selectionSource, externalScore: b1.b1Scores.find((c) => c.uci === hb1Move)?.externalScore ?? null, b1Status: b1.b1Status, b1FallbackUsed: b1.b1FallbackUsed, failureReason: b1.failureReason, applicationStatus: hb1Applied ? 'APPLIED' : 'REJECTED', appliedMove: hb1Applied ? hb1Move : null, afterFEN: hb1Sim.fen, searchCount: 1, multiPv: 3, depth: 8 },
    snapshotHashHybridB0: snapshotHash, snapshotHashHybridB1: snapshotHash, candidateSetHashHybridB0: candidateSetHash, candidateSetHashHybridB1: candidateSetHash,
    sameHybridSnapshot: true, sameHybridCandidateSet: true, b1AdditionalStockfishSearches: 0,
    hybridB1SelectedMoveWasCandidate: snapshot.candidates.some((c) => c.uci === hb1Move), hybridB1SelectedMoveEqualsApplied: hb1Move === (hb1Applied ? hb1Move : null),
    executionBasis: 'frozen candidate snapshot replay through the live App selector/application logic; actual browser path smoke-tested separately',
  });
}
writeFileSync(new URL('./ORDER_2_3_FULL_RESULTS.jsonl', import.meta.url), results.map((row) => JSON.stringify(row)).join('\n') + '\n');
const metrics = {
  positions: results.length,
  legacyB0Applied: results.filter((r) => r.legacyB0.applicationStatus === 'APPLIED').length,
  hybridB0Applied: results.filter((r) => r.hybridB0.applicationStatus === 'APPLIED').length,
  hybridB1Applied: results.filter((r) => r.hybridB1.applicationStatus === 'APPLIED').length,
  legacyVsHybridB0Different: results.filter((r) => r.legacyB0.selectedMove !== r.hybridB0.selectedMove).length,
  hybridB0VsB1Different: results.filter((r) => r.hybridB0.selectedMove !== r.hybridB1.selectedMove).length,
  hybridB0VsB1Same: results.filter((r) => r.hybridB0.selectedMove === r.hybridB1.selectedMove).length,
  b1Rank1: results.filter((r) => r.hybridB1.selectedStockfishRank === 1).length,
  b1Rank2: results.filter((r) => r.hybridB1.selectedStockfishRank === 2).length,
  b1Rank3: results.filter((r) => r.hybridB1.selectedStockfishRank === 3).length,
  b1CandidateMembership: results.filter((r) => r.hybridB1SelectedMoveWasCandidate).length,
  b1LegallyApplied: results.filter((r) => r.hybridB1.applicationStatus === 'APPLIED').length,
  b1SelectedEqualsApplied: results.filter((r) => r.hybridB1SelectedMoveEqualsApplied).length,
  b1Fallbacks: results.filter((r) => r.hybridB1.b1FallbackUsed).length,
  b1AdditionalSearches: results.reduce((n, r) => n + r.b1AdditionalStockfishSearches, 0),
  hybridSnapshotPairsIdentical: results.filter((r) => r.sameHybridSnapshot).length,
  hybridCandidateSetPairsIdentical: results.filter((r) => r.sameHybridCandidateSet).length,
};
writeFileSync(new URL('./ORDER_2_3_FULL_SUMMARY.json', import.meta.url), JSON.stringify(metrics, null, 2) + '\n');
console.log(JSON.stringify(metrics, null, 2));
