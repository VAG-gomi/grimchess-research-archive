const fs=require('fs'), path=require('path'), crypto=require('crypto');
const {Chess}=require('/home/ubuntu/grimchess-order18-synthetic/src/node_modules/chess.js');
const root=__dirname;
const panel=fs.readFileSync(path.join(root,'RUNTIME_ELIGIBLE_PANEL.jsonl'),'utf8').trim().split('\n').map(JSON.parse);
const variantDir=path.join(root,'order5_variants');
const weights={capture:.30,promotion:.50,check:.25,castle:.10,centralDestination:.05,development:.03};
const variants={
 'B1-ABL-CAPTURE-001':require(path.join(variantDir,'B1-ABL-CAPTURE-001.js')),
 'B1-ABL-PROMOTION-001':require(path.join(variantDir,'B1-ABL-PROMOTION-001.js')),
 'B1-ABL-CHECK-001':require(path.join(variantDir,'B1-ABL-CHECK-001.js')),
 'B1-ABL-CASTLE-001':require(path.join(variantDir,'B1-ABL-CASTLE-001.js')),
 'B1-ABL-CENTRAL-001':require(path.join(variantDir,'B1-ABL-CENTRAL-001.js')),
 'B1-ABL-DEVELOPMENT-001':require(path.join(variantDir,'B1-ABL-DEVELOPMENT-001.js')),
};
function central(uci){const file=uci.charCodeAt(2)-97, rank=Number(uci[3]);return (file===3||file===4)&&(rank===3||rank===4);}
function moveFor(game,uci){return game.moves({verbose:true}).find(m=>`${m.from}${m.to}${m.promotion||''}`===uci)||null;}
function score(game,cand,w){const m=moveFor(game,cand.uci);if(!m) throw new Error(`${cand.uci} illegal at ${game.fen()}`);const comps={capture:m.captured?w.capture:0,promotion:m.promotion?w.promotion:0,check:/[+#]$/.test(m.san)?w.check:0,castle:(m.san==='O-O'||m.san==='O-O-O')?w.castle:0,centralDestination:central(cand.uci)?w.centralDestination:0,development:(m.piece==='n'||m.piece==='b')&&!m.captured&&!m.promotion?w.development:0};const externalScore=Object.values(comps).reduce((a,b)=>a+b,0);return {uci:cand.uci,stockfishRank:cand.stockfishRank,externalScore,components:comps,san:m.san};}
function select(row,w){const game=new Chess(row.fen);const scores=row.candidates.map(c=>score(game,c,w));const ranking=[...scores].sort((a,b)=>b.externalScore-a.externalScore||a.stockfishRank-b.stockfishRank||a.uci.localeCompare(b.uci));return {scores,ranking,selected:ranking[0]};}
function run(runNumber){const out=[];for(const row of panel){const original=select(row,weights);for(const [variantId,w] of Object.entries(variants)){const abl=select(row,w);const b0=row.candidates[0].uci;const originalRank=original.ranking.findIndex(x=>x.uci===original.selected.uci)+1;const ablRank=abl.ranking.findIndex(x=>x.uci===abl.selected.uci)+1;const b0Score=original.scores.find(x=>x.uci===b0);const b1Score=original.selected;const ablSelected=abl.selected;out.push({runNumber,positionId:row.positionId,fen:row.fen,candidateSnapshotHash:row.frozenCandidateSnapshotHash,variantId,B0Candidate:b0,B1FrozenCandidate:original.selected.uci,ablationCandidate:abl.selected.uci,B0ExternalScore:b0Score.externalScore,B1OriginalScore:b1Score.externalScore,ablationSelectedScore:ablSelected.externalScore,ablationSelectedComponents:ablSelected.components,originalB1Rank:originalRank,ablationRank:ablRank,ablationEqualsB1:abl.selected.uci===original.selected.uci,ablationEqualsB0:abl.selected.uci===b0,ablationDiffersB1:abl.selected.uci!==original.selected.uci,ablationDiffersB0:abl.selected.uci!==b0,ablationSelectionRank:ablRank,ablationAllScores:abl.scores,originalB1AllScores:original.scores,additionalCandidateGenerationSearches:0});}}
return out;}
const a=run(1),b=run(2);for(const r of a.concat(b)){r.originalB1StockfishRank=r.originalB1AllScores.find(x=>x.uci===r.B1FrozenCandidate).stockfishRank;r.ablationSelectedStockfishRank=r.ablationAllScores.find(x=>x.uci===r.ablationCandidate).stockfishRank;}fs.writeFileSync(path.join(root,'ORDER_5_ABLATION_RESULTS.jsonl'),a.map(JSON.stringify).join('\n')+'\n');
const canon=x=>x.map(r=>JSON.stringify({...r,runNumber:undefined})).join('\n');
const compare=a.map((r,i)=>JSON.stringify({...r,runNumber:undefined})===JSON.stringify({...b[i],runNumber:undefined}));
const effects={};for(const variantId of Object.keys(variants)){const rows=a.filter(x=>x.variantId===variantId);effects[variantId]={positions:rows.length,ablationEqualsB1:rows.filter(x=>x.ablationEqualsB1).length,ablationEqualsB0:rows.filter(x=>x.ablationEqualsB0).length,ablationDiffersB1:rows.filter(x=>x.ablationDiffersB1).length,ablationDiffersB0:rows.filter(x=>x.ablationDiffersB0).length,rank1:rows.filter(x=>x.ablationSelectedStockfishRank===1).length,rank2:rows.filter(x=>x.ablationSelectedStockfishRank===2).length,rank3:rows.filter(x=>x.ablationSelectedStockfishRank===3).length,affectedPositions:rows.filter(x=>x.ablationDiffersB1).length,featureInterventionRate:rows.filter(x=>x.ablationDiffersB1).length/rows.length,deterministic:compare.filter((ok,i)=>a[i].variantId===variantId&&ok).length===rows.length};}
fs.writeFileSync(path.join(root,'ORDER_5_FEATURE_EFFECTS.json'),JSON.stringify({variants:effects,all450Deterministic:compare.every(Boolean),deterministicRecords:compare.filter(Boolean).length,totalRecords:compare.length},null,2)+'\n');
fs.writeFileSync(path.join(root,'ORDER_5_ABLATION_RESULTS_RUN2.jsonl'),b.map(JSON.stringify).join('\n')+'\n');
console.log(JSON.stringify({records:a.length,deterministic:compare.filter(Boolean).length,total:compare.length,effects},null,2));
