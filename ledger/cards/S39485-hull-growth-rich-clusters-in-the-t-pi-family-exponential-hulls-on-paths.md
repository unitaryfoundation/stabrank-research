---
id: S39485
aliases: [S39485]
kind: proposition
title: hull growth is not fixed by stall-type structure - rank-one families of the GL_m-twisted states t_pi (near-full, maximally entangled, incoherent) form one merging cluster with hull 2|V|, while path families with linear peak 3s-2 have merging clusters with hull 4^(q-1)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S2300, S38253, S4451]
assumes: []
concludes: []
related: [S2301, S4394, S4452, S4465, S39480, S39486, S39487]
proofs: [attacks/round60-skeleton-uncertainty/03-structured-elimination.md]
referees: [attacks/round60-skeleton-uncertainty/09-referee-03.md]
superseded_by:
tags: [calibration, hull, block-elimination, W-tower, quadratic-uncertainty-principle, round60]
lean:
statement_sha: fabd132c3da7b1af
---

## Statement

The hull of a set of stabilizer states is the smallest stabilizer code containing it.
(a) Let $C$, $R'$ be sets of $m$ qubits, $t_\pi=\sum_{x\in\mathbb F_2^m}|x\rangle_C|\pi x\rangle_{R'}$ as in S38253(i), $\pi_0\in GL_m(\mathbb F_2)$, $0\ne u\in\mathbb F_2^m$, $V\le\mathbb F_2^m$ a subspace with $\pi_v:=\pi_0+uv^{\mathsf T}$ invertible for all $v\in V$. The $|V|$ states $t_{\pi_v}$ have full $C$-support and Schmidt rank $2^m$ across $C|R'$, every two of them have normalized overlap $\frac12$, and their hull has dimension $2|V|$.
(b) For the path family of S4451(3) (edges $f_1,\dots,f_{s-1}$, $\pi_f=(-1)^{x_fy_f}$ on disjoint two-bit blocks, $\phi_{v_i}=\prod_{j\le i}\pi_{f_j}$ on $\mathbb F_2^n$), consecutive phases have overlap $\frac12$, and the hull of $\{\phi_{v_{i_0}},\dots,\phi_{v_{i_0+q-1}}\}$ in the diagonal (Weyl) picture has dimension $4^{q-1}$; the span has $\sup\|f\|_\infty^2/\mathbb E|f|^2=3s-2$.

## Description

Calibration for the code-dimension lever of S39480 (the $M$ side). (a) The family that S38253(i) built to satisfy every two-point kill inequality of a stall (near-full, twisted, incoherent, maximally entangled) contains merging clusters whose hull is linear in their size, far below the S2300(2) bound $(2s)^{2(q-1)}$. So the stall properties (S38251, S38253) do not force exponential hulls, and the rich-cluster hypothesis S39486 is not refuted by them. (b) A family whose peak is linear has exponential hulls along the merging run of S2300(3): code hulls overcharge chains, so the $M$ side is a sufficient measure, not a necessary one. On paths the cheap mechanism is exact independence (leverage adds across a glue, S4451), which does not iterate (S4452); S4465 replaces the code step for block-additive clusters but does not iterate either.

Proof. (a) The signed stabilizer group of $t_\pi$ is $\{X^xZ^{\pi^{\mathsf T}z}\otimes X^{\pi x}Z^z:x,z\}$ with all signs $+1$. An element is common to the family iff $(\pi_v-\pi_{v'})x=0$ and $(\pi_v-\pi_{v'})^{\mathsf T}z=0$ for all $v,v'$, i.e. $x\in V^\perp$ and $u\cdot z=0$ (if $V\ne0$): dimension $(m-\dim V)+(m-1)$ out of $2m$, hull dimension $2^{1+\dim V}$. Overlap: $2^{-m}|\ker(\pi_v-\pi_{v'})|=\frac12$. (b) Each full-support phase is stabilized by a graph $\{\theta X^uZ^{w(u)}\}$ over all translations; a translation $u$ is common to the cluster iff the twists of the relative phases $\prod\pi_{f_j}$ vanish, and the twist of $(-1)^{xy}$ along $(a,b)$ is the linear form $(b,a)$; so $u$ avoids the $q-1$ blocks $f_{i_0+1},\dots,f_{i_0+q-1}$ and the code has dimension $2^n/2^{n-2(q-1)}$. Overlap: $|\mathbb E\pi_f|=\frac12$. The peak is S4451(3) with $\eta_f=\frac12$.

## Evidence

`attacks/round60-skeleton-uncertainty/03-structured-elimination.md` §1.6 (Proposition F).

## History

- 2026-11-23 created in round 60 by line 03 (structured block elimination).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/09-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
