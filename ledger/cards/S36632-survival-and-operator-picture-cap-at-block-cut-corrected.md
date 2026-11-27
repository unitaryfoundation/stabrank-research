---
id: S36632
aliases: [S36632]
kind: proposition
title: survival counts plus the operator picture at the block cut are capped at O(m) - random states plus the Bell ladder meet survival, Kraft at A|B, S35901, the dichotomy S35903 and graded Sylvester S35940 (corrected S36591)
status: proved
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S36590, S35900, S35901, S35903, S35940]
assumes: []
concludes: []
related: [S35902, S33090, S36591, S36630, S35780, S35782, S1125]
proofs: [attacks/round55-beyond-linear/04-global-count.md, attacks/round55-beyond-linear/05-referee-04.md]
referees: []
superseded_by:
tags: [barrier, second-layer, operator-picture, NORM-BASED, survival-count, round55]
lean:
statement_sha: 222b2ec6c29b8fd9
---

## Statement

Let $|A|=|B|=m\ge5$, $n=2m$, pair $i\in A$ with $i\in B$, and $\Lambda_r=|\Phi_2\rangle^{\otimes r}\otimes|00\rangle^{\otimes(m-r)}$ (Bell pairs on the first $r$ pairs). Let $T^*$ be a multiset as in [[S36590]](c) on $n$ qubits and $T^{**}=T^*\cup\{\Lambda_0,\dots,\Lambda_m\}\cup\{\Lambda_m\}$. Read as a multiset of stabilizer states with Schmidt exponents $r_s$ and $B$-support dimensions $d_s$ across the cut $A|B$, $T^{**}$ satisfies: every survival count of type $(k_0,k_1)$ with values $\le4n$; for every $\rho\ge0$ and every $h\ge1$, $1+\sum_{r_s<\rho}2^{r_s}\ge2^\rho/\mathcal B_*(h)$ whenever some term has $r_s\ge\rho$; the hypothesis of S35901 fails for every $r\ge1$; the hypothesis of S35903(1) fails at every level $D<m$; and $\sum_s2^{r_s}\ge\dim U_A+\dim U_B-1$ for all subspaces $U_A,U_B$ of the two blocks, which is the inequality of [[S35940]] for $W_m\otimes W_m$.

## Description

Corrected form of the proposed card S36591. It replaces the citation of S35904, which is wrong when a coefficient is $0$ and must not be adopted, by its correction S35940. It also states that the cap concerns the single cut $A|B$. The checks: Kraft from $1+\sum_{r<j}2^r=2^j$ (only $\mathcal B_*\ge1$ is used); $\Lambda_0$ has $r_s=0$; $\Lambda_{D+1}$ has $d_s=r_s=D+1$; $\Lambda_m$ twice gives $\sum2^{r_s}\ge2^{m+1}$. So no argument that combines survival counts of bounded complexity with the stable-rank inequalities *at the block cut* proves more than $\gamma(m,m)\ge O(m)$.

Not covered: Kraft at other cuts. At a cut splitting no Bell pair, every $\Lambda_r$ has exponent $0$. For a typical $T^*$ the Kraft demand there is $2^{m/2-O(\sqrt{m\log m})}$ against a low mass of $m+6$. The referee sketches a repair by $O(\sqrt{m/\log m})$ random states on nested supports (`05-referee-04.md`, Section 1.2, SKETCH). The per-map form PMK ([[S36630]]) is not met by $T^{**}$ (row map $\langle e_m|_B$, SKETCH in the line file).

## Evidence

`attacks/round55-beyond-linear/04-global-count.md`, Section 1.2 (Theorem 2); `attacks/round55-beyond-linear/05-referee-04.md`, Section 1.2.

## History

- 2026-11-22 created in round 55 by the referee of line 04 (file 05), correcting the proposed S36591 (S35904 replaced by S35940; block cut made explicit).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
