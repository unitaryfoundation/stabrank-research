---
id: S4515
aliases: [S4515]
kind: proposition
title: The reduction mod varpi of a phase is the vector of principal minors of its form, and it is multiplicative
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S4510]
assumes: []
concludes: []
related: [S4374, S1481, S4516, S4518]
proofs: [attacks/round39-fullsupport/L07-note.md]
referees: [attacks/round39-fullsupport/referee-T14.md]
superseded_by:
tags: [full-support, depth, symbol, principal-minors, round39]
lean:
statement_sha: 75b0752a55bd8cac
---

## Statement

Let $\mathcal A_n=\mathbb F_2[\xi_1,\dots,\xi_n]/(\xi_k^2)$, identified with $L_n/\varpi L_n$ by $\xi^T\mapsto$ the class of $\varpi^{|T|}x^T$ ($L_n$ of S4510), and let $\rho:L_n\to\mathcal A_n$ be the reduction, a ring map. For a phase $\phi=\lambda i^{x^TSx}$ with $\bar S=S\bmod2$,
$$\rho(\phi)=\sum_{T\subseteq[n]}\det(\bar S_T)\,\xi^T,\qquad\det\bar S_\emptyset=1.$$
Hence for symmetric $\bar S,\bar S'$ over $\mathbb F_2$ and all $T$, $\det((\bar S+\bar S')_T)=\sum_{U\sqcup V=T}\det(\bar S_U)\det(\bar S'_V)$. Moreover, if $\delta_0=\sum_jc_j\phi_j$ has depth exactly $n$ and $J=\{j:v(c_j)=-n\}$, then $\sum_{j\in J}\det((\bar S_j)_T)=\mathbf 1[T=[n]]$ for all $T$, and for every symmetric $H$ over $\mathbb F_2$ an odd number of $j\in J$ have $H+\bar S_j$ nonsingular.

## Description

The determinant form of the symbol $\Omega_l$ of S4374, covering linear terms at once. The kernel of $\rho$ on phases is scalars times real characters, so distinct phases can share a symbol, which is why a depth above $n$ allows cancellation in pairs.

Proof: $\rho(\phi)=\prod_k(1+\bar S_{kk}\xi_k)\prod_{k<l}(1+\bar S_{kl}\xi_k\xi_l)$, whose $\xi^T$ coefficient sums over partial matchings of $T$; over $\mathbb F_2$ the determinant of a symmetric matrix is the sum over involutions, since $\sigma$ and $\sigma^{-1}$ cancel. For $\delta_0$: $\varpi^n\delta_0=\prod_k(\varpi-\varpi x_k)$ reduces to $\xi_1\cdots\xi_n$, and multiplying by $\rho(\phi_H)$ fixes the top element.

Check at $n=2$: $\delta_0=\frac12(i^{x_1+x_2}(-1)^{x_1x_2}+(-i)^{x_1+x_2})$, symbols $1+\xi_1+\xi_2$ and $1+\xi_1+\xi_2+\xi_1\xi_2$.

## Evidence

`attacks/round39-fullsupport/L07-note.md`, Propositions 4.1, 4.2.

## History

- 2026-10-31 created in round 39 by agent L07.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T14.md`): Correct. Factor reductions, matching expansion, involution form of $\det$ over $\mathbb F_2$, $\rho(\varpi^n\delta_0)=\xi^{[n]}$ and the top-coefficient step all recomputed; $n=1,2$ decompositions and all six tested $H$ agree. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
