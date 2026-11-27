---
id: S4450
aliases: [S4450]
kind: theorem
title: Coset Gram bound for combinations of quadratic phases, with the isotropic case tight on the tower
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4270]
assumes: []
concludes: []
related: [S2523, S2524, S2384, S3421]
proofs: [attacks/round39-fullsupport/L01-note.md]
referees: [attacks/round39-fullsupport/referee-T01.md]
superseded_by:
tags: [full-support, quadratic-phases, scale-gap, uncertainty, round39]
lean:
statement_sha: ac80d0e05df41fdc
---

## Statement

Let $g=\sum_{j\in J}c_j\phi_j$ with $\phi_j$ quadratic phases on $\mathbb F_2^n$ with symmetric forms $B_j$ as in S4270. Let $W\le\mathbb F_2^n$ have codimension $e$, let $J=C_1\sqcup\dots\sqcup C_m$ with nonempty parts, and let $A_i$ be symmetric forms on $W$. Put $r_{ij}=\mathrm{rk}((B_j+A_i)|_W)$ for $j\in C_i$, $\Sigma_i=\sum_{j\in C_i}2^{r_{ij}}$, $r_{ii'}=\mathrm{rk}((A_i+A_{i'})|_W)$, $\varepsilon_{ii'}=\sqrt{\Sigma_i\Sigma_{i'}}2^{-r_{ii'}/2}$ and $\varepsilon=\max_i\sum_{i'\ne i}\varepsilon_{ii'}$. If $\varepsilon<1$ then for every $x_0$,
$$|g(x_0)|^2\le\frac{2^e}{1-\varepsilon}\Big(\sum_i\Sigma_i\Big)\mathbb E_x|g(x)|^2,$$
and if $g\ne0$ then $\Pr_x[g(x)\ne0]\ge2^{-e}(1-\varepsilon)/\sum_i\Sigma_i$. In particular, if all $B_j|_W$ coincide, then $\|g\|_\infty^2\le|J|2^e\mathbb E|g|^2$.

## Description

On each coset of $W$, the terms of a cluster are one phase $\theta_i$ times a function with at most $\Sigma_i$ characters. So each cluster function has small $\ell_1$ coefficient norm in the orthonormal system $\theta_i\chi$, and two clusters are nearly orthogonal when the rank of $A_i+A_{i'}$ on $W$ beats both sparsities. The factor $2^e$ is mass concentration on one coset.

This is the rigorous scale gap. It contains S2524(2)-type sparsity ($W=\mathbb F_2^n$, $m=1$), Gershgorin (singletons), and the isotropic bound, which is new against the radius bound: on the tower with $s=2^m$ phases it gives exactly $s^2$, where the base-in-family sum gives $5^m$. It is exact on two terms: bound $2/(1-\eta)$.

Its limit is S4457: on chains it costs the diameter.

## Evidence

`attacks/round39-fullsupport/L01-note.md`, Section 1, Theorem 1.1, Corollary 1.2, with checks at $s=1,2$, the tower, and zero target.

## History

- 2026-10-31 created in round 39 by agent L01.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T01.md`): Correct. Lemma 0.1, Lemma 0.2 and the coset identity from S4270 rechecked; Parseval, Cauchy-Schwarz and the $\frac12(\|f_i\|^2+\|f_{i'}\|^2)$ step all hold; density and the isotropic case follow. Checked on $s=1,2$, the tower, ze
- 2026-10-31 Round 39 line report, with what failed and why: `attacks/round39-fullsupport/L01-report.md`.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
