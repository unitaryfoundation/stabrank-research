---
id: S32802
aliases: [S32802]
kind: theorem
title: Schmidt-rank-4 terms are charged at rate 2^(-dim of R-support) - sum over T_4 of 2^(-d~_s) <= 14 (|T| - chi(phi)) for decompositions of W_3 (x) phi
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0363, S0373, S32800, S32801]
related: [S0367, S0368, S0350]
proofs: [attacks/round52-first-rungs/01-lambda3-entangled.md]
referees: [attacks/round52-first-rungs/06-referee-01.md]
superseded_by:
tags: [W-state, lower-bound, structure, entangled-terms]
lean:
statement_sha: 40b712c8dfa70b27
---

## Statement

In the setting of [[S32800]], for $s\in T$ with reduced state of rank $4$ on $L$ let $\tilde d_s$ be the dimension of its $R$-support (the affine flat of $y$ with $(\mathbb 1\otimes\langle y|)s\ne0$), and $T_4$ the set of such terms. Then $\sum_{s\in T_4}2^{-\tilde d_s}\le14\,(|T|-\chi(\phi))$. Consequently, if every $s\in T_4$ has $\tilde d_s\le d$, then $|T|\ge\frac{K_d}{K_d-1}\chi(\phi)$ with $K_d=\frac{56}5+14\cdot2^d$; for $\phi=W_b$ the slope of $|T|/b$ in this class is at least $\frac12\cdot\frac{K_d}{K_d-1}>\frac12$.

## Description

Proposition B and Corollaries B1, B2 of the route file. Two families of functionals send $W_3\otimes\phi$ to a nonzero multiple of $\phi$ and stabilizer states to stabilizer states or zero, so each annihilates at most $|T|-\chi(\phi)$ terms: (F1) $s\mapsto s_{e_k}+\omega Z^cs_{111}$ (an $L$-projection with $X$-part $e_i+e_j$ and $Z$-type $R$-part, then the row $e_k$, as in [[S0363]]); (F2) $s\mapsto(\langle e_i|+\langle e_j|)\otimes\mathbb 1\,(\mathbb 1+\epsilon Z_j\otimes Z^\alpha)s$, which kills the target's second half because $\langle e_i+e_j|Z_jW_3\rangle=0$. By [[S32801]] a Schmidt-rank-4 term is $k$-aligned (F1 kills it for a uniformly random $(\omega,c)$ with probability $2^{-d-2}$, $d$ the slice dimension) or $L$-classical (F2 kills it for a uniformly random $(\epsilon,\alpha)$ with probability at least $2^{-\tilde d-1}$); average and add ($3\cdot4+2=14$). With [[S32800]]: if $\lambda(3)=\frac12$, every optimal decomposition $T$ of $\psi_{3,b}$ satisfies $(|T|-t_4)+\sum_{T_4}2^{-\tilde d_s}\le25.2\,(\gamma(3,b)-\lceil b/2\rceil)=o(b)$, so all but $o(b)$ terms have Schmidt rank $4$ and $R$-dimension tending to infinity. The obstruction left is [[S32805]]. On the block decomposition of $\psi_{3,3}$ family (F2) is attained with equality.

## Evidence

`attacks/round52-first-rungs/01-lambda3-entangled.md`, Sections 1.6 and 1.7.

## History

- 2026-11-21 created in round 52 by line 01.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/06-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
