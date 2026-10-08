import { Chess, type Move } from 'chess.js';

export interface SnapshotCandidate {
  uci: string;
  stockfishRank: number;
  scoreType: 'cp' | 'mate' | null;
  score: number | null;
  pv: string[];
}

export interface ImmutableCandidateSnapshot {
  positionId: string;
  fen: string;
  searchId: string;
  depthRequested: number;
  depthActual: number;
  multiPv: number;
  rawUciOutput: string;
  candidates: readonly SnapshotCandidate[];
  engineOptionState: readonly unknown[];
  capturedAt: string;
  captureBasis: string;
  responseTimeMs: number | null;
  nodes: number | null;
  nps: number | null;
  seldepth: number | null;
  workerSessionIdentifier: string;
}

export interface ExternalScoreComponents {
  capture: number;
  promotion: number;
  check: number;
  castle: number;
  centralDestination: number;
  development: number;
}

export interface ExternalCandidateScore {
  uci: string;
  stockfishRank: number;
  externalScore: number;
  components: ExternalScoreComponents;
}

export interface GrimHybridSelection {
  b1Status: 'SELECTED' | 'FAILED';
  b1Move: string | null;
  b1FallbackUsed: boolean;
  selectionSource: 'grim-hybrid' | 'b0-fallback';
  b1Scores: ExternalCandidateScore[];
  b1Ranking: ExternalCandidateScore[];
  b1MoveWasCandidate: boolean;
  b1MoveWasLegal: boolean;
  failureReason: string | null;
  scoringTimeMs: number;
  selectionTimeMs: number;
}

const EXTERNAL_WEIGHTS = {
  capture: 0.30,
  promotion: 0.50,
  check: 0.25,
  castle: 0.10,
  centralDestination: 0.05,
  development: 0.03,
} as const;

function parseUci(uci: string): { from: string; to: string; promotion?: 'q' | 'r' | 'b' | 'n' } | null {
  const match = /^([a-h][1-8])([a-h][1-8])([qrbn])?$/.exec(uci);
  if (!match) return null;
  return { from: match[1], to: match[2], promotion: match[3] as 'q' | 'r' | 'b' | 'n' | undefined };
}

function moveUci(move: Move): string {
  return `${move.from}${move.to}${move.promotion ?? ''}`;
}

function legalMoveFor(game: Chess, uci: string): Move | null {
  const parsed = parseUci(uci);
  if (!parsed) return null;
  return game.moves({ verbose: true }).find((move) => moveUci(move) === uci) ?? null;
}

function isCentralDestination(uci: string): boolean {
  const file = uci.charCodeAt(2) - 'a'.charCodeAt(0);
  const rank = Number(uci[3]);
  return (file === 3 || file === 4) && (rank === 3 || rank === 4);
}

function scoreMove(move: Move, uci: string): ExternalCandidateScore['components'] {
  return {
    capture: move.captured ? EXTERNAL_WEIGHTS.capture : 0,
    promotion: move.promotion ? EXTERNAL_WEIGHTS.promotion : 0,
    check: /[+#]$/.test(move.san) ? EXTERNAL_WEIGHTS.check : 0,
    castle: move.san === 'O-O' || move.san === 'O-O-O' ? EXTERNAL_WEIGHTS.castle : 0,
    centralDestination: isCentralDestination(uci) ? EXTERNAL_WEIGHTS.centralDestination : 0,
    development: (move.piece === 'n' || move.piece === 'b') && !move.captured && !move.promotion
      ? EXTERNAL_WEIGHTS.development : 0,
  };
}

function total(components: ExternalScoreComponents): number {
  return Object.values(components).reduce((sum, value) => sum + value, 0);
}

function compareScores(a: ExternalCandidateScore, b: ExternalCandidateScore): number {
  return b.externalScore - a.externalScore
    || a.stockfishRank - b.stockfishRank
    || a.uci.localeCompare(b.uci);
}

function validateSnapshot(snapshot: ImmutableCandidateSnapshot): string | null {
  if (!snapshot.positionId || !snapshot.fen || !snapshot.searchId) return 'snapshot metadata is incomplete';
  if (!Number.isInteger(snapshot.depthRequested) || !Number.isInteger(snapshot.depthActual)) return 'snapshot depth metadata is invalid';
  if (!Array.isArray(snapshot.candidates) || snapshot.candidates.length === 0) return 'snapshot has no candidates';
  for (const candidate of snapshot.candidates) {
    if (!candidate || !parseUci(candidate.uci)) return `malformed candidate UCI: ${candidate?.uci ?? 'missing'}`;
    if (!Number.isInteger(candidate.stockfishRank) || candidate.stockfishRank < 1) return `invalid Stockfish rank for ${candidate.uci}`;
    if (!Array.isArray(candidate.pv)) return `invalid PV for ${candidate.uci}`;
  }
  return null;
}

export class GrimHybridSelector {
  /**
   * Snapshot-only selector. It imports chess.js for legality and move metadata,
   * but has no Stockfish, adapter, worker, or engine-search dependency.
   */
  select(snapshot: ImmutableCandidateSnapshot): GrimHybridSelection {
    const selectionStart = performance.now();
    const invalidReason = validateSnapshot(snapshot);
    if (invalidReason) return this.failed(snapshot, invalidReason, 0, performance.now() - selectionStart);

    let game: Chess;
    try {
      game = new Chess(snapshot.fen);
    } catch (error) {
      return this.failed(snapshot, `invalid FEN: ${error instanceof Error ? error.message : String(error)}`, 0, performance.now() - selectionStart);
    }

    const scored: ExternalCandidateScore[] = [];
    const scoringStart = performance.now();
    for (const candidate of snapshot.candidates) {
      const move = legalMoveFor(game, candidate.uci);
      if (!move) return this.failed(snapshot, `candidate is not legal in snapshot FEN: ${candidate.uci}`, performance.now() - scoringStart, performance.now() - selectionStart);
      const components = scoreMove(move, candidate.uci);
      scored.push({ uci: candidate.uci, stockfishRank: candidate.stockfishRank, externalScore: total(components), components });
    }
    const scoringTimeMs = performance.now() - scoringStart;
    const ranking = [...scored].sort(compareScores);
    const selected = ranking[0];
    const selectedMove = selected?.uci ?? null;
    const legalSelected = selectedMove !== null && legalMoveFor(game, selectedMove) !== null;
    if (!selected || !legalSelected) return this.failed(snapshot, 'no valid externally scored legal candidate', scoringTimeMs, performance.now() - selectionStart);

    return {
      b1Status: 'SELECTED', b1Move: selectedMove, b1FallbackUsed: false, selectionSource: 'grim-hybrid',
      b1Scores: scored, b1Ranking: ranking, b1MoveWasCandidate: true, b1MoveWasLegal: true,
      failureReason: null, scoringTimeMs, selectionTimeMs: performance.now() - selectionStart,
    };
  }

  private failed(snapshot: ImmutableCandidateSnapshot, reason: string, scoringTimeMs: number, selectionTimeMs: number): GrimHybridSelection {
    const fallbackMove = snapshot.candidates?.[0]?.uci ?? null;
    return {
      b1Status: 'FAILED', b1Move: fallbackMove, b1FallbackUsed: fallbackMove !== null,
      selectionSource: 'b0-fallback', b1Scores: [], b1Ranking: [],
      b1MoveWasCandidate: fallbackMove !== null, b1MoveWasLegal: false,
      failureReason: reason, scoringTimeMs, selectionTimeMs,
    };
  }
}
