---
id: S0822
aliases: [S0822]
kind: theorem
title: ladder - a quadric level set of half-rank r has integral rank r or r+1 (inclusion-exclusion uses 2^r)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0820, S0821]
related: [S0110, S0176, S0182, S0751]
proofs: [attacks/round29-depth/11-enlargement.md]
referees: [attacks/round29-depth/18-referee-11.md, attacks/round36-referee/referee-N37.md]
superseded_by:
tags: [relaxed, integral-rank, sieve, ladder, round29]
statement_sha: 8217fee61c8a0c55
---

## Statement

Let $E$ be a flat, $\tau$ a Clifford phase on $E$, $q$ quadratic on $E$ whose polar form has rank $2r$, $c\in\mathbb F_2$ and $Q=\{x\in E:q(x)=c\}\ne\emptyset$. Write $q+c+1=\sum_{j=1}^{r+1}p_j$ with $p_j=\ell_{2j-1}\ell_{2j}$ ($j\le r$, affine $\ell$'s) and $p_{r+1}$ affine, and $s_j=\sum_{i\ge j}p_i$. Then
$$\tau\mathbf 1_Q=\sum_{j=1}^{r+1}\tau(-1)^{s_{j+1}}\mathbf 1_{\{p_j=1\}}\quad(\text{each term a stabilizer state or }0),\qquad r\le\chi_R(\tau\mathbf 1_Q)\le r+1,\qquad\chi_R(\varpi\tau\mathbf 1_Q)\ge r/2 .$$

## Description

Telescoping: $(-1)^{s_{j+1}}\mathbf 1_{p_j=1}=\frac12((-1)^{s_{j+1}}-(-1)^{s_j})$. Lower bound: if $q+c+1=\sum_{i\le K}\mathbf 1_{F_i}$ over $\mathbb F_2$, kill each $F_i$ of relative codimension $\ge2$ by passing to the complement of a hyperplane containing it; on the resulting affine $A$ of codimension $\le K$ the sum is affine, so the polar form vanishes on $\mathrm{dir}A$, forcing $K\ge r$; then [[S0821]](ii),(iii). The decomposition $q=\ell_0+\sum_{j\le r}\ell_{2j-1}\ell_{2j}$ with exactly $r$ products exists by Dickson's reduction (route file Section B(v)). So a sieve pair's depth $2$ ([[S0110]]) is removed by exactly $r$ or $r+1$ extra states, and depth $\le1$ already needs $\ge r/2$. Checked exactly by `scripts/r29_11_ladder.py`.

## Evidence

`attacks/round29-depth/11-enlargement.md` Theorem B5.1, Computed B5.4 (`uv run --with numpy python scripts/r29_11_ladder.py 12 200 1`).

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 refereed Correct after fixes by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 3): telescoping identity and the restriction step of the lower bound re-derived (invariant under passing to hyperplanes, rank drop $\le2$ per codimension); title "needs 2^r" changed to "uses 2^r"; independent exact check `uv run --with numpy python scripts/r29_18_sieve.py 12 20 1` (ladder identity $n=5..12$; $\rho_2>2$ for the sieve target at $n=7$ and for $40$ random half-rank-$3$ level sets by complete flat enumeration of $\mathbb F_2^6$, $\mathbb F_2^7$). Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N37.md`): Correct. Telescoping identity and the hyperplane-complement restriction giving $\rho_2\ge r$ both re-derived; the rank drop is at most 2 per codimension. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
