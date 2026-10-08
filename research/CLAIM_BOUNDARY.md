# Claim Boundary

## VERIFIED

- B1 is external to Stockfish.
- B1 uses immutable candidates.
- B1 performs no additional Stockfish search.
- B1 deterministically changes candidate selection on the eligible panel.
- B1 reaches the actual App bot-turn path.
- B1's selected move reaches actual move application.
- Candidate membership and legality were preserved.
- Frozen Stockfish assets were not modified.
- Historical modules were not proven to control the immediate move.

## OBSERVED

- B1 intervention rate: 32.0% on 75 eligible positions.
- Order 4 bestmove agreement: 65.3% B1 versus 80.0% B0.
- Negative mean CP delta on changed CP/CP positions in Order 4.1.
- Component-specific ablation effects in Order 5.

## NOT ESTABLISHED

- Improved chess strength, Elo, or superiority over Stockfish.
- Historical F1 runtime equivalence.
- Historical NNUE network identity.
- Modern-model equivalence.
- AGI or biological/dolphin equivalence.
- Game-level performance.

All observations remain substrate-relative and bounded by the stated panels and protocols.
