---
id: S1660
aliases: [S1660]
kind: lemma
title: S_n permutes rank-attaining decompositions of a symmetric target preserving classes, carries and lattices; unique optima consist of symmetric states
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0004, S0100, S0164, S0371]
related: [S0316, S0400, S1160, S1661, S1647]
proofs: [attacks/round30-structure/03-symmetry-classes.md]
referees: [attacks/round30-structure/12-referee-03.md, attacks/round36-referee/referee-N86.md]
superseded_by:
tags: [Dicke, symmetry, exchange, structure]
statement_sha: 3f59e1dfb4d9c071
---

## Statement

Let $t$ be invariant under coordinate permutations $P_\pi f(x)=f(\pi^{-1}x)$, $\pi\in S_n$, and let $D=\{b_ls_l\}$ be an exact decomposition of $t$ ($s_l$ $\mu_4$-normalised stabilizer states). Then (a) $\pi D=\{b_lP_\pi s_l\}$ is a decomposition of $t$ with the same coefficients, rank-attaining iff $D$ is, with the same valuation classes $J_j$, carries $P_\pi c_j$, spans $P_\pi V_{W_j}$, the same elementary divisors of $L_V/L_S(V)$ and the same $e^{\min}(\cdot,t)$. (b) With $G_D=\{\pi:\pi D=D\}$, every $l\in J_j$ has $|S_n\cdot[s_l]|\le|S_n:G_D|\,|J_j|$, and $|S_n:G_D|$ is the number of distinct decompositions in the orbit of $D$. (c) If $n\ge5$ and $t$ has exactly one rank-attaining decomposition and $\chi(t)<n$, every piece is a symmetric function $s(x)=F(|x|)$. In particular the unique optimal decompositions of $D^5_2,D^6_2,D^7_3,D^8_4$ ([[S0371]]) consist of symmetric stabilizer states.

## Description

$P_\pi$ is a Clifford isometry of $R^{2^n}$ permuting $\Sigma$, so everything 2-adic is equivariant. (b): the stabilizer of the ray contains the stabilizer of the index $l$ in $G_D$, which has index $\le|J_j|$ ($G_D$ preserves valuations). (c): $G_D=S_n$, so each ray has orbit $<n$; for $n\ge5$ the only subgroups of $S_n$ of index $m<n$ are $A_n$ and $S_n$ (elementary: the kernel of the action on cosets is normal of index $\le m!<n!$, hence $A_n$ or $S_n$; no literature needed); so $A_n$ fixes each summand itself, and $A_n$ is transitive on each weight class. This explains without computation why those optima are the sieve pair of [[S1160]] plus a point or GHZ term. Orbit-size bounds for pieces of general decompositions need a bound on the number of rank-attaining decompositions, which nobody has.

## Evidence

Route file Section 1 (Lemma 1.1, Lemma 1.2, Corollary 1.3); checked against the witnesses in Section 6.1 and 6.3 ([[S1661]]).

## History

- 2026-10-10 created in round 30 by route 03.
- 2026-10-10 refereed Correct by round 30 route 12 (`attacks/round30-structure/12-referee-03.md` Section 1): (a), (b) re-derived; in (c) the citation of Dixon-Mortimer for "index $<n$ implies $\supseteq A_n$" replaced by the elementary coset-action proof (Description); a fixed summand needs no character argument. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N86.md`): Correct. $P_\pi$ is an $R$-isometry permuting $\Sigma$; orbit-stabilizer on summands gives (b); the core of an index $<n$ subgroup contains $A_n$ for $n\ge5$, and $A_n$ is transitive on weight classes, giving (c). All four named 
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
