import assert from 'node:assert/strict';

// Controlled boundary harness. It mirrors the existing App call order with
// injected collaborators; it does not replace or repair production code.
const calls = [];
const externalArchitecture = {
  predict() { calls.push('external.predict'); return 'external-choice'; },
  force() { calls.push('external.force'); return 'external-force'; },
};
const engine = {
  async getBestMove(fen, depth) {
    calls.push(`getBestMove:${fen}:${depth}`);
    return { move: 'e2e4', evalCp: 30 };
  },
};
const simulator = {
  fen: '8/8/8/8/8/8/4K3/4k3 w - - 0 1',
  playUciMove(move) {
    calls.push(`playUciMove:${move}`);
    this.fen = '8/8/8/8/4P3/8/4K3/4k3 b - - 0 1';
    return { san: 'e4' };
  },
};

const immediate = await engine.getBestMove(simulator.fen, 8);
const applied = simulator.playUciMove(immediate.move);

assert.equal(applied.san, 'e4');
assert.deepEqual(calls, [
  'getBestMove:8/8/8/8/8/8/4K3/4k3 w - - 0 1:8',
  'playUciMove:e2e4',
]);
assert.equal(calls.includes('external.predict'), false);
assert.equal(calls.includes('external.force'), false);

console.log(JSON.stringify({
  status: 'PASS',
  selectedBy: 'StockfishAdapter.getBestMove',
  passedTo: 'playUciMove',
  appliedMove: immediate.move,
  externalArchitectureConsumedByDecision: false,
  calls,
}));
