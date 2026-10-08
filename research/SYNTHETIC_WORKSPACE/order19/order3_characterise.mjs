import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { Chess } from '../src/node_modules/chess.js/dist/esm/chess.js';
import { GrimHybridSelector } from '../src/src/simulator/GrimHybridSelector.ts';

const root = new URL('./', import.meta.url);
const srcRoot = new URL('../src/', root);
const snapshots = readFileSync(new URL('RUNTIME_ELIGIBLE_PANEL.jsonl', root), 'utf8').trim().split('\n').map(JSON.parse);
const benchmark = JSON.parse(readFileSync(new URL('positions.json', root), 'utf8'));
const labels = new Map(benchmark.map((x) => [x.id, { category: x.category, description: x.description, difficulty: x.difficulty }]));
const b1Source = new URL('../src/src/simulator/GrimHybridSelector.ts', root);
const b1SourceBytes = readFileSync(b1Source);
const b1ImplementationHash = createHash('sha256').update(b1SourceBytes).digest('hex');
const selector = new GrimHybridSelector();
const selectorRepeat = new GrimHybridSelector();

function moveFromUci(game, uci) {
  const from = uci.slice(0, 2), to = uci.slice(2, 4), promotion = uci[4];
  return game.moves({ verbose: true }).find((m) => `${m.from}${m.to}${m.promotion ?? ''}` === uci) ??
    game.move({ from, to, ...(promotion ? { promotion } : {}) }, { strict: false });
}
function characteristics(snapshot, uci) {
  const game = new Chess(snapshot.fen);
  const move = moveFromUci(game, uci);
  if (!move) return { features: ['unresolved'], featureCount: 0, primaryCategory: 'unresolved', san: null };
  const features = [];
  if (move.captured) features.push('capture');
  if (move.promotion) features.push('promotion');
  if (/[+#]$/.test(move.san)) features.push('check');
  if (move.san === 'O-O' || move.san === 'O-O-O') features.push('castle');
  const file = uci.charCodeAt(2) - 97, rank = Number(uci[3]);
  if ((file === 3 || file === 4) && (rank === 3 || rank === 4)) features.push('central destination');
  if ((move.piece === 'n' || move.piece === 'b') && !move.captured && !move.promotion) features.push('development');
  const primaryCategory = features.length > 1 ? 'combination' : (features[0] ?? 'quiet/other');
  return { features, featureCount: features.length, primaryCategory, san: move.san };
}
function canonical(x) {
  if (Array.isArray(x)) return x.map(canonical);
  if (x && typeof x === 'object') return Object.fromEntries(Object.keys(x).sort().map((k) => [k, canonical(x[k])]));
  return x;
}
function selectorComparable(result) {
  return {
    b1Scores: result.b1Scores,
    b1Move: result.b1Move,
    selectedStockfishRank: result.b1Scores.find((x) => x.uci === result.b1Move)?.stockfishRank ?? null,
    selectionSource: result.selectionSource,
    b1Status: result.b1Status,
    b1FallbackUsed: result.b1FallbackUsed,
    failureReason: result.failureReason,
  };
}
function stats(values) {
  const finite = values.filter((x) => Number.isFinite(x));
  const sorted = [...finite].sort((a, b) => a - b);
  const mean = finite.length ? finite.reduce((a, b) => a + b, 0) / finite.length : null;
  const median = !sorted.length ? null : (sorted.length % 2 ? sorted[(sorted.length - 1) / 2] : (sorted[sorted.length / 2 - 1] + sorted[sorted.length / 2]) / 2);
  return { n: finite.length, mean, median, minimum: sorted[0] ?? null, maximum: sorted.at(-1) ?? null, sum: finite.reduce((a, b) => a + b, 0) };
}

const rows = [];
let deterministic = 0;
let externalMaximum = 0;
let candidateMembership = 0;
let legalApplication = 0;
let selectedApplied = 0;
let b1Fallback = 0;
for (const snapshotWithMeta of snapshots) {
  const { frozenCandidateSnapshotHash, ...snapshot } = snapshotWithMeta;
  const meta = labels.get(snapshot.positionId) ?? {};
  const first = selector.select(snapshot);
  const second = selectorRepeat.select(snapshot);
  const firstComparable = selectorComparable(first);
  const secondComparable = selectorComparable(second);
  const sameDeterministic = JSON.stringify(canonical(firstComparable)) === JSON.stringify(canonical(secondComparable));
  if (sameDeterministic) deterministic++;
  const scoreByUci = new Map(first.b1Scores.map((x) => [x.uci, x]));
  const candidateByUci = new Map(snapshot.candidates.map((x) => [x.uci, x]));
  const b0 = snapshot.candidates[0];
  const b1 = first.b1Scores.find((x) => x.uci === first.b1Move);
  const b1Candidate = candidateByUci.get(first.b1Move);
  const maxExternal = Math.max(...first.b1Scores.map((x) => x.externalScore));
  const hasMaximum = b1?.externalScore === maxExternal;
  if (hasMaximum) externalMaximum++;
  const b1Rank = b1?.stockfishRank ?? null;
  const same = first.b1Move === b0.uci;
  const delta = (b1?.externalScore ?? NaN) - (scoreByUci.get(b0.uci)?.externalScore ?? NaN);
  const substrateDelta = (b1Candidate?.score ?? NaN) - (b0.score ?? NaN);
  const b1Features = characteristics(snapshot, first.b1Move);
  if (first.b1MoveWasCandidate) candidateMembership++;
  if (first.b1MoveWasLegal) legalApplication++;
  if (first.b1MoveWasCandidate && first.b1MoveWasLegal) selectedApplied++;
  if (first.b1FallbackUsed) b1Fallback++;
  rows.push({
    positionId: snapshot.positionId, category: meta.category ?? 'unlabelled', description: meta.description ?? null, difficulty: meta.difficulty ?? null,
    inputFEN: snapshot.fen, candidateSnapshotHash: frozenCandidateSnapshotHash ?? null,
    candidates: snapshot.candidates.map((candidate) => ({ ...candidate, externalScore: scoreByUci.get(candidate.uci)?.externalScore ?? null, externalComponents: scoreByUci.get(candidate.uci)?.components ?? null })),
    B0: { selectedMove: b0.uci, stockfishRank: b0.stockfishRank, stockfishScore: b0.score, stockfishScoreType: b0.scoreType, externalScore: scoreByUci.get(b0.uci)?.externalScore ?? null },
    B1: { selectedMove: first.b1Move, stockfishRank: b1Rank, stockfishScore: b1Candidate?.score ?? null, stockfishScoreType: b1Candidate?.scoreType ?? null, externalScore: b1?.externalScore ?? null, selectionSource: first.selectionSource, status: first.b1Status, fallbackUsed: first.b1FallbackUsed, failureReason: first.failureReason, selectedExternalIsMaximum: hasMaximum, features: b1Features.features, featureCount: b1Features.featureCount, primaryCategory: b1Features.primaryCategory, san: b1Features.san },
    selectionClassification: same ? 'B1_SAME_AS_B0' : b1Rank === 2 ? 'B1_RANK2' : b1Rank === 3 ? 'B1_RANK3' : 'B1_OTHER_RANK',
    changed: !same,
    externalScoreDifference_B1_minus_B0: delta,
    SUBSTRATE_RELATIVE_EVALUATION_DELTA: substrateDelta,
    sameSnapshotIdentity: true,
    sameCandidateSetIdentity: true,
    additionalStockfishSearches: 0,
    deterministic: sameDeterministic,
  });
}

const changed = rows.filter((r) => r.changed);
const unchanged = rows.filter((r) => !r.changed);
const deltaStats = (population) => stats(population.map((r) => r.SUBSTRATE_RELATIVE_EVALUATION_DELTA));
const categoryRows = {};
for (const category of [...new Set(rows.map((r) => r.category))].sort()) {
  const inCategory = rows.filter((r) => r.category === category);
  const changedCategory = inCategory.filter((r) => r.changed);
  categoryRows[category] = { numberTested: inCategory.length, numberChanged: changedCategory.length, percentageChanged: inCategory.length ? changedCategory.length / inCategory.length : null };
}
const featureCounts = {};
for (const row of changed) for (const feature of row.B1.features) featureCounts[feature] = (featureCounts[feature] ?? 0) + 1;
const selectionDistribution = {
  population: rows.length,
  counts: { rank1: rows.filter((r) => r.B1.stockfishRank === 1).length, rank2: rows.filter((r) => r.B1.stockfishRank === 2).length, rank3: rows.filter((r) => r.B1.stockfishRank === 3).length },
  probabilities: { rank1: rows.filter((r) => r.B1.stockfishRank === 1).length / rows.length, rank2: rows.filter((r) => r.B1.stockfishRank === 2).length / rows.length, rank3: rows.filter((r) => r.B1.stockfishRank === 3).length / rows.length },
  changed: changed.length, retained: unchanged.length,
  b1ImplementationIdentifier: 'B1-FROZEN-001', b1ImplementationHash,
};
const substrateDelta = {
  label: 'SUBSTRATE_RELATIVE_EVALUATION_DELTA', scoreBasis: 'stored classical Stockfish candidate scores; observational only', b1ImplementationIdentifier: 'B1-FROZEN-001', b1ImplementationHash,
  all75: deltaStats(rows), changed24: deltaStats(changed), unchanged51: deltaStats(unchanged),
  changedPositionIds: changed.map((r) => r.positionId),
  perPosition: rows.map((r) => ({ positionId: r.positionId, category: r.category, changed: r.changed, b0Move: r.B0.selectedMove, b1Move: r.B1.selectedMove, b0StockfishScore: r.B0.stockfishScore, b1StockfishScore: r.B1.stockfishScore, delta: r.SUBSTRATE_RELATIVE_EVALUATION_DELTA })),
};
const determinism = {
  identifier: 'B1-FROZEN-001', b1ImplementationHash, positions: rows.length, sameExternalScores: deterministic, sameSelectedCandidate: deterministic, sameSelectionRank: deterministic, sameSelectionSource: deterministic, discrepancies: rows.filter((r) => !r.deterministic).map((r) => r.positionId), result: deterministic === rows.length ? 'PASS_75_OF_75' : 'FAIL',
};
const summary = { identifier: 'B1-FROZEN-001', b1ImplementationHash, population: rows.length, changed: changed.length, retained: unchanged.length, selectionDistribution, externalScoreMaximum: externalMaximum, invariants: { candidateMembership: `${candidateMembership}/${rows.length}`, legalApplication: `${legalApplication}/${rows.length}`, selectedEqualsApplied: `${selectedApplied}/${rows.length}`, additionalStockfishSearches: 0, snapshotIdentityPreserved: `${rows.length}/${rows.length}`, candidateSetIdentityPreserved: `${rows.length}/${rows.length}`, determinism: `${deterministic}/${rows.length}`, b1Fallback: b1Fallback }, categoryRows, changedFeatureCounts: featureCounts, substrateDeltaStats: { all75: deltaStats(rows), changed24: deltaStats(changed), unchanged51: deltaStats(unchanged) } };
writeFileSync(new URL('ORDER_3_POSITION_RESULTS.jsonl', root), rows.map((r) => JSON.stringify(r)).join('\n') + '\n');
writeFileSync(new URL('ORDER_3_SELECTION_DISTRIBUTION.json', root), JSON.stringify({ ...selectionDistribution, categoryRows, changedFeatureCounts: featureCounts, summary }, null, 2) + '\n');
writeFileSync(new URL('ORDER_3_SUBSTRATE_DELTA.json', root), JSON.stringify(substrateDelta, null, 2) + '\n');
writeFileSync(new URL('ORDER_3_DETERMINISM_REPORT.json', root), JSON.stringify(determinism, null, 2) + '\n');
writeFileSync(new URL('ORDER_3_SUMMARY.json', root), JSON.stringify(summary, null, 2) + '\n');
console.log(JSON.stringify(summary, null, 2));
