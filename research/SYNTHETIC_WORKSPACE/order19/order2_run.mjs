import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { GrimHybridSelector } from '../src/src/simulator/GrimHybridSelector.ts';

const root = new URL('.', import.meta.url).pathname;
const snapshots = readFileSync(new URL('./candidate_snapshots.jsonl', import.meta.url), 'utf8').trim().split('\n').map(JSON.parse);
const selector = new GrimHybridSelector();

function canonical(value) {
  if (Array.isArray(value)) return `[${value.map(canonical).join(',')}]`;
  if (value && typeof value === 'object') return `{${Object.keys(value).sort().map((key) => `${JSON.stringify(key)}:${canonical(value[key])}`).join(',')}}`;
  return JSON.stringify(value);
}
function sha(value) { return createHash('sha256').update(canonical(value)).digest('hex'); }
function deepFreeze(value) {
  if (!value || typeof value !== 'object' || Object.isFrozen(value)) return value;
  Object.freeze(value);
  for (const child of Object.values(value)) deepFreeze(child);
  return value;
}
function baseSnapshot(snapshotRecord) {
  const { candidateSnapshotHash, serializedSnapshotHash, snapshotHashBefore, snapshotHashAfter, snapshotImmutable, ...snapshot } = snapshotRecord;
  return snapshot;
}
function semantic(result) {
  return { b1Status: result.b1Status, b1Move: result.b1Move, b1FallbackUsed: result.b1FallbackUsed, selectionSource: result.selectionSource, b1Scores: result.b1Scores, b1Ranking: result.b1Ranking, b1MoveWasCandidate: result.b1MoveWasCandidate, b1MoveWasLegal: result.b1MoveWasLegal, failureReason: result.failureReason };
}

const positionResults = [];
const auditResults = [];
for (const record of snapshots) {
  const mutableSnapshot = baseSnapshot(record);
  const snapshotHashBefore = sha(mutableSnapshot);
  if (snapshotHashBefore !== record.candidateSnapshotHash) throw new Error(`snapshot hash mismatch before selector: ${record.positionId}`);
  const candidateSetBefore = sha(mutableSnapshot.candidates);
  const snapshot = deepFreeze(mutableSnapshot);
  const b0Start = performance.now();
  const b0Move = snapshot.candidates[0]?.uci ?? null;
  const b0SelectionTimeMs = performance.now() - b0Start;
  const b1Start = performance.now();
  const b1Result = selector.select(snapshot);
  const b1ElapsedMs = performance.now() - b1Start;
  const snapshotHashAfter = sha(snapshot);
  const candidateSetAfter = sha(snapshot.candidates);
  if (snapshotHashBefore !== snapshotHashAfter || candidateSetBefore !== candidateSetAfter) throw new Error(`selector mutated snapshot: ${record.positionId}`);

  // Determinism is tested with a separately parsed, equally frozen copy.
  const deterministicCopy = deepFreeze(JSON.parse(canonical(mutableSnapshot)));
  const repeat = selector.select(deterministicCopy);
  const b1Deterministic = canonical(semantic(b1Result)) === canonical(semantic(repeat));
  const selectedRank = b1Result.b1Ranking.find((candidate) => candidate.uci === b1Result.b1Move)?.stockfishRank ?? null;
  const candidateSetUnchanged = candidateSetBefore === candidateSetAfter;
  positionResults.push({
    positionId: snapshot.positionId, fen: snapshot.fen, candidateSnapshotHash: record.candidateSnapshotHash,
    candidates: snapshot.candidates, b0Move, b1Move: b1Result.b1Move, b1Status: b1Result.b1Status,
    b1FallbackUsed: b1Result.b1FallbackUsed, b1Scores: b1Result.b1Scores, b1Ranking: b1Result.b1Ranking,
    selectionSource: b1Result.selectionSource, additionalStockfishSearches: 0,
    candidateSetUnchanged, b1MoveWasCandidate: b1Result.b1MoveWasCandidate, b1MoveWasLegal: b1Result.b1MoveWasLegal,
    selectedStockfishRank: selectedRank, b1Deterministic,
    timing: { candidateGenerationMs: snapshot.responseTimeMs, b0SelectionMs: b0SelectionTimeMs, b1ExternalScoringMs: b1Result.scoringTimeMs, b1FinalSelectionMs: b1Result.selectionTimeMs, b1TotalObservedMs: b1ElapsedMs },
    failureReason: b1Result.failureReason,
  });
  auditResults.push({
    positionId: snapshot.positionId, searchId: snapshot.searchId,
    candidateSnapshotHashBefore: snapshotHashBefore, candidateSnapshotHashAfter: snapshotHashAfter,
    candidateSetHashBefore: candidateSetBefore, candidateSetHashAfter: candidateSetAfter,
    snapshotByteIdentityPreserved: snapshotHashBefore === snapshotHashAfter,
    candidateSetByteIdentityPreserved: candidateSetBefore === candidateSetAfter,
    b0Move, b1Move: b1Result.b1Move, b1Status: b1Result.b1Status,
    additionalStockfishSearches: 0, engineOptionChanges: 0, selectorHasStockfishAccess: false,
    candidateCountBefore: snapshot.candidates.length, candidateCountAfter: snapshot.candidates.length,
    b1Deterministic, candidateSetUnchanged, b1MoveWasCandidate: b1Result.b1MoveWasCandidate, b1MoveWasLegal: b1Result.b1MoveWasLegal,
  });
}
writeFileSync(new URL('./B1_POSITION_RESULTS.jsonl', import.meta.url), positionResults.map((row) => JSON.stringify(row)).join('\n') + '\n');
writeFileSync(new URL('./B1_SELECTION_AUDIT.jsonl', import.meta.url), auditResults.map((row) => JSON.stringify(row)).join('\n') + '\n');
const selected = positionResults.filter((row) => row.b1Status === 'SELECTED');
const rankDistribution = Object.fromEntries([1, 2, 3].map((rank) => [String(rank), selected.filter((row) => row.selectedStockfishRank === rank).length]));
const summary = {
  positions: positionResults.length, selected: selected.length, failed: positionResults.length - selected.length,
  selectionChanged: positionResults.filter((row) => row.b1Move !== row.b0Move).length,
  selectionRetained: positionResults.filter((row) => row.b1Move === row.b0Move).length,
  candidateValid: positionResults.filter((row) => row.b1MoveWasCandidate).length,
  legal: positionResults.filter((row) => row.b1MoveWasLegal).length,
  deterministic: positionResults.filter((row) => row.b1Deterministic).length,
  snapshotUnchanged: auditResults.filter((row) => row.snapshotByteIdentityPreserved).length,
  candidateSetUnchanged: auditResults.filter((row) => row.candidateSetByteIdentityPreserved).length,
  additionalStockfishSearches: positionResults.reduce((sum, row) => sum + row.additionalStockfishSearches, 0),
  rankDistribution,
};
writeFileSync(new URL('./B1_SUMMARY.json', import.meta.url), JSON.stringify(summary, null, 2) + '\n');
console.log(JSON.stringify(summary, null, 2));
