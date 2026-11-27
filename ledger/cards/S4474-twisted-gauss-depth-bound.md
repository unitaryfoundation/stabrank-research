---
id: S4474
aliases: [S4474]
kind: theorem
title: Twisted Gauss depth bound - a decomposition of the point indicator has depth at least 2n minus the largest rank of a difference of phase matrices
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0100]
assumes: []
concludes: []
related: [S1481, S1303, S4471, S4374]
proofs: [attacks/round39-fullsupport/L03-note.md]
referees: [attacks/round39-fullsupport/referee-T05.md]
superseded_by:
tags: [round39, full-support, depth, gauss-sum, rank-metric]
lean:
statement_sha: 659e4be09362a158
---

## Statement

For $\psi=i^{x^TBx}$ on $\mathbb F_2^n$, with $B$ symmetric, $B_{jj}\in\mathbb Z_4$, $B_{jk}\in\mathbb Z_2$ and $\bar B$ its reduction modulo 2, put $G(\psi)=\sum_x\psi(x)$. Then $G(\psi)=0$ or $v(G(\psi))=n+\mathrm{cork}\,\bar B$. Consequently, if $\delta_0=\sum_lc_l\epsilon_li^{x^TB_lx}$ with $c_l\in\mathbb Q(i)$, $\epsilon_l\in\mu_4$ and depth $D=\max_l(-v(c_l))$, then for every symmetric $\bar C$ over $\mathbb F_2$ there is an $l$ with $\mathrm{cork}(\bar B_l+\bar C)\le D-n$, and for every index $a$,
$$D\ \ge\ 2n-\max_l\mathrm{rk}(\bar B_l+\bar B_a).$$

## Description

The rank-metric refinement of the degree bound $D\ge n$ of S1481. $|G|^2=2^n\sum_{u\in\ker\bar B}\psi(u)$, and $\psi$ is a real character on $\ker\bar B$. So $|G|^2$ is $0$ or $2^{n+\mathrm{cork}\bar B}$, and in $\mathbb Z[i]$ the second makes $G$ a unit times $\varpi^{n+\mathrm{cork}\bar B}$. Multiply the decomposition by $\rho=i^{x^TCx}$ and sum over $x$: the left side is $1$. So a family clustered in the rank metric is forced deep, whatever its size. This explains S4471.

Tight on: $\delta_0=\frac12(1+(-1)^x)$, rank $0$, $D=2$; $\delta_0=\frac1{1-i}(i^x-i)$, rank $1$, $D=1$; the tower, rank $n$, $D=n$; S4471, rank $2$, $n=4$, $D=6$. It is empty for $D\ge2n$.

## Evidence

- `attacks/round39-fullsupport/L03-note.md`, Section 3, Proposition 3.2, Theorem 3.3.

## History

- 2026-10-31 created in round 39 by agent L03.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T05.md`): Correct. $\lvert G\rvert^2=2^n\sum_{\ker\bar B}\psi$, a real character sum, so $0$ or $2^{n+k}$; norm forces unit times $\varpi^{n+k}$. Summing $\rho\delta_0$ and the ultrametric inequality give the corank and rank bounds. All fo
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
