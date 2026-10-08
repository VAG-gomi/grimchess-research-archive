import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { RuntimeDecisionBoundary } from '../src/src/simulator/RuntimeDecisionBoundary.ts';

const records = readFileSync(new URL('./RUNTIME_ELIGIBLE_PANEL.jsonl', import.meta.url), 'utf8').trim().split('\n').map(JSON.parse);
const traceRows = [];
const resultRows = [];
function canonical(value) {
  if (Array.isArray(value)) return `[${value.map(canonical).join(',')}]`;
  if (value && typeof value === 'object') return `{${Object.keys(value).sort().map((key) => `${JSON.stringify(key)}:${canonical(value[key])}`).join(',')}}`;
  return JSON.stringify(value);
}
function hash(value) { return createHash('sha256').update(typeof value === 'string' ? value : canonical(value)).digest('hex'); }
function semantic(result) {
  return { move: result.trace.selectedMove, source: result.trace.selectionSource, status: result.trace.b1Status, fallback: result.trace.b1FallbackUsed, applied: result.appliedMove, fen: result.trace.fenAfterMove, failure: result.trace.moveApplicationFailureReason };
}
function enrich(trace, entryPoint, callPath, repeatControl = false) {
  return { ...trace, entryPoint, callPath, applicationStatus: trace.moveApplied ? 'APPLIED' : 'REJECTED', appliedMove: trace.moveApplied ? trace.selectedMove : null, afterFEN: trace.fenAfterMove, repeatControl, searchesExecutedDuringOrder2_2: 0 };
}

for (const record of records) {
  const { frozenCandidateSnapshotHash, ...snapshot } = record;
  const b0Snapshot = JSON.parse(JSON.stringify(snapshot));
  const b1Snapshot = JSON.parse(JSON.stringify(snapshot));
  const b0Hash = hash(b0Snapshot);
  const b1Hash = hash(b1Snapshot);
  if (b0Hash !== frozenCandidateSnapshotHash || b0Hash !== b1Hash) throw new Error(`eligible snapshot mismatch: ${snapshot.positionId}`);
  const candidateSetHashB0 = hash(b0Snapshot.candidates);
  const candidateSetHashB1 = hash(b1Snapshot.candidates);
  if (candidateSetHashB0 !== candidateSetHashB1) throw new Error(`candidate set mismatch: ${snapshot.positionId}`);
  const boundary = new RuntimeDecisionBoundary(undefined, (value) => hash(value));
  const b0 = boundary.run(b0Snapshot, 'B0', `order22-B0-${snapshot.positionId}`);
  const b1 = boundary.run(b1Snapshot, 'B1', `order22-B1-${snapshot.positionId}`);
  const repeat = boundary.run(JSON.parse(JSON.stringify(snapshot)), 'B1', `order22-B1-repeat-${snapshot.positionId}`);
  const entryPoint = 'RuntimeDecisionBoundary.run';
  const callPath = 'Order 2.2 eligible-panel driver -> RuntimeDecisionBoundary.run -> ChessSimulator.playMove';
  traceRows.push(enrich(b0.trace, entryPoint, callPath));
  traceRows.push(enrich(b1.trace, entryPoint, callPath));
  traceRows.push(enrich(repeat.trace, entryPoint, callPath, true));
  const selectedRank = b1.trace.selectedStockfishRank;
  resultRows.push({
    decisionIdB0: b0.trace.decisionId, decisionIdB1: b1.trace.decisionId, positionId: snapshot.positionId, inputFEN: snapshot.fen,
    snapshotHashB0: b0.trace.snapshotHash, snapshotHashB1: b1.trace.snapshotHash, snapshotHashIdentical: b0.trace.snapshotHash === b1.trace.snapshotHash,
    candidateSetHashB0: b0.trace.candidateSetHash, candidateSetHashB1: b1.trace.candidateSetHash, candidateSetHashIdentical: b0.trace.candidateSetHash === b1.trace.candidateSetHash,
    b0SelectedMove: b0.trace.selectedMove, b0SelectedStockfishRank: b0.trace.selectedStockfishRank, b0SelectionSource: b0.trace.selectionSource,
    b0AppliedMove: b0.appliedMove, b0ApplicationStatus: b0.trace.moveApplied ? 'APPLIED' : 'REJECTED', b0AfterFEN: b0.trace.fenAfterMove,
    b1SelectedMove: b1.trace.selectedMove, b1SelectedStockfishRank: selectedRank, b1SelectionSource: b1.trace.selectionSource,
    b1AppliedMove: b1.appliedMove, b1ApplicationStatus: b1.trace.moveApplied ? 'APPLIED' : 'REJECTED', b1AfterFEN: b1.trace.fenAfterMove,
    b1Status: b1.trace.b1Status, b1FallbackUsed: b1.trace.b1FallbackUsed, failureReason: b1.trace.failureReason,
    b1SelectedMoveWasCandidate: snapshot.candidates.some((candidate) => candidate.uci === b1.trace.selectedMove),
    b1SelectedMoveWasLegal: b1.trace.moveApplied, b1SelectedEqualsApplied: b1.trace.selectedMove === b1.appliedMove,
    fenChanged: b1.trace.fenAfterMove !== snapshot.fen, b1AdditionalStockfishSearches: b1.trace.additionalStockfishSearches,
    searchCount: b1.trace.stockfishSearchCount, entryPoint, callPath,
    eventOrderB0: b0.trace.eventOrder, eventOrderB1: b1.trace.eventOrder,
    b1DeterministicRepeat: canonical(semantic(b1)) === canonical(semantic(repeat)),
  });
}
writeFileSync(new URL('./ORDER_2_2_RUNTIME_RESULTS.jsonl', import.meta.url), resultRows.map((row) => JSON.stringify(row)).join('\n') + '\n');
writeFileSync(new URL('./ORDER_2_2_DECISION_TRACE.jsonl', import.meta.url), traceRows.map((row) => JSON.stringify(row)).join('\n') + '\n');
const summary = {
  positions: resultRows.length,
  b0Applied: resultRows.filter((row) => row.b0ApplicationStatus === 'APPLIED').length,
  b1Selected: resultRows.filter((row) => row.b1Status === 'SELECTED').length,
  b1Applied: resultRows.filter((row) => row.b1ApplicationStatus === 'APPLIED').length,
  b1SelectedEqualsB0: resultRows.filter((row) => row.b1SelectedMove === row.b0SelectedMove).length,
  b1SelectedDiffersB0: resultRows.filter((row) => row.b1SelectedMove !== row.b0SelectedMove).length,
  b1Rank1: resultRows.filter((row) => row.b1SelectedStockfishRank === 1).length,
  b1Rank2: resultRows.filter((row) => row.b1SelectedStockfishRank === 2).length,
  b1Rank3: resultRows.filter((row) => row.b1SelectedStockfishRank === 3).length,
  b1SelectedEqualsApplied: resultRows.filter((row) => row.b1SelectedEqualsApplied).length,
  fenChanged: resultRows.filter((row) => row.fenChanged).length,
  additionalStockfishSearches: resultRows.reduce((sum, row) => sum + row.b1AdditionalStockfishSearches, 0),
  snapshotHashPairsIdentical: resultRows.filter((row) => row.snapshotHashIdentical).length,
  candidateSetHashPairsIdentical: resultRows.filter((row) => row.candidateSetHashIdentical).length,
  deterministicRepeat: resultRows.filter((row) => row.b1DeterministicRepeat).length,
};
writeFileSync(new URL('./ORDER_2_2_SUMMARY.json', import.meta.url), JSON.stringify(summary, null, 2) + '\n');
console.log(JSON.stringify(summary, null, 2));
