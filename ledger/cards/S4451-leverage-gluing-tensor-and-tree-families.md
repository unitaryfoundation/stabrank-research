---
id: S4451
aliases: [S4451]
kind: theorem
title: Peak-to-average is additive across a glue and multiplicative across a tensor; tree families with eta = 1/2 have B = 3s - 2
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001]
assumes: []
concludes: []
related: [S2384, S3421, S4450, S4457]
proofs: [attacks/round39-fullsupport/L01-note.md]
referees: [attacks/round39-fullsupport/referee-T01.md]
superseded_by:
tags: [full-support, quadratic-phases, leverage, independence, round39]
lean:
statement_sha: 1d43016a922896b1
---

## Statement

For a space $\mathcal W$ of functions on a finite set with uniform mean, put $\mathcal B(\mathcal W)=\sup_{0\ne f\in\mathcal W}\|f\|_\infty^2/\mathbb E|f|^2$.

1. Let $\mathcal W_1$ be a function space on $X_1$ containing a unimodular $\alpha$, $\mathcal W_2$ a function space on $X_2$ containing the constants, and $\mathcal W=\{f(x_1)+\alpha(x_1)h(x_2):f\in\mathcal W_1,h\in\mathcal W_2\}$. Then $\mathcal B(\mathcal W)=\mathcal B(\mathcal W_1)+\mathcal B(\mathcal W_2)-1$.
2. $\mathcal B(\mathcal W_1\otimes\mathcal W_2)=\mathcal B(\mathcal W_1)\mathcal B(\mathcal W_2)$.
3. Let $T$ be a rooted tree with $s$ vertices, and to each edge $f$ assign a nonconstant real quadratic phase $\pi_f$ on its own block of variables, the blocks pairwise disjoint, with $\eta_f=|\mathbb E\pi_f|$. Put $\phi_v=\prod_{f\in\mathrm{path}(v)}\pi_f$. Then $\mathcal B(\mathrm{span}\{\phi_v\})=1+\sum_f(\frac2{1-\eta_f}-1)$. If $\eta_f=\frac12$ for all $f$, for example $\pi_f=(-1)^{uv}$, this is $3s-2$.

## Description

$\mathcal B(\mathcal W)$ is the maximum of the leverage $\ell(x)=\sum|e_i(x)|^2$, for an orthonormal basis $e_i$. Across a glue, $\mathcal W=\mathcal W_1\otimes1\oplus\alpha\otimes\mathcal W_2^0$ is orthogonal, so leverage adds. For phases, the glued family is $\Phi_1\cup\alpha\Phi_2$, of size at most $|\Phi_1|+|\Phi_2|-1$.

By clause 3, trees with $\eta_f=\frac12$ such as sunflowers, paths and caterpillars have $\mathcal B$ linear in $s$, with hull and rank radius as large as $2(s-1)$. The tower has $\mathcal B=s^2$. So superlinear growth comes from cycles among differences.

This is a mechanism that is not uncertainty and not near-orthogonality by rank: it is exact independence. No rank scale appears.

## Evidence

`attacks/round39-fullsupport/L01-note.md`, Section 2, Lemma 2.1, Theorems 2.2, 2.3. Checks: $s=1$, $s=2$ ($\mathcal B=4$), $s=3$ on path and star ($\mathcal B=7$, computed from the orthonormal basis).

## History

- 2026-10-31 created in round 39 by agent L01.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T01.md`): Minor. Last sentence of clause 3 was false as first written, since rank 2 does not force $\eta=\frac12$; repaired before sealing to $\eta_f=\frac12$. Clauses 1, 2 and the $\eta_f$ formula are proved.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
