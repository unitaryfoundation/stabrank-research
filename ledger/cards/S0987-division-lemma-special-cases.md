---
id: S0987
aliases: [S0987]
kind: proposition
title: division lemma holds for same-flat pairs, flat-refinable dependencies, real dependencies with affine traces, and (polynomially) real dependencies of bounded multiplicity
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0820, S0822]
related: [S0985, S0823, S0986, S0988, S0165]
proofs: [attacks/round29-depth/19-integral-rank.md]
referees: [attacks/round29-depth/32-referee-19.md]
superseded_by:
tags: [integral-rank, division, round29]
statement_sha: 846971abaf9e092e
---

## Statement

Let $h=\sum_{l\in I}\tau_l\mathbf 1_{A_l}$ (stabilizer states, unit coefficients) with $\sum_l\mathbf 1_{A_l}\equiv0\pmod2$, on $n$ qubits. (a) If $A$ is a flat and $\tau,\tau'$ Clifford phases on it, $\chi_R((\tau+\tau')\mathbf 1_A/\varpi)\le3(\lfloor\dim A/2\rfloor+1)$. (b) If flats $C_1,\dots,C_p$ are such that every $A_l$ is a disjoint union of some of them and every $C_k$ lies in an even number of the $A_l$, then $\chi_R(h/\varpi)\le\frac32\iota(\lfloor n/2\rfloor+1)$ with $\iota=\#\{(l,k):C_k\subseteq A_l\}$. (c) If all $\tau_l=1$ and in some order every $A_{l'}\cap A_l$ ($l'>l$) is empty, a hyperplane of $A_l$, or $A_l$, then $c=\sum_l\mathbf 1_{A_l}$ satisfies $c/2=\sum_l\mathbf 1_{A_l\cap\{S_{>l}=1\}}$ with $S_{>l}=\sum_{l'>l}\mathbf 1_{A_{l'}}\bmod2$ affine on $A_l$, so $\chi_R(h/\varpi)\le\chi_R(c/2)\le|I|$. (d) If all $\tau_l=1$ and every point lies in at most $\mu$ of the $A_l$, then $c/2=\sum_{k=2}^{\mu}(-2)^{k-2}\sum_{|T|=k}\mathbf 1_{\cap_{l\in T}A_l}$, so $\chi_R(h/\varpi)\le\chi_R(c/2)\le\sum_{k=2}^{\mu}\binom{|I|}k$.

## Description

(a) $(1-\zeta)/\varpi\in\{0,-i,1-i,1\}$ for $\zeta\in\mu_4$, so the quotient is $\tau$ times an $R$-combination of three quadric level sets on flats, each a sum of $\lfloor\dim A/2\rfloor+1$ states by the ladder [[S0822]]. (Route 11's [[S0823]] has the finer $r+2$.) (b) Split each state along the cells, pair inside each cell, apply (a). (c) The telescoping identity $\sum_lb_l(-1)^{S_{>l}}=\frac12(1-(-1)^{c})=0$ for $0/1$ functions with even sum $c$, as in the ladder, gives $\sum_lb_l=2\sum_lb_l[S_{>l}=1]$ over $\mathbb Z$; and $h/\varpi=-i\varpi\cdot c/2$. (b) and (c) are incomparable: $A_l=\{x_l=1\}$ ($l\le K$) with $A_{K+1}=\{x_1+\dots+x_K=1\}$ has $c/2=\lceil|x|/2\rceil$, a sum of $K+1$ flats by (c), while every refinement as in (b) needs at least $2^K-1$ cells (a cell fixes $x_1,\dots,x_K$, and the cells cover $\{(x_1,\dots,x_K)\ne0\}$). (d) is the Newton series of $\lfloor c/2\rfloor$ on $\{0,\dots,\mu\}$ (integer coefficients $\Delta^kf(0)=(-2)^{k-2}$, $k\ge2$) with $\binom ck=\sum_{|T|=k}\mathbf 1_{A_T}$: the weak division lemma with exponent $\mu$ for real dependencies of bounded multiplicity; its $k=2$ term is the obstruction $e_2$ of [[S0988]]. With phases the same expansion runs over intersections of quadric level sets, i.e. products as in [[S0834]]. None of (a)-(d) covers the general unit case of [[S0985]].

## Evidence

`attacks/round29-depth/19-integral-rank.md` Lemma 1.4, Propositions 1.5, 1.6.

## History

- 2026-10-10 created in round 29 by route 19.
- 2026-10-10 refereed Correct after fixes by round 29 route 32 (`attacks/round29-depth/32-referee-19.md`, S0987 section). Checks:
  - (a): the values $(1-\zeta)/\varpi$, and that a phase ratio is $\kappa i^\lambda(-1)^q$.
  - (b): pairing inside cells.
  - (c): pointwise parity count.
  - (d): the identity holds for all $c$, via $\sum_k\binom ck(-2)^k=(-1)^c$; checked for $c\le40$ by `scripts/r29_32_e2.py`.

  Fixes: in the Description, "$2^K$ cells" became "at least $2^K-1$". S0985 moved from `uses` to `related`, since the Statement does not use the question. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
