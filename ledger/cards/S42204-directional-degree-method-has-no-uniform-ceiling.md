---
id: S42204
aliases: [S42204]
kind: proposition
title: the directional-degree certificate has no constant ceiling - J_(k,d) is a proper subspace whenever (d+1) log(1+(N-1)/k) > log |Stab_n|, so nonzero certificates exist with k/d up to (1-o(1)) (N-1)/ln|Stab_n|
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42007-symmetric-rank-methods
uses: [S0001, S42200]
assumes: []
concludes: []
related: [S42006, S42007, S42002]
proofs: [attacks/auto-S42007-symmetric-rank-methods/03-directional-degree.md]
referees: [attacks/auto-S42007-symmetric-rank-methods/05-referee-A.md, attacks/auto-S42007-symmetric-rank-methods/06-referee-B.md]
superseded_by:
tags: [certificate, barrier, polynomial-method, fat-points]
lean:
statement_sha: 325e5663af081ece
---

## Statement

Let $N=2^n$, $S=\mathrm{Stab}_n$ (one vector per ray), $k>d\ge1$, and $J_{k,d}$ as in [[S42200]]. If
$$\binom{k+N-1}{N-1}\ >\ |S|\binom{k-d+N-2}{N-1},$$
then $J_{k,d}\ne\mathrm{Sym}^k(\mathbb C^N)$, and every $\psi$ outside a proper Zariski-closed subset of $\mathbb C^N$ has $\psi^{\otimes k}\notin J_{k,d}$. The hypothesis holds when $(d+1)\ln(1+\frac{N-1}k)>\ln|S|$.

## Description

What it says. Each stabilizer point imposes at most $\binom{\mu+N-2}{N-1}$ linear conditions on degree-$k$ forms vanishing to order $\mu=k-d$ there, so such forms exist when the count above holds; a nonzero form is nonzero at a generic point. Letting $k\to\infty$ with $d+1=\eta k$ gives certificates with $k/d\ge(1-o(1))(N-1)/\ln|S|\approx2.885\,N/n^2$, and for $k=n^C$ one may take $d=\frac n2+\frac C2\log_2n+O(1)$.

Why it matters. The uniform-count rank methods are capped at certifying a constant ([[S42002]], [[S42006]]; the symmetric count at about $0.29k$, [[S42007]]). This card says the directional-degree certificate [[S42200]] has no such cap: over all states it reaches an exponential rank. It does not say anything about $T^{\otimes n}$; that is [[S42202]].

Proof. `03-directional-degree.md`, Proposition 2.6: $\dim(I_S^{(\mu)})_k\ge\binom{k+N-1}{N-1}-|S|\binom{\mu+N-2}{N-1}$, and $J_{k,d}^\perp=(I_S^{(\mu)})_k$ (Propositions 1.2, 2.1 there). If $\psi^{\otimes k}\in J_{k,d}$ for all $\psi$ in a nonempty Zariski-open set, then for all $\psi$, and powers span $\mathrm{Sym}^k$, contradiction. The ratio $\binom{k+N-1}{N-1}/\binom{\mu+N-2}{N-1}=\prod_{j=\mu}^k(1+\frac{N-1}j)\ge(1+\frac{N-1}k)^{d+1}$.

## Evidence

`attacks/auto-S42007-symmetric-rank-methods/03-directional-degree.md`, Propositions 1.2, 2.1, 2.5, 2.6.

## History

- 2026-12-02 created by agent E (pull request 19).
- 2026-12-02 refereed: Correct by two independent fresh-context referees (`05-referee-A.md`, `06-referee-B.md`). Title reworded after referee B: for generic states the certificate is true but says nothing new (generic $\chi=N$).
