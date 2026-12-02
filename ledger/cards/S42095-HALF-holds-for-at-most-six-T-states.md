---
id: S42095
aliases: [S42095]
kind: computation
title: HALF for k <= 6 - the support of any postselected-Clifford image of k <= 6 T states contains through each point an affine subspace of codimension at most floor(k/2) in its hull, and floor(k/2) is attained (c* = 0, 1, 1, 2, 2, 3)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42094-half-cost
uses: [S42260, S42261]
related: [S42094, S42096, S42084, S42265]
proofs: [attacks/auto-S42094-half-cost/README.md#01-half-k6, attacks/auto-S42094-half-cost/half_cost.py, attacks/auto-S42094-half-cost/half_cost.log]
referees: [attacks/auto-S42094-half-cost/referees.md#02-referee-s42095]
tags: [T-count, T-state, computation, barrier]
statement_sha: f7bbb76db84365b7
---

## Statement

With $c^*(k)$ the maximum, over all $s$, all postselected-Clifford images $\psi\ne0$ of $|T\rangle^{\otimes k}$ on $s$ qubits (as in [[S42260]]) and all $g\in\mathrm{supp}\,\psi$, of the least $\dim P-\dim B$ over affine $B$ with $g\in B\subseteq\mathrm{supp}\,\psi$, where $P$ is the affine hull of $\mathrm{supp}\,\psi$: $c^*(k)=\lfloor k/2\rfloor$ for $0\le k\le6$. In particular the conjecture [[S42094]] holds for $k\le6$.

## Description

Every image is $\kappa(z)F(\varphi(z))$ with $\varphi$ affine and $F(a,\nu)=\sum_{u\in\mathbb F_2^d}\omega^{|a+Eu|}i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$; pulling back never raises the cost. New here: the zero set of $F$ is invariant under the $d$-dimensional translation group $\{(Ev,(\mathrm{diag}\,l+B_q)v)\}$, so the cost is computed in a $k$-dimensional quotient (in particular $c^*(k)\le k$). The enumeration covers $\sum_d\binom kd_2 2^d2^{\binom d2}$ functions ($4922775$ for $k=6$, $10323$ distinct zero sets in the quotient, cost histogram $1/3206/6250/866$ for costs $0$ to $3$), with exact zero tests in $\mathbb Z[\omega]$ and a complete search over functionals. The lower bound $c^*(2m)\ge m$ comes from tensor powers of the two-way check of [[S42261]]. The rows $k\le5$ agree with the independent run of pull request 79 (card S42092 there), which worked without the quotient.

Reading: gadgets of at most six $T$ states buy at most one dimension of affine restriction per two $T$ states. $k=7$ ($2^{28}$ functions with $d=7$) was not run.

## Evidence

`attacks/auto-S42094-half-cost/README.md#01-half-k6` (Lemmas 1 to 5, Computation); `half_cost.py 1 5` and `half_cost.py 6 6` through `scripts/run_capped.py` (numpy), output in `half_cost.log`.

## History

- 2026-12-02 Computed by agent B (round `attacks/auto-S42094-half-cost`); awaiting a referee.
- 2026-12-02 referee (`attacks/auto-S42094-half-cost/referees.md#02-referee-s42095`), fresh-context subagent given the Statement, the proof file, the script, the log and the cards used: Correct. Lemmas 1 to 5 rederived (the quotient identity checked by substitution, $R$ a complement of $\Gamma$ with matching codimensions), the code read line by line (subspace enumeration, pivots, quotient index, exponent, exact four-channel zero test, complete functional search), function counts checked by hand, the $k=6$ witness checked to have cost exactly $3$; the referee did not run the script. Minor remarks (tensor products of images are images, the case $k=0$, the counts of zero sets depend on coordinates) applied in the proof file. Status set to refereed.
