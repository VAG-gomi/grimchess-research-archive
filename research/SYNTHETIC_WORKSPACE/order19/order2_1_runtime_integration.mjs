import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { RuntimeDecisionBoundary } from '../src/src/simulator/RuntimeDecisionBoundary.ts';

const records = readFileSync(new URL('./candidate_snapshots.jsonl', import.meta.url), 'utf8').trim().split('\n').map(JSON.parse);
const traceRows = [];
const positionRows = [];
function canonical(value) {
  if (Array.isArray(value)) return `[${value.map(canonical).join(',')}]`;
  if (value && typeof value === 'object') return `{${Object.keys(value).sort().map((key) => `${JSON.stringify(key)}:${canonical(value[key])}`).join(',')}}`;
  return JSON.stringify(value);
}
function hash(value) { return createHash('sha256').update(typeof value === 'string' ? value : canonical(value)).digest('hex'); }
function stripRecord(record) {
  const { candidateSnapshotHash, serializedSnapshotHash, snapshotHashBefore, snapshotHashAfter, snapshotImmutable, ...snapshot } = record;
  return snapshot;
}
function semantic(result) {
  return { selectedMove: result.trace.selectedMove, selectionSource: result.trace.selectionSource, b1Status: result.trace.b1Status, b1FallbackUsed: result.trace.b1FallbackUsed, externalScore: result.trace.externalScore, moveApplied: result.trace.moveApplied, fenAfterMove: result.trace.fenAfterMove };
}

for (const record of records) {
  const b0Snapshot = JSON.parse(JSON.stringify(stripRecord(record)));
  const b1Snapshot = JSON.parse(JSON.stringify(stripRecord(record)));
  const pairedSnapshotHashB0 = hash(b0Snapshot);
  const pairedSnapshotHashB1 = hash(b1Snapshot);
  if (pairedSnapshotHashB0 !== record.candidateSnapshotHash || pairedSnapshotHashB0 !== pairedSnapshotHashB1) throw new Error(`paired snapshot mismatch: ${record.positionId}`);
  const candidateSetHash = hash(b0Snapshot.candidates);
  const boundary = new RuntimeDecisionBoundary(undefined, (value) => hash(value));
  const b0 = boundary.run(b0Snapshot, 'B0', `order21-B0-${record.positionId}`);
  const b1 = boundary.run(b1Snapshot, 'B1', `order21-B1-${record.positionId}`);
  const repeat = boundary.run(JSON.parse(JSON.stringify(stripRecord(record))), 'B1', `order21-B1-repeat-${record.positionId}`);
  traceRows.push({ ...b0.trace, pairedSnapshotHash: pairedSnapshotHashB0 });
  traceRows.push({ ...b1.trace, pairedSnapshotHash: pairedSnapshotHashB1 });
  traceRows.push({ ...repeat.trace, pairedSnapshotHash: pairedSnapshotHashB1, repeatControl: true });
  positionRows.push({
    positionId: record.positionId, inputFEN: record.fen,
    pairedSnapshotHashB0, pairedSnapshotHashB1, pairedSnapshotCryptographicallyIdentical: pairedSnapshotHashB0 === pairedSnapshotHashB1,
    candidateSetHash, candidateCount: b0Snapshot.candidates.length,
    b0SelectedMove: b0.trace.selectedMove, b0AppliedMove: b0.appliedMove, b0FenAfterMove: b0.trace.fenAfterMove, b0SelectionSource: b0.trace.selectionSource,
    b1SelectedMove: b1.trace.selectedMove, b1AppliedMove: b1.appliedMove, b1FenAfterMove: b1.trace.fenAfterMove, b1SelectionSource: b1.trace.selectionSource,
    b1Status: b1.trace.b1Status, b1FallbackUsed: b1.trace.b1FallbackUsed, b1FailureReason: b1.trace.failureReason,
    b1ExternalScore: b1.trace.externalScore, b1SelectedStockfishRank: b1.trace.selectedStockfishRank,
    b0MoveApplied: b0.trace.moveApplied, b0MoveApplicationFailureReason: b0.trace.moveApplicationFailureReason,
    b1MoveApplied: b1.trace.moveApplied, b1MoveApplicationFailureReason: b1.trace.moveApplicationFailureReason,
    b1SelectedMoveWasCandidate: b1.trace.selectedMove !== null && b0Snapshot.candidates.some((candidate) => candidate.uci === b1.trace.selectedMove),
    b1SelectedMoveEqualsAppliedMove: b1.trace.selectedMove === b1.appliedMove,
    b1FenChanged: b1.trace.fenAfterMove !== b1.trace.inputFEN,
    b0StockfishSearchCount: b0.trace.stockfishSearchCount, b1StockfishSearchCount: b1.trace.stockfishSearchCount,
    b1AdditionalStockfishSearches: b1.trace.additionalStockfishSearches,
    b1DeterministicApplication: canonical(semantic(b1)) === canonical(semantic(repeat)),
    b0EventOrder: b0.trace.eventOrder, b1EventOrder: b1.trace.eventOrder,
    b0TraceDecisionId: b0.trace.decisionId, b1TraceDecisionId: b1.trace.decisionId,
  });
}
writeFileSync(new URL('./ORDER_2_1_POSITION_RESULTS.jsonl', import.meta.url), positionRows.map((row) => JSON.stringify(row)).join('\n') + '\n');
writeFileSync(new URL('./ORDER_2_1_DECISION_TRACE.jsonl', import.meta.url), traceRows.map((row) => JSON.stringify(row)).join('\n') + '\n');
const summary = {
  positions: positionRows.length,
  b1Decisions: positionRows.length,
  b0AppliedMoves: positionRows.filter((x) => x.b0MoveApplied).length,
  b1Selections: positionRows.filter((x) => x.b1Status === 'SELECTED').length,
  b1AppliedMoves: positionRows.filter((x) => x.b1MoveApplied).length,
  b1SelectedCandidate: positionRows.filter((x) => x.b1SelectedMoveWasCandidate).length,
  b1SelectedMoveActuallyApplied: positionRows.filter((x) => x.b1SelectedMoveEqualsAppliedMove).length,
  b1DifferentFromB0: positionRows.filter((x) => x.b1SelectedMove !== x.b0SelectedMove).length,
  additionalStockfishSearches: positionRows.reduce((sum, x) => sum + x.b1AdditionalStockfishSearches, 0),
  pairedSnapshotIdentical: positionRows.filter((x) => x.pairedSnapshotCryptographicallyIdentical).length,
  b1DeterministicApplication: positionRows.filter((x) => x.b1DeterministicApplication).length,
  runtimeIntegrationSuccess: positionRows.filter((x) => x.b1Status === 'SELECTED' && x.b1SelectedMoveWasCandidate && x.b1SelectedMoveEqualsAppliedMove && x.b1MoveApplied && x.b1FenChanged).length,
  b1Fallbacks: positionRows.filter((x) => x.b1FallbackUsed).length,
};
writeFileSync(new URL('./ORDER_2_1_SUMMARY.json', import.meta.url), JSON.stringify(summary, null, 2) + '\n');
console.log(JSON.stringify(summary, null, 2));
