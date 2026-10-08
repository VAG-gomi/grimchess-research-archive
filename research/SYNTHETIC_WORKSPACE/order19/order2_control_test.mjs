import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { GrimHybridSelector } from '../src/src/simulator/GrimHybridSelector.ts';

const snapshots = readFileSync(new URL('./candidate_snapshots.jsonl', import.meta.url), 'utf8').trim().split('\n').map(JSON.parse);
const selector = new GrimHybridSelector();
const first = snapshots[0];
const { candidateSnapshotHash, serializedSnapshotHash, snapshotHashBefore, snapshotHashAfter, snapshotImmutable, ...snapshot } = first;
const clone = () => JSON.parse(JSON.stringify(snapshot));

const normal = selector.select(clone());
const repeat = selector.select(clone());
assert.equal(normal.b1Status, 'SELECTED');
assert.deepEqual({ status: normal.b1Status, move: normal.b1Move, scores: normal.b1Scores, ranking: normal.b1Ranking }, { status: repeat.b1Status, move: repeat.b1Move, scores: repeat.b1Scores, ranking: repeat.b1Ranking });
assert.ok(snapshot.candidates.some((candidate) => candidate.uci === normal.b1Move));

const noCandidates = { ...clone(), candidates: [] };
const failedNoCandidates = selector.select(noCandidates);
assert.equal(failedNoCandidates.b1Status, 'FAILED');
assert.equal(failedNoCandidates.selectionSource, 'b0-fallback');
assert.equal(failedNoCandidates.b1Move, null);
assert.equal(failedNoCandidates.b1FallbackUsed, false);

const illegal = { ...clone(), candidates: [{ ...snapshot.candidates[0], uci: 'a1a1' }] };
const failedIllegal = selector.select(illegal);
assert.equal(failedIllegal.b1Status, 'FAILED');
assert.equal(failedIllegal.selectionSource, 'b0-fallback');
assert.equal(failedIllegal.b1Move, 'a1a1');
assert.equal(failedIllegal.b1MoveWasLegal, false);

const malformed = { ...clone(), candidates: [{ ...snapshot.candidates[0], uci: 'not-a-move' }] };
const failedMalformed = selector.select(malformed);
assert.equal(failedMalformed.b1Status, 'FAILED');
assert.match(failedMalformed.failureReason, /malformed candidate UCI/);

console.log(JSON.stringify({ normal: 'PASS', deterministic: 'PASS', noCandidates: 'PASS', illegalCandidate: 'PASS', malformedCandidate: 'PASS' }, null, 2));
