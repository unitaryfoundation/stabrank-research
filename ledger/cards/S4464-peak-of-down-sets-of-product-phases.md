---
id: S4464
aliases: [S4464]
kind: theorem
title: Peak adds over independent sums and multiplies over tensors; exact peak of a down-set of product phases, at most s squared
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4460]
assumes: []
concludes: []
related: [S2300, S4283]
proofs: [attacks/round39-fullsupport/L02-note.md]
referees: [attacks/round39-fullsupport/referee-T03.md]
superseded_by:
tags: [peak, sunflower, tower, down-set, full-support, round39]
lean:
statement_sha: 084f6d6743b0e918
---

## Statement

(1) For spaces $V_i$ of functions on independent blocks, $K_{V_1\otimes V_2}(x_1,x_2)=K_{V_1}(x_1)K_{V_2}(x_2)$, and if $1\in V_1\cap V_2$ then $K_{V_1+V_2}(x_1,x_2)=K_{V_1}(x_1)+K_{V_2}(x_2)-1$. (2) Let $\mathbb F_2^n=Y_1\oplus\dots\oplus Y_m$, $p_i$ a nonconstant phase depending on the $Y_i$ coordinate only, normalised at $x_0$, $\phi_T=\prod_{i\in T}p_i$, $\Delta\ne\emptyset$ a down-set in $2^{[m]}$, $s=|\Delta|$, $\kappa$ as in S4460(g). Then the $\phi_T$, $T\in\Delta$, are linearly independent and
$$K_{\mathrm{span}(\phi_T:T\in\Delta)}(x_0)=\sum_{T\in\Delta}\prod_{i\in T}\kappa(p_i)\le\sum_{T\in\Delta}3^{|T|}=\#\{(A,B)\in\Delta^2:A\cup B\in\Delta\}\le s^2,$$
the last inequality being an equality iff $\Delta$ has a largest element. (3) Hence for a phase $\pi$: $\delta_0\in\pi\,\mathrm{span}(\phi_T:T\in\Delta)$ implies $s\ge2^{n/2}$, and $\mathbf 1_{\Lambda_k}$ in that space implies $s^2\ge2^n/\binom nk$.

## Description

This is the exact interpolation between the sunflower (star, $K\le3s-2$, whatever the ranks and pairwise overlaps) and the tower (cube, $K=s^2$). Proof of (2): $u_i=(p_i-m_i)/\sigma_i$ give an orthonormal system $u_U$, $\phi_T$ is triangular in the $u_U$, and a down-set keeps the span equal to $\mathrm{span}(u_U:U\in\Delta)$. The count: $A\cup B=T$ has $3^{|T|}$ ordered solutions. Warning: $\lambda_{\min}$ of a star with the constant included is $O(1/q)$ for petal mean $\frac12$, though $K\le3q+1$.

## Evidence

`attacks/round39-fullsupport/L02-note.md`, Sections 4.1, 4.2.

## History

- 2026-10-31 created in round 39 by agent L02.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T03.md`): Correct. The $u_U$ are orthonormal, the transition is triangular on a down-set, $A\cup B=T$ has $3^{|T|}$ solutions. Clause (3) needs renormalising at $0$ or a layer point, and the span does not change. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
