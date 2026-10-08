import { readFileSync, writeFileSync } from 'node:fs';
import { ChessSimulator } from '../src/src/simulator/ChessSimulator.ts';

const records = readFileSync(new URL('./candidate_snapshots.jsonl', import.meta.url), 'utf8').trim().split('\n').map(JSON.parse);
const eligibility = [];
const eligiblePanel = [];
for (const record of records) {
  const { candidateSnapshotHash, serializedSnapshotHash, snapshotHashBefore, snapshotHashAfter, snapshotImmutable, ...snapshot } = record;
  const simulator = new ChessSimulator(snapshot.fen);
  const terminalReason = simulator.isCheckmate ? 'checkmate' : simulator.isDraw ? 'draw' : simulator.isGameOver ? 'game-over' : null;
  const row = {
    positionId: snapshot.positionId, inputFEN: snapshot.fen, candidateSnapshotHash,
    classification: simulator.isGameOver ? 'TERMINAL_GAME_OVER' : 'RUNTIME_ELIGIBLE',
    terminalReason, initialIsGameOver: simulator.isGameOver, initialIsCheckmate: simulator.isCheckmate,
    initialIsDraw: simulator.isDraw, initialTurn: simulator.turn, moveCountBefore: simulator.moveCount,
    moveMadeForClassification: false,
  };
  eligibility.push(row);
  if (row.classification === 'RUNTIME_ELIGIBLE') eligiblePanel.push({ ...snapshot, frozenCandidateSnapshotHash: candidateSnapshotHash });
}
writeFileSync(new URL('./ORDER_2_2_PANEL_ELIGIBILITY.jsonl', import.meta.url), eligibility.map((row) => JSON.stringify(row)).join('\n') + '\n');
writeFileSync(new URL('./RUNTIME_ELIGIBLE_PANEL.jsonl', import.meta.url), eligiblePanel.map((row) => JSON.stringify(row)).join('\n') + '\n');
console.log(JSON.stringify({ total: eligibility.length, eligible: eligiblePanel.length, terminal: eligibility.length - eligiblePanel.length }, null, 2));
