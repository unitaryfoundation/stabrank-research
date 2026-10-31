---
id: S0320
aliases: [S0320]
kind: theorem
title: c**/4 <= c* <= c**/2; chi(D^n_2) >= gamma(|A|,|B|) for every bipartition; chi(D^(2m)_2) <= 2 chi(D^m_2) + gamma(m,m)
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0309]
related: [S0348]
proofs: [writeup/series/06_second_layer.tex]
referees: [attacks/round36-referee/referee-N121.md]
superseded_by:
tags: [Dicke, W-state, layer-constant]
lean: partial: Dicke.Sym.Bipartite.gamma_le_dicke_two, Dicke.Sym.Bipartite.dicke_two_double_le (the two finite inequalities of prop:bipartite, gamma(a,b) <= chi(D^(a+b)_2) for the bipartition into the first a and the last b coordinates, and chi(D^(2m)_2) <= 2 chi(D^m_2) + gamma(m,m); the limits c**/4 <= c* <= c**/2 and general bipartitions are not formalized)
statement_sha: 9d4560bd74833287
---

## Statement

For every partition $\{1,\dots,n\}=A\sqcup B$ into nonempty sets, $\chi(D^n_2)\ge\gamma(|A|,|B|)$, and $\chi(D^{2m}_2)\le2\chi(D^m_2)+\gamma(m,m)$ for every $m\ge1$. Consequently $c^{**}/4\le c^*\le c^{**}/2$; in particular $c^*=0$ if and only if $c^{**}=0$, if and only if $\gamma(m,m)=o(m^2)$.

## Description

Note 6, Proposition 3 and Theorem 4. The bipartite restriction projects each side onto odd weight and restricts; the upper bound splits $K_{2m}$ into two $K_m$ and one $K_{m,m}$. So the second-layer constant is quadratic if and only if two copies of the $W$ state have quadratic rank, which is why the program's exact computations ([[S0321]] to [[S0325]]) and the open questions [[S0336]], [[S0338]], [[S0339]] are about $\gamma(a,b)$.

## Evidence

`writeup/series/06_second_layer.tex` (Proposition 3, Theorem 4).

## History

- 2026-10-02 card created from Note 6 of the Dicke series.
- 2026-10-05 Lean (`lean/Dicke/Sym/Bipartite.lean`): `gamma_le_dicke_two` (`Pi^-_{Z_L} Pi^-_{Z_R} delta_{a+b,2} = W_a (x) W_b`, then projection monotonicity) and `dicke_two_double_le` (the edge partition `delta_{2m,2} = delta_{m,2} (x) |0^m> + |0^m> (x) delta_{m,2} + W_m (x) W_m` and subadditivity); axioms audited in `lean/Dicke/Sym/Audit.lean`. `lean:` field added (partial: finite inequalities only).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N121.md`): Correct. Bipartite projection, three-part edge split, $K_{ab,ab}$ tiling and the remainder-star estimate all check; the sandwich and the $o(m^2)$ equivalence follow through [[S0309]]. |
