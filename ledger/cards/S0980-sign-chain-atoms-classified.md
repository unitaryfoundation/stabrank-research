---
id: S0980
aliases: [S0980]
kind: theorem
title: atoms of a sign chain - flat cells and one flat-complement per cell below the top, two quadric level sets per cell at the top
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0562, S0541, S0825]
related: [S0827, S0662, S0663, S0826, S0822]
proofs: [attacks/round29-depth/19-integral-rank.md]
referees: [attacks/round29-depth/32-referee-19.md, attacks/round36-referee/referee-N55.md]
superseded_by:
tags: [chain, atoms, relaxed, round29]
statement_sha: f449094cd4576884
---

## Statement

Let $V$ be the span of the pieces of a sign chain ([[S0562]]) with levels $0,\dots,L$, and for $1\le k\le L$ put $E=T^k_a\cap(F^{k-1}_j+c_j)$, for $k=0$ put $E=T^0_a$. The atoms of $V$ (level sets of the nonzero signature, [[S0541]]) are exactly the nonempty sets among: for $k<L$, the flats $(E\cap F^k_{j'})\times k$ and the sets $(E\setminus Z_k)\times k$; for $k=L$, the two level sets of $q^L_a$ on $E$, times $L$. Consequently every non-flat atom at a level $k<L$ is free in the sense of [[S0825]] (with $C=E\times k$), and a top cell $E$ carries a non-free atom iff both level sets of $q^L_a|_E$ are non-flat, iff $q^L_a|_E$ has half-rank $\ge2$, or half-rank $1$ and is balanced; then neither top atom of $E$ is free.

## Description

A point $(x,k)$ sees exactly three pieces (four at level $0$): $u'^k_a$ (value $(-1)^{q^k_a(x)}$), $B^{k-1}_j$ (value $e_j$) and, iff $k<L$ and $x\in Z_k$, $B^k_{j'}$ (a constant sign). So the signature records $(k,a,j,j',(-1)^{q(x)})$ and nothing else. Below the top, $Z_k\cap E$ is cut into flats by the $F^k_{j'}$ and its complement in $E$ is one atom, free through the flat $E$. At the top nothing cuts $E$ but $q^L_a$. Level sets of a quadratic of half-rank $r\ge1$ on a $d$-flat have $2^{d-1}\pm2^{d-1-r}$ or $2^{d-1}$ points, which gives the flatness criterion. Corrects the "atoms are free" form of route 11's Conjecture B3.5 (its hand-back, item (a)): that form holds exactly when every top cell has $q^L_a|_E$ affine or of half-rank $1$ unbalanced. Example: [[S0981]]. The linear-dimension form of B3.5 (route 11 Computed B3.4) is not affected; it is Question [[S0984]].

## Evidence

`attacks/round29-depth/19-integral-rank.md` Theorem 3.1, Corollary 3.2.

## History

- 2026-10-10 created in round 29 by route 19.
- 2026-10-10 refereed Correct by round 29 route 32 (`attacks/round29-depth/32-referee-19.md`, S0980 section). The atom list was re-derived from S0562 and the flatness criterion checked through the level-set sizes $2^{d-1-r}(2^r\pm1)$ and $2^{d-1}$. Independent check with `scripts/r29_32_chain.py`: the predicted atoms equal the exact-signature atoms on four chains. The Description now names which form of B3.5 is corrected. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N55.md`): Correct. Signature reading, atom list, freeness below top, and the top flatness criterion re-derived, including all half-rank cases. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
