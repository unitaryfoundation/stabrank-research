---
id: S1308
aliases: [S1308]
kind: proposition
title: the QPG contraction recursion adds at most 2 to the pi-depth - T^(4l+3) has spans of dimension <= 3^(l+1) with e_min_pi <= 2l+3, i.e. depth <= 2 log_3(rank) + 1
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0014, S1300, S1301, S1306]
assumes: []
concludes: []
related: [S0157, S1303, S1304]
proofs: [attacks/round29-depth/35-tstate-depth.md]
referees: [attacks/round29-depth/48-referee-35.md]
superseded_by:
tags: [exact, 2-adic, T-state, recursion, upper-bound]
lean:
statement_sha: e2e06bfef6f0b1f4
---

## Statement

In the unnormalised convention, $t_{m+4}=\langle\mathrm{cat}_2|_{(m,1)}\big(t_m\otimes t^+_6\big)$ exactly, with $\langle\mathrm{cat}_2|=\langle00|-i\langle11|$ on the last qubit of $t_m$ and the first of $t^+_6$. Consequently, if $t_m\in V\otimes K$ with $\dim V=M$ and $e^{\min}_\pi(V,t_m)=d$, there is a stabilizer span $V'$ with $\dim V'\le3M$ and $e^{\min}_\pi(V',t_{m+4})\le d+2$. In particular $t_{4l+3}$ lies in a span of dimension $\le3^{l+1}$ with $e^{\min}_\pi\le2l+3$, and $t_{4l+1}$, $t_{4l+2}$ in spans of dimension $\le2\cdot3^l$ with $e^{\min}_\pi\le2l$.

## Description

Depth bookkeeping for the recursion [[S0014]]. The identity is entrywise: both branches give $\omega^{|y|+|z|}$. With a lattice-maximal basis of $V$ and the QPG decomposition of $t^+_6$ (coefficient valuations $\ge-2$ in $\pi$-units, [[S1306]]), each product term $\langle\mathrm{cat}_2|(u\otimes s)$ is a $\mathbb Z[i]$-multiple of a unit-entry stabilizer state, so $\pi^{d+2}t_{m+4}\in L_S(V')\otimes\mathcal O$; conclude with [[S1301]](d). Along the only known infinite family of exponential rank the depth is thus at most $n/2+O(1)$ in $\pi$-units ($n/8$ in $v_2$-units), logarithmic in the rank; the bound is attained at $m=1$ ($T^{\otimes5}$: $2$) and $m=3$ ($T^{\otimes7}$: $5$) on the computed spans (S1304). Compare the full-support forced depth $n$ of [[S1303]] (demo D): the recursion's pieces are not full-support.

## Evidence

`attacks/round29-depth/35-tstate-depth.md` Proposition 4.1; spans computed exactly in Computed 2.4(a) and 2.7 (`scripts/r29_35_big.py t5`, `t7rec`).

## History

- 2026-10-10 created in round 29 by route 35.
- 2026-10-10 refereed Correct by round 29 route 48 (`attacks/round29-depth/48-referee-35.md` S1308): the identity checked on both parities of $|z|$; contraction of unit-entry stabilizer states with $\langle\mathrm{cat}_2|$ gives $\mathbb Z[i]$-multiples of unit-entry stabilizer states, so $\pi^{d+2}t_{m+4}\in L_S(V')\otimes\mathcal O$ with a depth-$d$ basis of $V$ and the QPG coefficients ($\pi$-valuations $\ge-2$); iteration and title arithmetic checked; attainment at $m=1,3$ is the computed data of S1304. Status set to refereed.
