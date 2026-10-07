---
id: S0167
aliases: [S0167]
kind: proposition
title: same-flat real pairs: the carry has rank 1 iff the coefficients are equal up to sign and the surviving quadric level set is a flat; rigid pairs never
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0110, S0160]
related: [S0205]
proofs: [attacks/round25-exchange/04-F2-dependence.md]
referees: []
superseded_by: S0481
tags: [exact, 2-adic, rank-2, rigid]
statement_sha: 3146f2fb0119b120
---

## Statement

Let $s=\tau\mathbf 1_A$ and $\tau'=\pm(-1)^qs$ with $q$ a non-affine quadratic function on the flat $A$, and let $u=(g_1+g_2(\pm(-1)^q))s$ with units $g_1,g_2\in R^\times$. Then $\chi(u)=1$ iff $g_1=\pm g_2$ (so that one level set of $q$ is killed) and the surviving level set $\{q=c\}$ is a flat, i.e. $q+c$ is a product of two affine functions. In particular if neither $q$ nor $q+1$ is a product of two affine functions (a rigid pair, [[S0110]]) then $\chi(u)=2$ for all units $g_1,g_2$.

## Description

The carry of a same-flat pair, which is always an extra $\mathbb F_2$-dependence, has full rank for rigid pairs whatever the coefficients. Pairs with a $\mu_4$-valued ratio or affine $q$ can have rank-1 carries (e.g. $(1-i^\ell)s=(1-i)\mathbf 1_{\{\ell=1\}}s$) and are Pauli-invariant sub-webs handled by [[S0205]].

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Prop 3.4.

Referee (round 28 route 05, `attacks/round28-amax/05-referee-r25-04.md` Section 8): the criterion "$\chi(u)=1$ iff $g_1=\pm g_2$ and the surviving level set is a flat" and the rigid-pair conclusion are correct (re-derived; brute-force check against all 1080 stabilizer states on 3 qubits, `scripts/r28_05_checks.py` check B, 3584 triples, 0 mismatches). The gloss "i.e. $q+c$ is a product of two affine functions" is false: $\{q=c\}$ is a flat iff $q+c+1$ is a product of two affine functions (then $\{q=c\}=\{\ell_1=\ell_2=1\}$). Counterexample $q=x_1x_2$ on $\mathbb F_2^2$: $q+0$ is a product but $\{q=0\}$ has three points; $\{q=1\}$ is a point but $q+1$ is not a product. Corrected statement: [[S0481]].

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-07 deprecated by the referee of round 28 route 05: the "i.e." gloss in the Statement is off by the constant 1 (see Evidence); superseded by S0481, which keeps the content with the gloss fixed.
