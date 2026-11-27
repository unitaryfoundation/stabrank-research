---
id: S34670
aliases: [S34670]
kind: proposition
title: the structural clause of CR is used only through S34101(a) - at a slow step CR says exactly chi(D^n_3) >= c n^2, and the numerical disjunction CR^num already gives the quadratic bound
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S34101]
assumes: []
concludes: []
related: [S34555, S34556, S34104, S34220, S34221, S34222, S34223, S33951]
proofs: [attacks/round52-first-rungs/66-referee-62.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, diversity, collective, reformulation]
lean:
statement_sha: 2301b6a842666e6e
---

## Statement

Let $f(n)=\chi(D^n_3)$ and $\Delta_5(n)=f(n)-f(n-5)$ (with $f(k)=0$ for $k<3$). For $c,\epsilon>0$ and $n\ge5$ let $\mathrm{CR}_n(c,\epsilon)$ be the assertion: every set $T$ of $f(n)$ stabilizer states with $\sum_{|x|=3}|x\rangle\in\operatorname{span}T$ and $|T|<cn^2$ has a Hermitian Pauli operator $Q$ with nonzero $X$-part and $\lambda\in\{\pm1\}$ with $|\{s\in T:Qs=\lambda s\}|\ge\epsilon n$.
(a) If $\Delta_5(n)<\epsilon n$, then $\mathrm{CR}_n(c,\epsilon)$ holds if and only if $f(n)\ge cn^2$.
(b) If for some $n_0$ and every $n\ge n_0$ one has $f(n)\ge cn^2$ or $\Delta_5(n)\ge\epsilon n$, then $f(n)\ge\min(c,\frac\epsilon{10})n^2-C$ for all $n$, with $C$ depending only on $c,\epsilon,n_0$.
(c) Consequently the following are equivalent: [[S34555]] for some constants; the disjunction of (b) for some constants; $f(n)\ge c_0n^2$ for some $c_0>0$ and all large $n$.

## Description

Referee line 66 on line 62. This is the same phenomenon that referee 51 found for TD$^\star$ ([[S34104]], [[S34222]]).

Proof of (a). By [[S34101]](a) at excess $0$, every optimal $T$ has all non-diagonal classes of size $\le\Delta_5(n)<\epsilon n$. So the conclusion of $\mathrm{CR}_n$ fails for every optimal $T$, and $\mathrm{CR}_n$ holds iff its hypothesis $|T|=f(n)<cn^2$ fails.

Proof of (b). This is the induction of [[S34556]]: $C=c'(n_0+5)^2$ and $c'=\min(c,\frac\epsilon{10})$. In the second case, $c'(n-5)^2+\epsilon n\ge c'n^2$.

Proof of (c). (a) gives the first implication, (b) the second. The third holds because a quadratic bound with constant $c_0$ makes $\mathrm{CR}_n(c,\epsilon)$ vacuous for $c<c_0$ and large $n$.

Meaning. The shared-Pauli clause of CR is never used positively. At every step where S34556 invokes CR, the clause is impossible, so a proof of CR must exclude small optimal decompositions outright at slow steps. CR is a proof template for the quadratic third layer ("derive a large shared class, contradict S34101(a)"), not a weakening of it.

The barrier for proofs from covering, restriction and sharing constraints with quadratic floors $F(j)=c_0j^2$ fed in is the scaled system $\bar T_W$, $W=c_0(n-1)^2$, of [[S33951]] and [[S34223]], for $c_0<\min(c,\frac\epsilon8)$. The unscaled system of weight $n-2$ violates such floors.

## Evidence

`attacks/round52-first-rungs/66-referee-62.md`, Section 1.1.

## History

- 2026-11-22 created in round 52 by referee line 66.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
