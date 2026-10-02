---
id: S0167
aliases: [S0167]
kind: proposition
title: same-flat real pairs: the carry has rank 1 iff the coefficients are equal up to sign and the surviving quadric level set is a flat; rigid pairs never
status: proved
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0110, S0160]
related: [S0205]
proofs: [attacks/round25-exchange/04-F2-dependence.md]
referees: []
superseded_by:
tags: [exact, 2-adic, rank-2, rigid]
statement_sha: 3146f2fb0119b120
---

## Statement

Let $s=\tau\mathbf 1_A$ and $\tau'=\pm(-1)^qs$ with $q$ a non-affine quadratic function on the flat $A$, and let $u=(g_1+g_2(\pm(-1)^q))s$ with units $g_1,g_2\in R^\times$. Then $\chi(u)=1$ iff $g_1=\pm g_2$ (so that one level set of $q$ is killed) and the surviving level set $\{q=c\}$ is a flat, i.e. $q+c$ is a product of two affine functions. In particular if neither $q$ nor $q+1$ is a product of two affine functions (a rigid pair, [[S0110]]) then $\chi(u)=2$ for all units $g_1,g_2$.

## Description

The carry of a same-flat pair, which is always an extra $\mathbb F_2$-dependence, has full rank for rigid pairs whatever the coefficients. Pairs with a $\mu_4$-valued ratio or affine $q$ can have rank-1 carries (e.g. $(1-i^\ell)s=(1-i)\mathbf 1_{\{\ell=1\}}s$) and are Pauli-invariant sub-webs handled by [[S0205]].

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Prop 3.4.

## History

- 2026-10-02 created in round 25 by agent 04.
