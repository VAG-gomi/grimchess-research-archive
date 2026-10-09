// Order 7 — PredictionMapCandidateSelector (new construction, identifier PM-HYBRID-001 component)
// Contract: PredictionSnapshot -> selected existing candidate.
// Deterministic ordering: (1) highest PredictionMap probability,
// (2) lower original Stockfish rank, (3) lexical UCI order.
// Validates candidate membership against the immutable input snapshot.
// Rejects malformed or empty candidate sets explicitly.
// Contains no chess heuristics, no B1 scores, no extra evaluations.

export function selectCandidate(predictionSnapshot, rankByUci, inputUcis) {
  const cands = predictionSnapshot?.candidates;
  if (!Array.isArray(cands) || cands.length === 0) {
    throw new Error('PredictionMapCandidateSelector: empty or malformed candidate set');
  }
  if (!(inputUcis instanceof Set) || inputUcis.size === 0) {
    throw new Error('PredictionMapCandidateSelector: empty input snapshot membership set');
  }
  for (const c of cands) {
    if (typeof c.uci !== 'string' || typeof c.probability !== 'number' || !Number.isFinite(c.probability)) {
      throw new Error('PredictionMapCandidateSelector: malformed candidate entry');
    }
    if (!inputUcis.has(c.uci)) {
      throw new Error(`PredictionMapCandidateSelector: candidate ${c.uci} not in input snapshot`);
    }
  }
  const ranked = [...cands].sort((a, b) => {
    if (b.probability !== a.probability) return b.probability - a.probability;
    const ra = rankByUci.get(a.uci);
    const rb = rankByUci.get(b.uci);
    if (ra !== rb) return ra - rb;
    return a.uci < b.uci ? -1 : a.uci > b.uci ? 1 : 0;
  });
  // Tie detection: maximal probability shared by >1 candidate (exact float equality).
  const topP = ranked[0].probability;
  const tied = ranked.filter((c) => c.probability === topP).map((c) => c.uci);
  return {
    selectedUci: ranked[0].uci,
    selectedProbability: ranked[0].probability,
    rankingOrder: ranked.map((c) => c.uci),
    tieAtTop: tied.length > 1,
    tiedUcis: tied,
    tieBreakRule: tied.length > 1 ? 'stockfish-rank-then-lexical-uci' : 'none-needed',
  };
}
