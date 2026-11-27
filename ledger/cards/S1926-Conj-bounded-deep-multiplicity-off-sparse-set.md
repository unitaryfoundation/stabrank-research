---
id: S1926
aliases: [S1926]
kind: conjecture
title: Conj - bounded deep multiplicity off a sparse set - at some layer k > 3 mu_0 an optimal decomposition has at most mu_0 deep pieces through all but L/2 points, L = ((n-k+1)/(k(log2 n + 2)))^k
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0004, S0041]
related: [S0727, S1621, S1724, S1726, S1920, S1921, S1922, S1924, S1925, S1927, S1142, S1181, S0622, S2102, S2104, S2105, S2106, S2144, S2145, S2146, S2148, S2149, S2150]
proofs: []
referees: [attacks/round30-structure/20-referee-16.md]
superseded_by:
tags: [conjecture, Dicke, multiplicity, structure, round30]
statement_sha: 72282a74401dc3ca
---

## Statement

There are integers $\mu_0\ge1$ and $k>3\mu_0$ such that for all large $n$ the layer indicator $\mathbf 1_{\Lambda_k}$ on $n$ qubits has a decomposition $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ with $M=\chi(D^n_k)$ (so the pieces are independent and $b_l\in\mathbb Q(i)$) in which all but at most $\frac12\big(\frac{n-k+1}{k(\log_2n+2)}\big)^k$ points $x\in\mathbb F_2^n$ satisfy $\#\{l:x\in A_l,\ v_\varpi(b_l)<0\}\le\mu_0$.

## Description

The multiplicity analogue of the depth question [[S0727]], in the form the data allow. It implies the goal ([[S1927]], through [[S1922]]). Why this form: the maximum over all points is unbounded on the best known large-$n$ decompositions (packings, [[S1925]]: deep multiplicity $M$ at the origin) and depends on the basis inside a rank-attaining span ([[S1924]](3)), while every known decomposition at every $n$ has deep multiplicity $\le4$ outside $O_k(n^{k-1})$ low-weight points, and $\le2$ on every complete optimal list ($n\le8$). Depth-raising gadgets (S1142's sign chains) keep the deep multiplicity $\le3$ (route 16 Sketch, not re-checked). Incomparable with S0727: depth $2$ allows any multiplicity (packings), multiplicity $3$ any depth (sign chains); a $5$-term decomposition of $D^7_2$ (depth $\ge3$, [[S1181]]) would have deep multiplicity $\ge3$ by [[S1920]] but need not violate this conjecture at $\mu_0\ge3$. Weaknesses: no data at the layers it needs ($k\ge7$ for $\mu_0=2$, $k\ge13$ for $\mu_0=4$), and no mechanism forcing it; route 16 found no argument that rank attainment bounds multiplicity. The form with $\mu_0=2$ and no exceptional set is stronger and gives near-dimension rank ([[S1921]]). A refutation needs, for every $\mu_0$ and $k>3\mu_0$, infinitely many $n$ at which every optimal decomposition has more than $\frac12(\frac{n-k+1}{k(\log_2n+2)})^k$ points in more than $\mu_0$ deep pieces, which is what every cheap decomposition must have ([[S1922]]).

## Evidence

`attacks/round30-structure/16-layer-multiplicity.md` Section 5 (Conjecture 5.1) and the evidence of Sections 2 and 3.

## History

- 2026-10-10 created in round 30 by route 16.
- 2026-10-10 refereed Correct after wording fixes by round 30 route 20 (`attacks/round30-structure/20-referee-16.md` Section 8). Changes before the first build: the Statement notes that $M=\chi$ forces independent pieces and $b_l\in\mathbb Q(i)$, so $v_\varpi$ is defined; the title now states the exceptional set exactly; the S1142 multiplicity remark is marked Sketch. Well-posed: deep pieces are relative to a decomposition and the conjecture is existential over optimal decompositions, which is honest about basis dependence ([[S1924]](3)). Status stays stated.
- 2026-10-14 round 30 routes 22 and 24 (`attacks/round30-structure/22-cell-closure.md`, `attacks/round30-structure/24-layer-cell-pruning.md`): truncated cell closure ([[S2102]], [[S2104]]) and master layer cell pruning ([[S2144]], [[S2145]]) eliminate the $(4\lfloor n/2\rfloor+5)^\mu$ Dickson-ladder factor from [[S1922]], lowering the layer threshold needed to imply the super-quadratic goal [[S0622]]/[[S0023]] from $k>3\mu_0$ to $k>2\mu_0$ ([[S2105]], [[S2106]], [[S2146]], [[S2149]], [[S2150]]) and implying super-cubic rank $\omega(n^{3+1/(2\mu_0)})$ at $k\ge 3\mu_0+1$ ([[S2146]]).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
