---
id: S0349
aliases: [S0349]
kind: theorem
title: chi(D^n_k) = ceil((n-k+1)/2) exactly at k = 1 and the six cells (4,2), (5,2), (6,2), (6,3), (7,3), (8,4) among n - k <= 7
status: refuted
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0311, S0314, S0371, S0328]
related: [S4201]
proofs: [writeup/series/06h_symmetries_and_tightness.tex, attacks/dicke-program/proofs/strengthenings.tex]
referees: []
superseded_by: S4201
tags: [Dicke, exact-values, symmetry]
lean: partial: Dicke.W.Pairing.w_theorem, Dicke.W.Lower.dicke_linear_lower, Dicke.DickeD42Rank2.dicke_4_2_stabRankP_le_two, Dicke.DickeD52Rank2.dicke_5_2_stabRankP_le_two, Dicke.DickeD63Rank2.dicke_6_3_stabRankP_le_two, Dicke.DickeD62Rank3.dicke_6_2_stabRankP_le_three, Dicke.DickeD73Rank3.dicke_7_3_stabRankP_le_three, Dicke.DickeD84Rank3.dicke_8_4_stabRankP_le_three (equality at k = 1 for every n, by w_theorem, and at the six cells, by dicke_linear_lower and the six witness theorems; the strictness at the fifteen cells with k >= 2 and 5 <= n - k <= 7 rests on S0328 and the certificates and is not formalized)
statement_sha: e67acbfef9b4f3ce
---

## Statement

Among the cells $(n,k)$ with $k\ge1$ and $n-k\le7$, equality $\chi(D^n_k)=\lceil(n-k+1)/2\rceil$ holds exactly at $k=1$ and at $(4,2)$, $(5,2)$, $(6,2)$, $(6,3)$, $(7,3)$, $(8,4)$; at the fifteen cells with $k\ge2$ and $5\le n-k\le7$ the bound is strict by at least one.

## Description

Note 6h, Theorem 3. The strict cells slice down to $(7,2)$, where [[S0328]] gives $5>4$. Theorem 1 of the same note (not carded): the Clifford symmetry group of a target permutes its optimal decompositions; Pauli and $(\mathbb 1+iP)/\sqrt2$ symmetries fix every term, qubit transpositions in general do not (the transposition $(13)$ on $W_4$), matchings of $W_{2m}$ form one $S_{2m}$-orbit. Corollary 2: the unique decompositions at $(5,2)$, $(6,2)$, $(7,3)$, $(8,4)$ are invariant under all symmetries, and for $n\ge5$ either every optimal decomposition of $D^n_k$ is $A_n$-invariant or there are at least $n$ of them.

## Evidence

`writeup/series/06h_symmetries_and_tightness.tex` (Theorems 1 and 3, Corollary 2); source `attacks/dicke-program/proofs/strengthenings.tex`.

Lean (2026-10-05): the equality cells are closed in Lean by `Dicke.W.Lower.dicke_linear_lower` (lower bound) against the witness theorems of `lean/Dicke/Dicke*Rank*.lean` (upper bound), and the row k = 1 by `Dicke.W.Pairing.w_theorem`; axioms audited in `lean/Dicke/W/Audit.lean` (propext, Classical.choice, Quot.sound only), axioms audited in `lean/Dicke/Audit.lean` (propext, Classical.choice, Quot.sound only).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N44.md`, under this card.

## History

- 2026-10-02 card created from Note 6h of the Dicke series.
- 2026-10-04 `uses`: [[S0327]] replaced by [[S0371]] (S0327 deprecated and superseded by S0371 after the paper review of issue 1; the facts used here are unchanged).
- 2026-10-05 `lean:` field added (partial).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N44.md`): Wrong. Card drops Note 6h's hypothesis $k\le n/2$. Equality also holds at $(2,2)$ and $(5,3)$, unlisted; "the fifteen cells" are infinitely many without it. True with $k\le n/2$. |
- 2026-10-30 Round 36: Wrong (attacks/round36-referee/referee-N44.md): the card dropped $k\le n/2$; $(2,2)$ and $(5,3)$ are unlisted equality cells. True form is S4201; see attacks/round36-referee/Y4-report.md.
