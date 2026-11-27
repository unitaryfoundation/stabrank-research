---
id: S1905
aliases: [S1905]
kind: lemma
title: local separating configurations - full ratio image on the exact region of some T containing l bounds the depth of l by 2 ceil(log2 mu) in any basis
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0423, S0424]
related: [S1726, S0126, S0240, S1920, S1908]
proofs: [attacks/round30-structure/15-multiplicity-form.md]
referees: [attacks/round30-structure/21-referee-15.md]
superseded_by:
tags: [lattice, multiplicity, Fourier, certificate, round30]
statement_sha: df9c8b6ceb4fc7d2
---

## Statement

Let $B=\{s_l=\tau_l\mathbf 1_{A_l}\}_{l\le M}$ be a stabilizer basis of $V$ of multiplicity $\mu$, and for $T\subseteq[M]$ let $A_T^\circ=\{x:\{l:x\in A_l\}=T\}$. (i) If points $x_y\in A_{l_0}$ ($y\in\mathbb F_2^k$) satisfy $\sum_y\overline{\tau_{l_0}(x_y)}s_l(x_y)=0$ for all $l\ne l_0$, then $v(c_{l_0})\ge-2k$ for every $t=\sum_lc_ls_l\in L_V$. (ii) Suppose that for every $l_0$ there are $T\ni l_0$, a map $\Phi:A_T\to\mathbb F_2^r$, units $\gamma_l$ and distinct $\sigma_l\in\mathbb F_2^r$ ($l\in T$) with $\tau_l/\tau_{l_0}=\gamma_l(-1)^{\sigma_l\cdot\Phi}$ on $A_T$ and $\Phi(A_T^\circ)=\mathbb F_2^r$. Then $\varpi^{2\lceil\log_2\mu\rceil}L_V\subseteq L_B$.

## Description

(i) The functional $\psi(f)=\sum_y\overline{\tau_{l_0}(x_y)}f(x_y)$ is integral, kills the other pieces and sends $s_{l_0}$ to $2^k$; this is [[S0423]] without the single-flat hypothesis. (ii) As in [[S0424]]: $\sigma_{l_0}=0$; a linear $L:\mathbb F_2^r\to\mathbb F_2^k$ with $2^k\ge|T|$ and $L\sigma_l\ne0$ for $l\in T\setminus l_0$ exists (expected number of failures $(|T|-1)2^{-k}<1$); take $x_y\in A_T^\circ$ with $\Phi(x_y)=L^{\mathsf T}y$; pieces outside $T$ vanish there, and the ratios restrict to the nontrivial characters $\gamma_l(-1)^{(L\sigma_l)\cdot y}$. Reading for [[S1726]]: the halving mechanism of the brief (each coordinate of $L$ halves the set of competitors and costs depth $2$) works on any supports, so S1726 holds with $V'=V$, $C_0=2$ whenever local ratio images on exact regions are full for a basis attaining the least multiplicity $\mu(V)$, which is what S1726 measures and can be smaller than the $\mu$ of the basis at hand (generic phases; every random family computed in route 15 had exponent $\le2$). Depth beyond $2\lceil\log_2\mu\rceil$ therefore needs thin local images, i.e. constant ratios and exact cancellations on cells: the chain mechanism, which atoms and cells remove ([[S1908]]).

## Evidence

`attacks/round30-structure/15-multiplicity-form.md` Lemma 1.2, Corollary 1.3.

## History

- 2026-10-10 created in round 30 by route 15.
- 2026-10-10 refereed Correct after fix by round 30 route 21 (`attacks/round30-structure/21-referee-15.md` Section 4): (i) integrality of $\psi$, $\psi(s_{l_0})=2^k|\kappa_{l_0}|^2$; (ii) $\sigma_{l_0}=0$ forced by the full image, the random-$L$ count with $2^k\ge|T|$, $|T|\le\mu$, points chosen in the exact region so pieces outside $T$ vanish; agrees with [[S0424]] (the case $T=[M]$ on one flat). Fix, Description only: the reading "S1726 holds with $V'=V$, $C_0=2$" now requires the hypothesis for a basis attaining $\mu(V)$. Statement unchanged. Status set to refereed.
- 2026-10-12 coordinator (ledger review): S1900 (route 15's multiplicity-2 lemma) dropped before the merge as a duplicate. Its statement $\varpi^2L_V\subseteq L_B$ for a basis $B$ of multiplicity $\le2$ is [[S1920]] applied to the coordinates in $B$ of each integral vector of $V$ (the referee route 21 noted S1900 is S1920's whole-basis case); `uses` and links re-pointed to S1920.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
