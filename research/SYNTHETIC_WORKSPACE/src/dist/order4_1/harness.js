const status = document.querySelector('#status');
const log = x => { status.textContent = typeof x === 'string' ? x : JSON.stringify(x, null, 2); console.log(x); };
const ASSET='/stockfish/stockfish-nnue-16-single.js';
function command(w, cmd, done, timeout=90000) {
  if (!done) { w.postMessage(cmd); return Promise.resolve([]); }
  return new Promise((resolve,reject)=>{
    const lines=[]; const t=setTimeout(()=>{w.onmessage=null;reject(new Error('timeout '+cmd));},timeout);
    w.onmessage=e=>{const line=String(e.data);lines.push(line);if(done(line)){clearTimeout(t);w.onmessage=null;resolve(lines);}};
    w.onerror=e=>{clearTimeout(t);w.onmessage=null;reject(new Error(String(e.message||e)));}; w.postMessage(cmd);
  });
}
function parse(lines, row, side, runNumber) {
  const text=lines.join('\n'), infos=lines.filter(x=>x.startsWith('info '));
  const depths=infos.map(x=>+(x.match(/\bdepth\s+(\d+)/)?.[1]||0)).filter(Boolean);
  const last=infos.at(-1)||''; const sm=last.match(/score\s+(cp|mate)\s+(-?\d+)/); const bm=text.match(/bestmove\s+(\S+)/);
  return {positionId:row.positionId,fen:row.fen,selectedMove:row[side+'Move'],side,runNumber,referenceOnly:true,referenceDepth:16,searchmovesSupported:true,scoreType:sm?.[1]?.toUpperCase()||null,scoreValue:sm?+sm[2]:null,bestmove:bm?.[1]||null,searchState:{maxDepthObserved:Math.max(0,...depths),receivedInfoLines:infos.length,hasBestmove:!!bm,lastInfo:last},rawResponse:text};
}
async function evalOne(row,side,runNumber){const w=new Worker(ASSET);try{await command(w,'uci',x=>x.includes('uciok'));await command(w,'isready',x=>x.includes('readyok'));command(w,'setoption name MultiPV value 1');command(w,'setoption name Threads value 1');command(w,'position fen '+row.fen);const lines=await command(w,'go depth 16 searchmoves '+row[side+'Move'],x=>x.includes('bestmove'));return parse(lines,row,side,runNumber);}catch(e){return {positionId:row.positionId,fen:row.fen,selectedMove:row[side+'Move'],side,runNumber,referenceOnly:true,referenceDepth:16,searchmovesSupported:false,error:String(e),scoreType:null,scoreValue:null,bestmove:null,searchState:{hasBestmove:false}};}finally{w.terminate();}}
async function main(){const rows=await (await fetch('inputs.json')).json();const out=[];for(let i=0;i<rows.length;i++){for(const side of ['B0','B1'])for(let run=1;run<=2;run++){const r=await evalOne(rows[i],side,run);out.push(r);log(`Order 4.1 searchmoves depth16: ${out.length}/${rows.length*4} — ${r.positionId} ${side} run ${run} — ${r.scoreType||'ERR'} ${r.scoreValue??''}`);}}const blob=new Blob([out.map(JSON.stringify).join('\n')+'\n'],{type:'application/x-ndjson'});const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='order4_1_reference_runs.jsonl';a.click();log({complete:true,records:out.length,download:'order4_1_reference_runs.jsonl'});}main().catch(e=>log({error:String(e)}));
