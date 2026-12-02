---
id: S42092
aliases: [S42092]
kind: computation
title: affine cost of small T gadgets - the support of any postselected-Clifford image of k <= 5 T states can be made affine at any of its points by at most floor(k/2) affine conditions (exact maxima 0, 1, 1, 2, 2)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42084-gadget-cost
uses: [S0001, S42260]
related: [S42261, S42265, S42093, S42084]
proofs: [attacks/auto-S42084-gadget-cost/README.md#01-gadget-cost, attacks/auto-S42084-gadget-cost/gadget_cost.py, attacks/auto-S42084-gadget-cost/gadget_cost5.py]
referees: [attacks/auto-S42084-gadget-cost/referees.md#02-referee-s42092]
tags: [T-count, T-state, computation, barrier]
statement_sha: a806f52c50126cbb
---

## Statement

For a vector $\psi$ on $s$ qubits that is a postselected-Clifford image of $|T\rangle^{\otimes k}$ (as in [[S42260]]), let $P$ be the affine hull of $\mathrm{supp}\,\psi$ and, for $g\in\mathrm{supp}\,\psi$, let $c_g(\psi)$ be the least codimension in $P$ of an affine subspace $B$ with $g\in B\subseteq\mathrm{supp}\,\psi$. Let $c^*(k)$ be the maximum of $c_g(\psi)$ over all $s$, all such $\psi$ and all $g$. Then $c^*(1)=0$, $c^*(2)=1$, $c^*(3)=1$, $c^*(4)=2$ and $c^*(5)=2$; in particular $c^*(k)\le\lfloor k/2\rfloor$ for $k\le5$, and for $k\le3$ the zero set of every such $\psi$ inside $P$ is empty or affine.

## Description

Every image has $\psi(z)=\kappa(z)F(\varphi(z))$ on an affine $P'\supseteq\mathrm{supp}\,\psi$, with $|\kappa|$ constant, $\varphi$ affine and $F(a,\nu)=\sum_{u\in\mathbb F_2^d}\omega^{|a+Eu|}i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$ on $\mathbb F_2^{k+d}$ (stabilizer standard form; every such $F$ occurs). Pulling back an affine subspace inside $\mathrm{supp}\,F$ never raises codimension, so $c^*(k)$ is the maximum cost of $\mathrm{supp}\,F$ over the finitely many $(E,l,q)$; cost $\le1$ at every point iff the zero set is empty or affine, and $c_g\le2$ is decided exactly by removing one functional and testing whether $0$ lies in an affine hull. Zero tests are exact in $\mathbb Q(\zeta_8)$. Counts: $3,15,135,2295,75735$ functions; $2,5,16,207,2240$ distinct zero sets; $0,0,0,30,300$ non-affine. The maxima are attained by the check of [[S42261]] ($k=2$) and by $B(3,1)$-type supports ($k=4$, compare [[S42265]]). (The affine hull $P$ in the Statement may be smaller than $P'$; cost within $P$ is at most cost within $P'$, and the values $1$ and $2$ are attained with $P=P'$.)

Reading: gadgets of at most five $T$ states buy at most one dimension of restriction per two $T$ states, the price of the two-way check. Used by the rank bound for gadget circuits [[S42093]].

## Evidence

`attacks/auto-S42084-gadget-cost/README.md#01-gadget-cost` (Lemmas 1 to 3, table); `gadget_cost.py 4` for $k\le4$ and `gadget_cost5.py 5` for $k=5$ (numpy), both through `scripts/run_capped.py --gib 2`; `gadget_cost5.py 4` reproduces the $k=4$ row.

## History

- 2026-12-02 Computed by agent B (pull request 79); awaiting a referee.
- 2026-12-02 referee (`attacks/auto-S42084-gadget-cost/referees.md#02-referee-s42092`), fresh-context subagent given the Statement, the proof file, the scripts and the cards used: Correct. Lemma 1 covers every image with no case lost, Lemmas 2 and 3 hold, the code enumerates every $(D,l,q)$ with an exact zero test and decides $c_g\le2$ exactly; the values are attained with the hull definition (check slice, uniform ball state of [[S42260]], padding). The referee checked the counts and the $k=2$ row by hand and did not rerun the scripts. Minor remarks (even part of the $\mathbb Z_4$ coefficients, $P$ versus $P'$, padding and the $k\le3$ transfer to the hull, cite [[S42260]] for $k=4$) applied in the proof file. Status set to refereed.
