---
id: S4465
aliases: [S4465]
kind: theorem
title: Elimination of a block-additive cluster - sunflowers cost a factor q^2 and the uncovered variables, not a code dimension
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S3421, S4391, S4394, S4460]
assumes: []
concludes: []
related: [S2300, S2301, S4464]
proofs: [attacks/round39-fullsupport/L02-note.md]
referees: [attacks/round39-fullsupport/referee-T04.md]
superseded_by:
tags: [peak, sunflower, block-elimination, full-support, round39]
lean:
statement_sha: 1e9d5a3d0d04a7f2
---

## Statement

Let $\mathbb F_2^n=Y_1\oplus\dots\oplus Y_q\oplus Y_0$, $q\ge1$, let $\pi$ be a phase, $T_j$ a list of at most $t$ phases depending on the $Y_j$ coordinate only, $R$ a list of $r$ phases, $t+r\ge1$, and $S=\pi\cdot(\{1\}\cup T_1\cup\dots\cup T_q)\cup R$. With $\mathcal B_{\mathrm{DP}}$ of S3421, for every $x_0$,
$$K_{\mathrm{span}S}(x_0)\le2^{\dim Y_0}+4q^2\mathcal B_{\mathrm{DP}}(t+r).$$
In particular, if $\delta_0\in\mathrm{span}S$ and $\dim Y_0\le n-1$, then $n\le3+2\log_2q+4\sqrt{(t+r)\log_2(2(t+r))}$; and if $\mathbf 1_{\Lambda_k}\in\mathrm{span}S$ and $\dim Y_0\le n-\log_2\binom nk-1$, then $4q^2\mathcal B_{\mathrm{DP}}(t+r)\ge2^{n-1}/\binom nk$.

## Description

A replacement for the code step of S2300(2), S2301(1) on block-additive clusters. For $t=1$ and a sunflower of $q$ petals, code merging pays $(2s)^{2q}$, while here the petals enter through $2\log_2q$ only and the quadratic count falls on $R$. Proof: telescope $1=E_*+\sum_jD_jE_{<j}$ with $E_j$ the average over $Y_j$. $E_*V$ lives on $Y_0$. Each $(1-\tau_w)\tau_a$ with $w\in Y_j$ and $a$ in the earlier blocks kills the constant and all $T_i$, $i\ne j$, and leaves at most $t+r$ stabilizer states of support codimension at most $1$, so S4394(A) applies. Jensen, and $\sum_j\|D_jf\|\le q\|f\|$. Limit: it does not iterate, because the truncations destroy block structure in $R$. On the tower the largest cluster has $q=\log_2s$.

## Evidence

`attacks/round39-fullsupport/L02-note.md`, Section 4.3.

## History

- 2026-10-31 created in round 39 by agent L02.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T04.md`): Correct. Telescoping, the term count $t+r$, codimension $\le1$, S4394(A) with $t_0=1$, $\mathbb E_w\|(1-\tau_w)g\|^2=2\|D_jg\|^2$ and Cauchy-Schwarz all check; the constant $4q^2$ and both corollaries recomputed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
