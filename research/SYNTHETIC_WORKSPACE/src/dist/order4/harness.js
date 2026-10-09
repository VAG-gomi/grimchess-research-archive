const status = document.querySelector('#status');
const log = (x) => { status.textContent = typeof x === 'string' ? x : JSON.stringify(x, null, 2); console.log(x); };
const ASSET = '/stockfish/stockfish-nnue-16-single.js';

function parse(lines, requestedDepth, runNumber, positionId, fen, workerKind) {
  const text = lines.join('\n');
  const best = text.match(/bestmove\s+(\S+)/);
  const info = lines.filter(x => x.startsWith('info '));
  const depths = info.map(x => +(x.match(/\bdepth\s+(\d+)/)?.[1] || 0)).filter(Boolean);
  const last = info.at(-1) || '';
  const score = last.match(/score\s+(cp|mate)\s+(-?\d+)/);
  return {
    positionId, fen, runNumber, referenceOnly: true, referenceDepth: requestedDepth,
    workerKind, referenceBestMove: best?.[1] || null,
    scoreType: score?.[1] || null, score: score ? +score[2] : null,
    searchState: { receivedInfoLines: info.length, maxDepthObserved: Math.max(0, ...depths), hasBestmove: !!best, lastInfo: last },
    rawResponse: text,
  };
}
function command(worker, cmd, done) {
  if (!done) { worker.postMessage(cmd); return Promise.resolve(''); }
  return new Promise((resolve, reject) => {
    const lines = [];
    const timer = setTimeout(() => { worker.onmessage = null; reject(new Error('timeout '+cmd)); }, 90000);
    worker.onmessage = (e) => {
      const line = String(e.data); lines.push(line);
      if (done(line)) { clearTimeout(timer); worker.onmessage = null; resolve(lines); }
    };
    worker.onerror = (e) => { clearTimeout(timer); worker.onmessage = null; reject(new Error(String(e.message || e))); };
    worker.postMessage(cmd);
  });
}
async function runOne(row, runNumber) {
  const workerKind = runNumber === 1 ? 'fresh-worker-reference' : 'repeat-fresh-worker-reference';
  const w = new Worker(ASSET);
  try {
    await command(w, 'uci', x => x.includes('uciok'));
    await command(w, 'isready', x => x.includes('readyok'));
    await command(w, 'setoption name MultiPV value 1');
    await command(w, 'setoption name Threads value 1');
    await command(w, 'position fen ' + row.fen);
    const lines = await command(w, 'go depth 16', x => x.includes('bestmove'));
    return parse(lines, 16, runNumber, row.positionId, row.fen, workerKind);
  } catch (error) {
    return { positionId: row.positionId, fen: row.fen, runNumber, referenceOnly: true, referenceDepth: 16, workerKind, referenceBestMove: null, scoreType: null, score: null, searchState: { error: String(error), hasBestmove: false }, rawResponse: '' };
  } finally { w.terminate(); }
}
async function main() {
  const rows = await (await fetch('positions.json')).json();
  const results = [];
  for (let i = 0; i < rows.length; i++) {
    for (let run = 1; run <= 2; run++) {
      const result = await runOne(rows[i], run); results.push(result);
      log(`Order 4 reference-only depth16: ${results.length}/${rows.length*2} — ${rows[i].id} run ${run} — ${result.referenceBestMove || 'ERROR'}`);
    }
  }
  const blob = new Blob([results.map(x => JSON.stringify(x)).join('\n')+'\n'], {type:'application/x-ndjson'});
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'order4_reference_runs.jsonl'; a.click();
  log({complete:true, records:results.length, download:'order4_reference_runs.jsonl'});
}
main().catch(e => log({error:String(e)}));
