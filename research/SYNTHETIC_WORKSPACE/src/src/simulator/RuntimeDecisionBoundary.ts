import { ChessSimulator } from './ChessSimulator';
import type { Square } from 'chess.js';
import { GrimHybridSelector, type ImmutableCandidateSnapshot } from './GrimHybridSelector';

export type RuntimeDecisionMode = 'B0' | 'B1';
export type RuntimeTraceStage =
  | 'ENGINE_SEARCH_COMPLETED'
  | 'SNAPSHOT_LOCKED'
  | 'B0_OR_B1_SELECTION'
  | 'SELECTION_RETURNED'
  | 'MOVE_APPLICATION'
  | 'FEN_CHANGED';

export interface RuntimeTraceEvent {
  sequence: number;
  stage: RuntimeTraceStage;
  timestamp: number;
  payload: Record<string, unknown>;
}

export interface RuntimeDecisionTrace {
  decisionId: string;
  positionId: string;
  mode: RuntimeDecisionMode;
  inputFEN: string;
  snapshotHash: string;
  candidateSetHash: string;
  selectedMove: string | null;
  selectedStockfishRank: number | null;
  selectionSource: 'stockfish' | 'grim-hybrid' | 'b0-fallback';
  externalScore: number | null;
  moveApplicationStarted: boolean;
  moveApplied: boolean;
  fenAfterMove: string;
  moveApplicationFailureReason: string | null;
  b1Status: 'SELECTED' | 'FAILED' | null;
  b1FallbackUsed: boolean | null;
  failureReason: string | null;
  stockfishSearchCount: number;
  additionalStockfishSearches: number;
  eventOrder: RuntimeTraceStage[];
  events: RuntimeTraceEvent[];
}

export interface RuntimeDecisionResult {
  trace: RuntimeDecisionTrace;
  appliedMove: string | null;
  simulator: ChessSimulator;
}

function canonical(value: unknown): string {
  if (Array.isArray(value)) return `[${value.map(canonical).join(',')}]`;
  if (value && typeof value === 'object') {
    const record = value as Record<string, unknown>;
    return `{${Object.keys(record).sort().map((key) => `${JSON.stringify(key)}:${canonical(record[key])}`).join(',')}}`;
  }
  return JSON.stringify(value);
}

function identityHash(value: string): string {
  // Browser-compatible deterministic digest is supplied by the integration runner.
  // The runtime exposes canonical identity; the runner adds SHA-256 for the artifact trace.
  return value;
}

function parseUci(uci: string): { from: Square; to: Square; promotion?: 'q' | 'r' | 'b' | 'n' } | null {
  const match = /^([a-h][1-8])([a-h][1-8])([qrbn])?$/.exec(uci);
  if (!match) return null;
  return { from: match[1] as Square, to: match[2] as Square, promotion: match[3] as 'q' | 'r' | 'b' | 'n' | undefined };
}

export class RuntimeDecisionBoundary {
  constructor(private readonly b1Selector = new GrimHybridSelector(), private readonly hashFn: (value: string) => string = identityHash) {}

  run(snapshot: ImmutableCandidateSnapshot, mode: RuntimeDecisionMode, decisionId: string, simulator = new ChessSimulator(snapshot.fen)): RuntimeDecisionResult {
    const events: RuntimeTraceEvent[] = [];
    const emit = (stage: RuntimeTraceStage, payload: Record<string, unknown>) => {
      events.push({ sequence: events.length + 1, stage, timestamp: Date.now(), payload });
    };
    const inputFEN = simulator.fen;
    const snapshotIdentity = canonical(snapshot);
    const candidateSetIdentity = canonical(snapshot.candidates);
    const snapshotHash = this.hashFn(snapshotIdentity);
    const candidateSetHash = this.hashFn(candidateSetIdentity);
    const b0Move = snapshot.candidates[0]?.uci ?? null;

    emit('ENGINE_SEARCH_COMPLETED', { searchCount: 1, requestedDepth: snapshot.depthRequested, actualDepth: snapshot.depthActual, multiPv: snapshot.multiPv });
    emit('SNAPSHOT_LOCKED', { snapshotHash, candidateSetHash, candidateCount: snapshot.candidates.length });

    let selectedMove: string | null = b0Move;
    let selectedRank = selectedMove ? snapshot.candidates.find((candidate) => candidate.uci === selectedMove)?.stockfishRank ?? null : null;
    let selectionSource: RuntimeDecisionTrace['selectionSource'] = 'stockfish';
    let externalScore: number | null = null;
    let b1Status: RuntimeDecisionTrace['b1Status'] = null;
    let b1FallbackUsed: boolean | null = null;
    let failureReason: string | null = null;

    emit('B0_OR_B1_SELECTION', { mode, b0Move, snapshotHash, candidateSetHash });
    if (mode === 'B1') {
      const b1 = this.b1Selector.select(snapshot);
      b1Status = b1.b1Status;
      b1FallbackUsed = b1.b1FallbackUsed;
      failureReason = b1.failureReason;
      selectedMove = b1.b1Move;
      selectionSource = b1.selectionSource;
      const selectedScore = b1.b1Scores.find((candidate) => candidate.uci === selectedMove);
      externalScore = selectedScore?.externalScore ?? null;
      selectedRank = selectedMove ? snapshot.candidates.find((candidate) => candidate.uci === selectedMove)?.stockfishRank ?? null : null;
    }
    emit('SELECTION_RETURNED', { selectedMove, selectedRank, selectionSource, externalScore, b1Status, b1FallbackUsed, failureReason });

    const moveApplicationStarted = true;
    emit('MOVE_APPLICATION', { started: true, selectedMove, selectionSource });
    const parsed = selectedMove ? parseUci(selectedMove) : null;
    const applicationFailureReason = !parsed
      ? 'invalid-uci-format'
      : simulator.isGameOver
        ? 'runtime-rejected-game-over-position'
        : null;
    const applied = parsed && !applicationFailureReason ? simulator.playMove(parsed.from, parsed.to, parsed.promotion) : null;
    const moveApplied = Boolean(applied);
    const fenAfterMove = simulator.fen;
    if (moveApplied) emit('FEN_CHANGED', { fenBefore: inputFEN, fenAfter: fenAfterMove, appliedMove: selectedMove });

    return {
      trace: {
        decisionId, positionId: snapshot.positionId, mode, inputFEN, snapshotHash, candidateSetHash,
        selectedMove, selectedStockfishRank: selectedRank, selectionSource, externalScore,
        moveApplicationStarted, moveApplied, fenAfterMove, moveApplicationFailureReason: moveApplied ? null : applicationFailureReason ?? 'runtime-rejected-illegal-move', b1Status, b1FallbackUsed, failureReason,
        stockfishSearchCount: 1, additionalStockfishSearches: 0,
        eventOrder: events.map((event) => event.stage), events,
      },
      appliedMove: applied ? selectedMove : null,
      simulator,
    };
  }
}
