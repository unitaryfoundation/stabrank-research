# staircase-r7: r(7) ≤ 8; status r(7) ∈ {4, 6, 8}

Same sanctioned campaign (2026-08-04). The linear formula predicts
r(7) = 8; the product bound only gave r(7) ≤ r(6)r(1) = 12.

## Upper bound: an explicit 8-family at n = 7

Diagonals (0, 0, e₁, e₁, e₂, e₂, e₃, e₃), continuing the paired
pattern of the n = 5 witness. Rows (position b of row a = M[a][b]):

    M₁ = 0101011 1000010 0000001 1000100 0001001 1100000 1010100
    M₂ = 0000001 0011001 0100110 0100100 0011001 0010000 1100100
    M₃ = 1110110 1001111 1001110 0110000 1110011 1110100 0100100
    M₄ = 1100000 1001110 0000011 0100000 0100011 0110100 0010100
    M₅ = 0111001 1101011 1001001 1110001 0000010 0100101 1111010
    M₆ = 0011000 0111101 1100101 1100001 0110010 0000101 0111010
    M₇ = 0001110 0010100 0111100 1010011 1110000 1001001 0001010
    M₈ = 0010011 0011000 1111010 0110011 0000000 1011001 1001010

Found by budgeted SAT over structured paired-diagonal candidates
(`machine/genconf7.py`, ANF table from `machine/anfgen.c`; the first
candidate (0,0,e₁,e₁,e₂,e₂,e₁+e₂,e₁+e₂) exhausted its conflict budget,
the second hit). Verified against Σ_i det(M_i + diag x) = 1 for all
128 x by two independent implementations.

## Lower bound status

- No 2-family (hand, any n ≥ 3).
- No 4-family: COMPLETE (2026-08-05). All 31 orbits dead, so
  r(7) >= 6 and r(7) in {6, 8}. Orbit 1
  (all-zero diagonals) dies analytically (odd alternating determinants
  make the top constraint 0 = 1 at the linear level). Orbits 2-8 are
  the two-pair patterns (0, 0, d, d), s = |d| = 1..7: killed by the
  pair-substituted affine method (`machine/kill4p.c`): setting
  M2 = M1 + U, M4 = M3 + U (forced by the pair constraints), each
  nonlinear constraint whose quadratic part cancels between pair
  members is re-extracted as an affine row; for every one of the 2^21
  candidate U (per orbit) the affine system is already inconsistent,
  so no enumeration is needed. The same holds at n = 5 (mirroring the
  hand proof of R5 §5) and at n = 4 the method reproduces the known
  count 129024 exactly. Conjecture: the (0,0,d,d) case dies at the
  substituted affine level for every odd n — a finite-looking hand
  theorem. The 23 generic orbits (free dimension 38) were exhausted by
  the sharded bitsliced-enumeration campaign on the remote box UNATCO
  (184 shards, ~2 days wall on 16 cores, owner authorized): zero
  solutions in every shard. Orbits 2-8 are additionally covered
  analytically by the pair rigidity theorem
  (staircase-pair-rigidity.md), proved after the campaign launched.
- No 6-family at n = 7 would give r(7) = 8; exhaustion is far out of
  reach (free dimension ~70). The budgeted SAT hunt over 62 structured
  paired-diagonal candidates CONCLUDED: 0 SAT, 5 proven UNSAT, 57
  budget-exhausted UNKNOWN. No 6-family found; consistent with
  r(7) = 8 but not a proof (budgeted, and the candidate list was not
  exhaustive over diagonal orbits).

## A doubling identity and what it does not give

For symmetric M over F₂, flipping one off-diagonal entry obeys the
exact identity

    det(M + E_ab + X) + det(M + X) = det((M + X)_{[n] \ {a,b}}),

(X = diag x; matchings through the pair {a,b} are exactly the toggled
terms). Consequence: if {C_j} is an N'-family on [n] \ {a,b}, the 2N'
matrices {C_j, C_j + E_ab} (zero-extended) form a 2N'-family at n, so
r(n) ≤ 2r(n−2). This reproves the product bound r(2)r(n−2) but with a
one-edge mechanism; the observed growth r(n) = 2⌈n/2⌉ is additive
(+2 per two coordinates), so the true construction must reuse pairs
across several difference-edges at once (the witnesses' diagonal pairs
(0,0), (e₁,e₁), ..., (e_m,e_m) at odd n are the visible trace).
Extracting that construction in closed form would settle
r(n) ≤ 2⌈n/2⌉ for all n. Open.

## Known values and predictions

    n     : 1  2  3  4  5  6  7
    r(n)  : 2  2  4  4  6  6  ∈{4,6,8} (linear formula: 8)

Next: (a) hand theorem "no 4-family for n ≥ 5"; (b) closed-form
2⌈n/2⌉-family construction; (c) if both land, r(7) = 8 reduces to the
6-family exclusion at n = 7, which needs the structural theorem rather
than enumeration. The staircase's value to the quasi-polynomial
program remains as stated in staircase-r6.md: linear r(n) caps this
route, so the growth must be sought in r_der / RELFAC.
