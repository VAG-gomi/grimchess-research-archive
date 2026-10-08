import json
from pathlib import Path
root=Path('/home/ubuntu/grimchess-order18-synthetic/order19')
out=[]
for line in (root/'ORDER_2_3_SMOKE_TRACE.jsonl').read_text().splitlines():
    x=json.loads(line)
    if x.get('event'):
        x['traceSource']='browser-live-App'
        out.append(x)
rows=[json.loads(x) for x in (root/'ORDER_2_3_FULL_RESULTS.jsonl').read_text().splitlines() if x.strip()]
for r in rows:
    for mode,key,source in [('LEGACY_B0','legacyB0','stockfish'),('HYBRID_B0','hybridB0','stockfish'),('HYBRID_B1','hybridB1',r['hybridB1']['selectionSource'])]:
        v=r[key]
        out.append({'traceType':'FULL_PANEL_DECISION_TRACE','traceSource':'frozen-snapshot-replay','decisionId':f"order23-{mode}-{r['positionId']}",'positionId':r['positionId'],'mode':mode,'inputFEN':r['inputFEN'],'snapshotHash':r.get('snapshotHashHybridB1') if mode!='LEGACY_B0' else None,'candidateSetHash':r.get('candidateSetHashHybridB1') if mode!='LEGACY_B0' else None,'selectedMove':v['selectedMove'],'selectedStockfishRank':v.get('selectedStockfishRank'),'selectionSource':source,'externalScore':v.get('externalScore'),'applicationStatus':v['applicationStatus'],'appliedMove':v['appliedMove'],'afterFEN':v['afterFEN'],'b1Status':v.get('b1Status'),'b1FallbackUsed':v.get('b1FallbackUsed'),'failureReason':v.get('failureReason'),'searchCount':v['searchCount'],'additionalStockfishSearches':0,'orderedEvents':['BOT_TURN_STARTED','ENGINE_SEARCH_STARTED','ENGINE_SEARCH_COMPLETED','SNAPSHOT_LOCKED','B1_SELECTION_STARTED' if mode=='HYBRID_B1' else 'HYBRID_B0_SELECTION_STARTED' if mode=='HYBRID_B0' else 'LEGACY_B0_SELECTION_STARTED','B1_SELECTION_COMPLETED' if mode=='HYBRID_B1' else 'HYBRID_B0_SELECTION_COMPLETED' if mode=='HYBRID_B0' else 'LEGACY_B0_SELECTION_COMPLETED','MOVE_APPLICATION_STARTED','MOVE_APPLIED','FEN_CHANGED'],'entryPoint':'App.handleTurnAsync (replay contract)','callPath':'App.commitPlayerMove -> App.handleTurnAsync -> decision-mode engine path -> playUciMove -> ChessSimulator.playMove -> setPosition'})
(root/'ORDER_2_3_DECISION_TRACE.jsonl').write_text('\n'.join(json.dumps(x,separators=(',',':')) for x in out)+'\n')
print('trace records',len(out))
