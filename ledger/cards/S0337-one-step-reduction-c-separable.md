---
id: S0337
aliases: [S0337]
kind: theorem
title: one-step reduction: if every optimal decomposition of psi_{a,b} (a, b >= a0) is c-separable then gamma(a,b) >= (c/2) ab - (c a0/2)(a + b)
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0316]
related: [S0336, S0320]
proofs: [attacks/dicke-program/proofs/quadratic_weight2.tex, attacks/round36-referee/referee-N57.md]
referees: [attacks/round36-referee/referee-N111.md]
superseded_by:
tags: [W-state, lower-bound, reduction]
statement_sha: f6efaab2e3ab5597
---

## Statement

For a decomposition $T$ of $\psi_{a,b}$ and a Pauli projector $\Pi=(\mathbb 1+\epsilon Q_{u,v})/2$, the drop of $(u,v,\epsilon)$ on $T$ is $|T|-\dim\mathrm{span}\{\Pi s:s\in T\}$. For $c>0$, $T$ is $c$-separable if some $(u,v,\epsilon)$ with $|u_L|\ge2$ has drop at least $cb$ on $T$, or some $(u,v,\epsilon)$ with $|u_R|\ge2$ has drop at least $ca$. If for some $c>0$ and $a_0\ge1$ every optimal decomposition of $\psi_{a,b}$ with $a,b\ge a_0$ is $c$-separable, then for all $a,b\ge1$: $\gamma(a,b)\ge\frac c2ab-\frac{ca_0}2(a+b)$; in particular $\gamma(m,m)\ge\frac c2m^2-ca_0m$.

## Description

`proofs/quadratic_weight2.tex`, Theorem (one-step reduction), the private note on sector counting, common symmetries, and the one-step reduction for $\chi(W_a\otimes W_b)$ (not yet a series note). A projection with a weight-two $X$-part on one side maps $\psi_{a,b}$ to a copy of $\psi_{a-2,b}$ or $\psi_{a,b-2}$ up to a stabilizer factor; a drop of $cb$ per two rows accumulates to $(c/2)ab$. Same note: sector counting over an isotropic group $S$ of dimension $m$ gives $|T|\ge\sum_\sigma\chi(\Pi_\sigma\phi)/\max_s2^{m-m_s}$ and stops at linear bounds (Theorem 1 and Proposition 2 there). The hypothesis is the open question [[S0336]].

## Evidence

`attacks/dicke-program/proofs/quadratic_weight2.tex` (Sections 2 and 4); scripts and logs `attacks/dicke-program/proofs/quadratic_weight2_data/` (`kstar_table.py`, `drop_profile.py`, `sector_check.py`).

## History

- 2026-10-02 card created from the private note quadratic_weight2.tex of the Dicke program (not in the vetted series).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N111.md`): Correct. N57's proof closes: $(\Pi\psi)|_F=\frac12\psi_{a-2,b}$ gives $\gamma(a,b)\ge cb+\gamma(a-2,b)$, symmetrically on the right, and $cb+f(a-2,b)=f(a,b)+ca_0$ closes the induction. Base case and last clause rechecked. |
