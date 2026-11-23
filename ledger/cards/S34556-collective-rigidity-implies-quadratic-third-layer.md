---
id: S34556
aliases: [S34556]
kind: theorem
title: CR(c, eps) implies chi(D^n_3) >= min(c, eps/10) n^2 - O(1) and chi(T^M) = Omega(M^2); the n^(1+delta) form of CR gives the n^(1+delta) bound
status: refereed
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S0302, S34101]
assumes: [S34555]
concludes: [S33281]
related: [S34220, S34221, S34222, S34104, S34553]
proofs: [attacks/round52-first-rungs/62-collective-rigidity.md]
referees: [attacks/round52-first-rungs/66-referee-62.md]
superseded_by:
tags: [Dicke, third-layer, T-state, reduction, collective]
lean:
statement_sha: 0796b4ff1f716284
---

## Statement

If [[S34555]] holds with constants $c,\epsilon,n_0$, then $\chi(D^n_3)\ge c'n^2-C$ for all $n$, where $c'=\min(c,\frac\epsilon{10})$ and $C$ depends only on $c',n_0$; and $\chi(T^{\otimes M})\ge\frac{c'}{16}M^2-O(M)$ with $T=|0\rangle+e^{i\pi/4}|1\rangle$. If [[S34555]] holds with $cn^2$ replaced by $cn^{1+\delta}$ for some $0<\delta\le1$, then $\chi(D^n_3)\ge\min(c,\frac\epsilon{10})n^{1+\delta}-O(1)$.

## Description

Proof. Put $f(n)=\chi(D^n_3)$, $\Delta_5(n)=f(n)-f(n-5)$; choose $C$ with $c'n^2-C\le0$ for $n<n_0+5$ and induct. If $\Delta_5(n)<\epsilon n$, then by [[S34101]](a) at excess $0$ every optimal decomposition has $|T_{Q,\lambda}|\le\Delta_5(n)<\epsilon n$ for every non-diagonal Hermitian $(Q,\lambda)$, so by CR $f(n)\ge cn^2\ge c'n^2$. If $\Delta_5(n)\ge\epsilon n$, then $f(n)\ge c'(n-5)^2-C+\epsilon n\ge c'n^2-C$ because $10c'\le\epsilon$. Transfer as in [[S34221]]: $n=\lfloor M/4\rfloor+1$, $f(n)\le\chi(T^{\otimes(4n-4)})\le\chi(T^{\otimes M})$ ([[S0302]], monotonicity in $M$). The $n^{1+\delta}$ form: the same induction, with $(n-5)^{1+\delta}\ge n^{1+\delta}-5(1+\delta)n^\delta$ and $10\min(c,\frac\epsilon{10})n^\delta\le\epsilon n$.

The converse is trivial: a quadratic lower bound makes CR vacuous for every smaller $c$. So CR is the quadratic third layer restated with the strongly diverse case isolated, in absolute form; compare [[S34221]], whose hypothesis W$_\epsilon$ is relative and pointwise, and [[S34222]].

## Evidence

`attacks/round52-first-rungs/62-collective-rigidity.md`, Section 1.6 (Proposition 1.8).

## History

- 2026-11-22 created in round 52 by line 62.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/66-referee-62.md (fixes listed there).
