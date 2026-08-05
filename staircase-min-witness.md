# Minimal witnesses and the telescoping construction candidate

2026-08-05. Cardinality-bounded SAT over the orbit (0,0,e1,e1,e2,e2)
at n = 5: the minimum total off-diagonal weight of a 6-family is
EXACTLY 10 (SAT at 10, UNSAT at 9). Minimal witness (0-indexed,
edges listed; diagonals in pairs):

    M1 = {03, 23}          (diag 0)
    M2 = {14, 23}          (diag 0)      Delta1 = {03, 14}  (2 disjoint)
    M3 = {24}              (diag e0)
    M4 = {13, 24}          (diag e0)     Delta2 = {13}      (1 edge)
    M5 = {13, 14}          (diag e1)
    M6 = {03}              (diag e1)     Delta3 = {03,13,14} (path 4-1-3-0)

Hand-verified pair-sum expansion (against the pair-sum identity):
  pair1 = x1x2x4 + x0x2x3 + x0
  pair2 = x0x2x4 + x2x4 + x0 + 1
  pair3 = x1x2x4 + x2x4 + x0x2x4 + x0x2x3
Every monomial occurs exactly twice except the constant 1 from
pair 2's unmatched-vertex term (x0+1 diagonal entry against the
matched pair {2,4}). Total = 1.

Extrapolative pattern (construction candidate for r(n) <= 2*ceil(n/2)):
pairs with common diagonals 0, e1, ..., em; differences of increasing
matching complexity (single edge, 2-matchings, paths); bases chosen so
the generated sub-matching minors cancel in pairs across the family,
with exactly one surviving constant. n = 3 is the degenerate instance
(two single-edge differences, minors x0 and x0+1). Next steps:
minimal witnesses at n = 6 (zero-diag) and n = 7 for the pattern's
scaling; then attempt the general telescoping design.

Machine artifact: family_sat.py --maxweight (CardEnc.atmost).
