---
id: S34101
aliases: [S34101]
kind: theorem
title: every non-diagonal Pauli is shared boundedly - at most e + chi(D^n_3) - chi(D^(n-5)_3) terms of a decomposition of D^n_3 with excess e, and few twists of any weight force a large Pascal increment
status: refereed
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S0311, S0314, S33801, S33802, S34100]
assumes: []
concludes: []
related: [S33421, S33800, S33803, S33804, S34102]
proofs: [attacks/round52-first-rungs/46-skip-states-and-TD.md]
referees: [attacks/round52-first-rungs/51-referee-46.md]
superseded_by:
tags: [Dicke, third-layer, structure, projection, growth-law]
lean:
statement_sha: cd6f9953e738d387
---

## Statement

Let $n\ge5$ and let $T$ be a finite set of stabilizer states with $\delta_{n,3}=\sum_{|x|=3}|x\rangle\in\operatorname{span}T$ and $|T|=\chi(D^n_3)+e$.
(a) For every Hermitian Pauli operator $Q=\omega X^SZ^z$ with $S\ne\emptyset$ and each $\lambda\in\{\pm1\}$, at most $e+\chi(D^n_3)-\chi(D^{n-5}_3)$ elements $s\in T$ satisfy $Qs=\lambda s$.
(b) For every nonempty $S\subseteq[n]$, at most $e+\chi(D^n_3)-\chi(D^{n-|S|}_3)$ elements of $T$ are supported on $\{x:\sum_{i\in S}x_i\equiv1\}$.
(c) Let $n=m+1$, $m\ge4$, fix a coordinate $i$, and suppose the elements $s\in T$ with $\langle0|_is\ne0\ne\langle1|_is$ all lie in $\bigcup_{g\le p}\{s:Q_gs=\lambda_gs\}$ for Hermitian Paulis $Q_g$ with nonzero $X$-part. Then $(p+1)|T|\ge\chi(D^m_3)+\chi(D^m_2)+p\,\chi(D^{m-4}_3)$.

## Description

(a) is [[S34100]] at $X$-weight $2$, [[S33801]](i) at odd $X$-weight (bound $e$), and [[S33801]](ii) at even $X$-weight $\ge4$ (bound $e+\chi(D^n_3)-\chi(D^{n-4}_3)$), with monotonicity [[S0314]]. (b): $\frac12(I+Z^S)$ kills those terms and $\langle0_S|\frac12(I+Z^S)\delta_{n,3}=\delta_{n-|S|,3}$; line 39 had $|S|\le2$. (c) is the proof of [[S33802]] with the per-class bound of (a); it now covers every twist, anchored or not ([[S33800]]: every straddler has a twist, all of nonzero $X$-part).

Consequences (route file, Corollary 2). If optimal decompositions of $D^{m+1}_3$ have their straddlers covered by at most $P$ twist classes for $m_0\le m<n$, then $(5P+1)\chi(D^n_3)\ge\sum_{m=m_0}^{n-1}\chi(D^m_2)$, i.e. IIL3 ([[S33421]]) with $\epsilon=\frac1{5P+1}$, with no anchored exception. If $\chi(D^n_3)\le\Lambda n$ for all $n$, then for at least half of the $m<N$ (up to $O(1)$) every choice of twists uses at least $\frac{m-1}{20\Lambda}-1$ distinct ones ([[S0311]]). In particular every optimal decomposition of $D^n_3$ is strongly $(\chi(D^n_3)-\chi(D^{n-5}_3))$-diverse, which is the dichotomy of [[S34102]].

## Evidence

`attacks/round52-first-rungs/46-skip-states-and-TD.md`, Section 1.2 (Corollary 2) and Proposition 5 (F2).

## History

- 2026-11-22 created in round 52 by line 46.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/51-referee-46.md (fixes listed there).
