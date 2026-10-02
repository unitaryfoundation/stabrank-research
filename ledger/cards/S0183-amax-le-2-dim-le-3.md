---
id: S0183
aliases: [S0183]
kind: theorem
title: a_max(V) <= 2 for every stabilizer-spanned V of dimension <= 3; e_min(t) <= 2 for chi(t) <= 3
status: proved
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100, S0110, S0184]
related: [S0205, S0055, S0057, S0056]
proofs: [attacks/round25-exchange/05-small-rank-ground-truth.md]
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, rank-3, lattice]
statement_sha: a958df14a0790db2
---

## Statement

Let $V\subseteq\mathbb Q(i)^{2^n}$ be spanned by at most $3$ independent stabilizer states. Then every integral $t\in V$ satisfies $e^{\min}(V,t)\le2$, i.e. the exponent $a_{\max}(V)$ of $L_V/L_S(V)$ (route 01 Def 2.0) is at most $2$. Consequently $e^{\min}(t)\le2$ for every integral $t$ with $\chi(t)\le3$. The presented depth of an integral vector in a $3$-dimensional stabilizer basis can be $4$, and it is always reduced to $\le2$ by one pair exchange inside $V$: a $Z$-type Pauli pair $\{s,(-1)^\ell s\}$ replaced by the two halves, a pair $\{\tau s,\bar\tau s\}$ replaced by real phases, or an overlap-$1/2$ pair replaced by a piece and a twisted half.

## Description

Rank-3 ground truth for the exchange question [[S0057]]. By the configuration lemma [[S0184]] a deep web of size $3$ is same-flat, nested, a split, or a triangle of cosets; splits and triangles have multiplicity $\le2$ and presented depth $\le2$ directly; the nested case reduces to a pair after replacing $s_2$ by $\varpi^{-a}(s_2-\tau_0s_1)$ (a Clifford piece on a subflat); the same-flat case is a lattice computation in $R^2/L'$, $L'$ spanned by the difference vectors $(\tau(x)-1,\tau'(x)-1)$, showing presented depth $\ge3$ only for the triples $\{1,\tau,\bar\tau\}$ and $\{1,(-1)^\ell,i^\ell(-1)^{q'}\}$, both of which contain shallower bases. Minimality is not used: at rank $\le3$ depth is a lattice phenomenon. Example with presented depth $4$ and $\chi=3$: $\mathbf 1_{\{\ell=0\}}+\mathbf 1_{\{\ell=1,\,y_1y_2+y_3y_4=1\}}=\frac34\mathbf 1_A+\frac14(-1)^\ell\mathbf 1_A-\frac12(-1)^{q''}\mathbf 1_{\{\ell=1\}}$ on $\mathbb F_2^5$.

## Evidence

`attacks/round25-exchange/05-small-rank-ground-truth.md` Theorem 2.1, Example 2.2, Theorem 6.1.

## History

- 2026-10-02 created in round 25 by agent 05.
