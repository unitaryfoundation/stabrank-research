---
id: S0714
aliases: [S0714]
kind: proposition
title: atom-flat enlargement - adding flats partitioning the atoms of V makes all of L_V stabilizer-integral
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0541, S0710]
assumes: []
concludes: []
related: [S0500, S0544, S0715, S0743]
proofs: [attacks/round29-depth/05-gap-lemma.md]
referees: [attacks/round29-depth/13-referee-05.md]
superseded_by:
tags: [lattice, enlargement, relaxed, atoms]
lean:
statement_sha: e73a58d9c41a0eb8
---

## Statement

Let $V$ be stabilizer-spanned with atoms $\mathcal A(V)$ ([[S0541]]), and for each atom $F$ inside the support of $V$ let $F=F_1\sqcup\dots\sqcup F_{p}$ be a partition into flats, or more generally let $\mathbf 1_F\in L_S(E_F)$ for a stabilizer-spanned $E_F$. Then with $E=\sum_FE_F$, $L_V\subseteq L_S(V+E)$, i.e. $r(V,V+E)=0$ ([[S0710]]); with flat partitions, $\dim E\le\sum_Fp(F)$.

## Description

Every element of $L_V$ is atom-constant with values in $R$, hence an $R$-combination of atom indicators. This is candidate (d) of round 29 route 05 in relaxed form: the depth of a span disappears once one can afford the flat-partition number of its atoms (or any shallow representation of each atom indicator; e.g. for a two-strand chain the one non-flat atom $N_0$ is $u^0$ minus two flats, [[S0715]]). It is useless for the layer, whose indicator needs at least $\binom nk/2^k$ flats, consistent with route 07's S0740. Atoms that are quadric level sets in large flats are where it fails to be polynomial.

## Evidence

`attacks/round29-depth/05-gap-lemma.md` Section 9, test (d) relaxed.

## History

- 2026-10-10 created and proved in round 29 by route 05.
- 2026-10-10 refereed Correct by round 29 route 13 (`attacks/round29-depth/13-referee-05.md` Section 7): atom-constancy with $R$ values and the decomposition into atom indicators re-derived; the Description's count $p(\Lambda_k)\ge\binom nk/2^k$ checked (a flat inside a weight-$k$ sphere has dimension $\le k$). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
