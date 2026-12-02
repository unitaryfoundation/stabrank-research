---
id: S42085
aliases: [S42085]
kind: theorem
title: Dense ball-supported synthesis (Q DENSE) implies c_T >= (0.02298134 - eps)/tau > 0.014
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42161-dense-ball-synthesis
uses: [S0001, S0300, S42163]
assumes: [S42084]
concludes: [S41810]
related: [S42161, S42164]
proofs: [attacks/auto-S42161-dense-ball-synthesis/01-dense-relaxation.md]
referees: [attacks/auto-S42161-dense-ball-synthesis/03-referee-S42085-S42087-S42088-a.md, attacks/auto-S42161-dense-ball-synthesis/04-referee-S42085-S42087-S42088-b.md]
tags: [T-state, exponent, reduction]
statement_sha: d18b995a9b88e8dc
---

## Statement

If the answer to [[S42084]] is yes with constants $(\tau,\varepsilon)$, then $c_T\ge(0.02298134-\varepsilon)/\tau>0.014$, so [[S41810]] holds.

## Description

Proof (Proposition A of the pointer). For each $w\le t_K$, $N_w=\lceil K2^{\varepsilon K+o(K)}\rceil$ random coordinate permutations of the dense part of $\mathrm{supp}\,\phi_{K,w}$ cover the layer $L_w$ (transitivity of $S_K$ on $L_w$, union bound over $2^K$ points). The sum $\psi=\sum_{w,j}c_{w,j}P_{\pi_{w,j}}\phi_{K,w}$ has support in the ball, hence of size at most $2^{h_2(\alpha\theta)K}$, and for generic coefficients it is nonzero at every point of the ball, since each such amplitude is a linear form in the $c_{w,j}$ that is not identically zero. So [[S42163]] gives $\log_2\chi(\psi)\ge0.02298134K-O(\log K)$, while $\psi$ is a sum of $2^{\varepsilon K+o(K)}$ postselected-Clifford images of $|T\rangle^{\otimes n_K}$, each of rank at most $\chi(T^{\otimes n_K})$. Divide by $n_K\le\tau K+o(K)$ and use that $c_T$ is a limit ([[S0300]]).

It generalises [[S42164]] in the density direction and pays for missing density one for one in the exponent.

## Evidence

`attacks/auto-S42161-dense-ball-synthesis/01-dense-relaxation.md`, Proposition A.

## History

- 2026-12-02 Proved by agent B (pull request 37); awaiting two referees (it concludes a goal).
- 2026-12-02 referees A and B (`attacks/auto-S42161-dense-ball-synthesis/03-referee-S42085-S42087-S42088-a.md`, `attacks/auto-S42161-dense-ball-synthesis/04-referee-S42085-S42087-S42088-b.md`), fresh-context subagents, independent: Correct (covering union bound $(2/e)^K<1$, generic coefficients, support size exactly as [[S42163]] needs, subsequence limit via [[S0300]]). Remark of both: read the $o(K)$ terms of [[S42084]] as uniform in $w$, and pad the circuits to one $n_K$ by monotonicity of $\chi(T^{\otimes n})$. Status set to refereed.
