---
id: S0180
aliases: [S0180]
kind: lemma
title: rank-2 support lemma for unit-supported targets (distinct flats depth 0, same flat depth exactly 2)
status: proved
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100, S0110]
related: [S0205, S0105]
proofs: [attacks/round25-exchange/05-small-rank-ground-truth.md]
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, rank-2]
statement_sha: a5076df9dbb5a84d
---

## Statement

Let $t$ be a vector with $|t(x)|=1$ on its support $S$ and $S$ not an affine flat, and let $t=c_1\tau_1\mathbf 1_{A_1}+c_2\tau_2\mathbf 1_{A_2}$ with two independent stabilizer states (unnormalised, $\mu_4$-valued Clifford phases). If $A_1\ne A_2$ then $c_1,c_2$ are units and either (N) $A_1\subsetneq A_2$ with $\mathrm{codim}_{A_2}A_1\ge2$ and $S=A_2\setminus A_1$, or (X) $A_1,A_2$ incomparable and $S=A_1\triangle A_2$; in both cases $S$ contains a flat of dimension $\max_j\dim A_j-1$ and $|S|\le2^{m(S)+2}-2$, $m(S)$ the largest dimension of a flat inside $S$. If $A_1=A_2=A$ then $A\supsetneq S$, $\mathbf 1_S$ has degree exactly $2$ as an $\mathbb F_2$-polynomial on $A$, the pair is $\{\tau_1\mathbf 1_A,\tau_1(-1)^{\mathbf 1_S}\mathbf 1_A\}$ up to scalars, and $v_\varpi(c_1)=v_\varpi(c_2)=-2$.

## Description

The unit-support hypothesis is what makes rank-2 depth rigid: on a point covered by one flat the coefficient is a unit; on a point covered by both, a sum of two elements of $\mu_4$ never has modulus $1$, so double-covered points are off the support (case X) or the whole target is a scalar times $\tau_1\mathbf 1_S$ with $(-1)^{\mathbf 1_S}$ a Clifford phase (same flat). Depth $1$ never occurs. Route 01's rigid vector $t_1$ ([[S0105]]) escapes because it carries the non-unit value $i-1$. This is Lemma 1.1 and Lemma 1.2 of the route file; it reconciles [[S0110]] with the six-ray pair spans of [[S0205]].

## Evidence

`attacks/round25-exchange/05-small-rank-ground-truth.md` section 1.2.

## History

- 2026-10-02 created in round 25 by agent 05.
