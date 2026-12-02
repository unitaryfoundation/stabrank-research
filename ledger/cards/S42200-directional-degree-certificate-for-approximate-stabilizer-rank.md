---
id: S42200
aliases: [S42200]
kind: theorem
title: directional-degree certificate - if the k-th power of psi is at distance more than sqrt(1-(1-delta^2)^k) from J_(k,d) = span of s^(d+1) y over stabilizer s, then chi_delta(psi) >= k/d
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42007-symmetric-rank-methods
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S42006, S42007, S42002, S42201, S42202, S41800]
proofs: [attacks/auto-S42007-symmetric-rank-methods/04-reduction.md, attacks/auto-S42007-symmetric-rank-methods/03-directional-degree.md]
referees: [attacks/auto-S42007-symmetric-rank-methods/05-referee-A.md, attacks/auto-S42007-symmetric-rank-methods/06-referee-B.md]
superseded_by:
tags: [certificate, approximate-rank, polynomial-method, fat-points, NORM-BASED]
lean:
statement_sha: ca7183aa28e662bf
---

## Statement

Let $n\ge1$, $N=2^n$, $S$ the set of $n$-qubit stabilizer states, and integers $k>d\ge1$. Let
$$J_{k,d}=\mathrm{span}\{s^{d+1}\cdot y:\ s\in S,\ y\in\mathrm{Sym}^{k-d-1}(\mathbb C^N)\}\subseteq\mathrm{Sym}^k(\mathbb C^N)\subseteq(\mathbb C^N)^{\otimes k},$$
with $\cdot$ the symmetric product. If $\psi$ is a unit vector, $0<\delta<1$ and
$$\mathrm{dist}\big(\psi^{\otimes k},J_{k,d}\big)\ >\ \sqrt{1-(1-\delta^2)^k},$$
then $\chi_\delta(\psi)\ge k/d$.

## Description

What it says. A new kind of certificate for approximate stabilizer rank. If $\varphi=\sum_{j\le r}c_js_j$ with $dr<k$, every term of the multinomial expansion of $\varphi^{\otimes k}$ contains some $s_j$ at least $d+1$ times, so $\varphi^{\otimes k}\in J_{k,d}$. Rotating the best approximant onto $\psi$ costs $\sqrt{1-|\langle\psi|\hat\varphi\rangle|^{2k}}$. The hypothesis holds whenever the distance exceeds $\sqrt k\,\delta$, so the certificate is usable at polynomially small error, which [[S41581]] converts to fixed error ([[S42203]]).

Dual form. $J_{k,d}^\perp$ (apolarity pairing) is the space of degree-$k$ forms $f$ with $\partial_s^{d+1}f\equiv0$ for every stabilizer $s$ ("degree at most $d$ along every stabilizer direction"), equivalently forms vanishing to order $k-d$ at every stabilizer point of $\mathbb P^{N-1}$: a fat-point linear system $(I_S^{(k-d)})_k$, with $J_{k,d}$ its Macaulay inverse system. `03-directional-degree.md`, Propositions 1.2 and 2.1. Such an $f$ with $f(\psi)\ne0$ certifies $\chi(\psi)\ge k/d$ exactly.

Why it matters. It is a pattern-refined method in the sense of Observation 4.6 of `attacks/auto-S42005-bilinear-rank-methods/01-barrier.md`, not a uniform-count rank method, so the barriers [[S42002]] and [[S42006]] do not apply; [[S42204]] shows its ceiling over all states is exponential in $n$. Whether it certifies anything superquadratic for $T^{\otimes n}$ is Conjecture DD ([[S42202]]).

Proof. `04-reduction.md`, Step 1: take $\varphi=P_W\psi$ for a span $W$ of $r<k/d$ stabilizer states; $\|\varphi\|^2\ge1-\delta^2$; $\hat\varphi^{\otimes k}\in J_{k,d}$ by the pigeonhole on multinomial exponents; $\|\psi^{\otimes k}-\langle\hat\varphi|\psi\rangle^k\hat\varphi^{\otimes k}\|^2=1-|\langle\psi|\hat\varphi\rangle|^{2k}$. NORM-BASED.

## Evidence

`attacks/auto-S42007-symmetric-rank-methods/04-reduction.md` (Step 1), `attacks/auto-S42007-symmetric-rank-methods/03-directional-degree.md` (Section 1).

## History

- 2026-12-02 created by agent E (pull request 19), from method M3 of `attacks/auto-S42007-symmetric-rank-methods/README.md`. Literature search: see the README; no use of fat points or inverse systems for stabilizer rank found.
- 2026-12-02 refereed: Correct by two independent fresh-context referees (`05-referee-A.md`, `06-referee-B.md`).
