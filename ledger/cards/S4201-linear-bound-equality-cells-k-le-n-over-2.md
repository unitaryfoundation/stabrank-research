---
id: S4201
aliases: [S4201]
kind: theorem
title: chi(D^n_k) = ceil((n-k+1)/2) exactly at k = 1 and the six cells (4,2), (5,2), (6,2), (6,3), (7,3), (8,4) among the cells with 1 <= k <= n/2 and n - k <= 7
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0004, S0311, S0314, S0371, S0328]
assumes: []
concludes: []
related: [S0349]
proofs: [writeup/series/06h_symmetries_and_tightness.tex, attacks/round36-referee/referee-N44.md]
referees: [attacks/round36-referee/referee-N49.md]
superseded_by:
tags: [Dicke, exact-values, symmetry]
lean: partial: Dicke.W.Pairing.w_theorem, Dicke.W.Lower.dicke_linear_lower, Dicke.DickeD42Rank2.dicke_4_2_stabRankP_le_two, Dicke.DickeD52Rank2.dicke_5_2_stabRankP_le_two, Dicke.DickeD63Rank2.dicke_6_3_stabRankP_le_two, Dicke.DickeD62Rank3.dicke_6_2_stabRankP_le_three, Dicke.DickeD73Rank3.dicke_7_3_stabRankP_le_three, Dicke.DickeD84Rank3.dicke_8_4_stabRankP_le_three (equality at k = 1 for every n, by w_theorem, and at the six cells, by dicke_linear_lower and the six witness theorems; the strictness at the fifteen cells with 2 <= k <= n/2 and 5 <= n - k <= 7 rests on S0328 and the certificates and is not formalized)
statement_sha: dc547feb1007d3eb
---

## Statement

Among the cells $(n,k)$ with $1\le k\le n/2$ and $n-k\le7$, equality $\chi(D^n_k)=\lceil(n-k+1)/2\rceil$ holds exactly at $k=1$ and at $(4,2)$, $(5,2)$, $(6,2)$, $(6,3)$, $(7,3)$, $(8,4)$; at the fifteen cells with $2\le k\le n/2$ and $5\le n-k\le7$ the bound is strict by at least one.

## Description

Successor of [[S0349]], which dropped the hypothesis $k\le n/2$ that opens Note 6h Theorem 3. Without it "exactly" fails: $\chi(D^2_2)=1$ and $\chi(D^5_3)=2$ are equalities at unlisted cells, and "the fifteen cells" are infinitely many, e.g. $(20,15)$. The extra equality cells with $k>n/2$ and $n-k\le7$ are exactly $(k,k)$, $k\ge2$, and $(5,3)$ (referee N44). The strictness itself needs no $k\le n/2$: every cell with $k\ge2$, $5\le n-k\le7$ has $\chi\ge5>L$.

Note 6h, Theorem 3. The strict cells slice down to $(7,2)$, where [[S0328]] gives $5>4$. Theorem 1 of the same note (not carded): the Clifford symmetry group of a target permutes its optimal decompositions; Pauli and $(\mathbb 1+iP)/\sqrt2$ symmetries fix every term, qubit transpositions in general do not (the transposition $(13)$ on $W_4$), matchings of $W_{2m}$ form one $S_{2m}$-orbit. Corollary 2: the unique decompositions at $(5,2)$, $(6,2)$, $(7,3)$, $(8,4)$ are invariant under all symmetries, and for $n\ge5$ either every optimal decomposition of $D^n_k$ is $A_n$-invariant or there are at least $n$ of them.

## Evidence

`writeup/series/06h_symmetries_and_tightness.tex` (Theorems 1 and 3, Corollary 2). Referee check: `attacks/round36-referee/referee-N44.md` (the six identities at each weight, term counts $2,2,3,2,3,3$, the cells with $n-k\le4$, the slices). Lean as in S0349: equality cells by `Dicke.W.Lower.dicke_linear_lower` against the witness theorems of `lean/Dicke/Dicke*Rank*.lean`, the row $k=1$ by `Dicke.W.Pairing.w_theorem`.

## History

- 2026-10-30 created in round 36 by agent Y4 as the successor of [[S0349]] (`attacks/round36-referee/Y4-report.md`).
- 2026-10-30 Round 36: successor of S0349 with the hypothesis $k\le n/2$ of Note 6h restored; see attacks/round36-referee/Y4-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N49.md`): Correct. Six identities checked at each weight, term counts equal $L$, the cell list is complete, the fifteen cells slice to $(7,2)$. Strictness rests on S0328, which is in `uses`. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
