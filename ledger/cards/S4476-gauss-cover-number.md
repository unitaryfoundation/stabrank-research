---
id: S4476
aliases: [S4476]
kind: theorem
title: Gauss covers - fs of the point indicator is at least the Gauss cover number, which lies between n/2 + 1 and 0.66 n^2 + O(n)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4474, S2303]
assumes: []
concludes: []
related: [S2303, S4283, S4394]
proofs: [attacks/round39-fullsupport/L03-note.md]
referees: [attacks/round39-fullsupport/referee-T06.md]
superseded_by:
tags: [round39, full-support, gauss-sum, covering, barrier]
lean:
statement_sha: 28f892848accc621
---

## Statement

Let $\mathcal P_n$ be the group of phases $i^{x^TBx}$ on $\mathbb F_2^n$ ($B$ symmetric, $B_{jj}\in\mathbb Z_4$, $B_{jk}\in\mathbb Z_2$), and call $\mathcal F\subseteq\mathcal P_n$ a Gauss cover if for every $\rho\in\mathcal P_n$ some $\phi\in\mathcal F$ has $\sum_x\rho(x)\phi(x)\ne0$. Let $\mathrm{cov}(n)$ be the least size of a Gauss cover. Then $\mathrm{fs}(\delta_0)\ge\mathrm{cov}(n)$ and
$$\lceil n/2\rceil+1\ \le\ \mathrm{cov}(n)\ \le\ \lceil1.32(\tbinom n2+2n)\rceil+1.$$

## Description

If $\delta_0=\sum_lc_l\phi_l$ then $1=\rho(0)=\sum_lc_lG(\rho\phi_l)$, so the family hits every $\rho$. Upper bound: a random family; by S4474 a phase with invertible $\bar B$ has $G\ne0$, a uniform symmetric matrix over $\mathbb F_2$ is invertible with probability above $0.41$ (MacWilliams 1969), and $\log_2|\mathcal P_n|=\binom n2+2n$. Lower bound: choose independent $u_l$ with $u_j^T(\bar B_j+\bar B_l)u_l=0$ for $j<l$, a symmetric $\bar C$ with $\bar Cu_l=\bar B_lu_l$, and a diagonal correction making $\rho\phi_l(u_l)=-1$; then $G(\rho\phi_l)=0$ for all $l$, for up to $\lceil n/2\rceil$ phases.

So the test "find $\rho$ annihilating every phase" cannot prove more than $0.66n^2+O(n)$ for $\mathrm{fs}(\delta_0)$. That is above the uncertainty cap $n^2/\log n$, so a log-free quadratic bound is not excluded by this test: it would be $\mathrm{cov}(n)\ge cn^2$, which is open. Check at $n=1$: $\mathrm{cov}(1)\ge2$, and $\{1,(-1)^x\}$ spans $\delta_0$.

## Evidence

- `attacks/round39-fullsupport/L03-note.md`, Section 5, Theorem 5.1.

## History

- 2026-10-31 created in round 39 by agent L03.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T06.md`): Correct. Three inequalities rechecked: Gauss sum identity; MacWilliams product above $0.41$, $\log_2(1/0.59)=0.7612$; symmetric form consistent and diagonal correction solvable. Hand test at $n=1,3$. Needed vanishing clause is in
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
