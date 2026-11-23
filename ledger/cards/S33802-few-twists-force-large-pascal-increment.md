---
id: S33802
aliases: [S33802]
kind: theorem
title: few twists force a large Pascal increment - (p+1)|T| >= chi(D^m_3) + chi(D^m_2) + p chi(D^(m-3)_3) when the straddlers lie in p shared-stabilizer classes of X-weight >= 4
status: refereed
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S0311, S33801]
assumes: []
concludes: []
related: [S33286, S33292, S33421, S33561, S33800, S33804]
proofs: [attacks/round52-first-rungs/39-twist-rigidity.md]
referees: [attacks/round52-first-rungs/44-referee-39.md]
superseded_by:
tags: [Dicke, third-layer, growth-law, slice-and-lift]
lean:
statement_sha: 82aac0ea0db41aee
---

## Statement

Let $m\ge4$ and let $T$ be a finite set of stabilizer states on $m+1$ qubits with $\delta_{m+1,3}\in\operatorname{span}T$. Suppose that every $s\in T$ whose two slices at the first qubit are both nonzero satisfies $Q_gs=\lambda_gs$ for one of $p$ pairs $(Q_g,\lambda_g)$, each $Q_g$ a Hermitian Pauli operator of $X$-weight at least $4$ and $\lambda_g\in\{\pm1\}$. Then $(p+1)|T|\ge\chi(D^m_3)+\chi(D^m_2)+p\,\chi(D^{m-3}_3)$.

## Description

Proof: $T$ is covered by the terms with $x_0\equiv1$ (at most $|T|-\chi(D^m_3)$ of them, restrict $x_0=0$), the terms with $x_0\equiv0$ (at most $|T|-\chi(D^m_2)$), and the $p$ classes (each at most $|T|-\chi(D^{m-3}_3)$ by [[S33801]]); add. With $|T|=\chi(D^{m+1}_3)$ and $\iota(m)=\chi(D^{m+1}_3)-\chi(D^m_3)$ it reads $(p+1)\iota(m)+p\sum_{l=1}^3\iota(m-l)\ge\chi(D^m_2)$.

Consequences (route file, Corollary 1.3). If for every $m_0\le m<n$ some optimal decomposition of $D^{m+1}_3$ has its straddlers at some coordinate in at most $P$ such classes, then $(4P+1)\chi(D^n_3)\ge\sum_{m=m_0}^{n-1}\chi(D^m_2)$: the integrated increment law IIL3 [[S33421]] with $\epsilon=\frac1{4P+1}$, hence $\chi(D^n_3)\ge\frac{(n-m_0)(n+m_0-3)}{4(4P+1)}$ by [[S0311]]; $P=o(n)$ already gives [[S33281]]. Conversely, if $\chi(D^n_3)\le\Lambda n$ for all $n$, then for at least half of the $m<N$ (up to $O(1)$) the straddlers need $p(m)\ge\frac{m-1}{16\Lambda}-1$ classes. By [[S33800]] the classes are co-twisted families of the lifting identity [[S33561]] with twists of $X$-weight $\ge4$ (an anchored twist, of $X$-weight $2$, cannot serve as a $Q_g$; an anchored straddler must be covered through another of its stabilizers): a near-tight Pascal step at layer 3 needs linearly many distinct non-anchored twists. The bound is a covering LP; it gives nothing once the straddlers are spread over $\gtrsim\chi(D^m_2)$ classes, which is the diverse case [[S33803]].

## Evidence

`attacks/round52-first-rungs/39-twist-rigidity.md`, Section 1.3 (Theorem 1.3, Corollary 1.3).

## History

- 2026-11-22 created in round 52 by line 39.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/44-referee-39.md (fixes listed there).
