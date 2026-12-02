---
id: S42052
aliases: [S42052]
kind: theorem
title: amortised T-rate of (|0>+lambda|1>)^l is at least max(1, log2 H(lambda)) for non-stabilizer lambda, H the Weil height over all places (corrected)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42161-vandermonde-heights
uses: [S0001, S42047, S42089]
related: [S42048, S42049, S42161]
proofs: [attacks/auto-S42161-vandermonde-heights/README.md#01-vandermonde-heights]
referees: [attacks/auto-S42161-vandermonde-heights/referees.md#04-referee-s42048]
superseded_by:
tags: [T-state, T-count, lower-bound]
lean:
statement_sha: 32921bb44081e5f0
---

## Statement

With stabilizer maps, $P_\lambda$, $m_l(\lambda)$ and $r(\lambda)$ as in [[S42047]], let $\mathbb K=\mathbb Q(\zeta_8)$, $\omega=e^{i\pi/4}$, $\sigma_j$ the embedding $\omega\mapsto\omega^j$ ($j=1,3,5,7$), and for $\lambda\in\mathbb K^\times$ let $H(\lambda)=\prod_{j}\max(|\sigma_j(\alpha)|,|\sigma_j(\beta)|)^{1/4}$ where $\lambda=\alpha/\beta$ with $\alpha,\beta\in\mathbb Z[\omega]$ coprime (the absolute multiplicative Weil height over all places; $\mathbb Z[\omega]$ is a principal ideal domain, and $H$ does not depend on the choice of $\alpha,\beta$); $H(0)=1$.

1. If $v\ne0$ is the image of $|T\rangle^{\otimes m}$ under a stabilizer map, then $v$ is a scalar multiple of a vector whose coordinates $a_y$ lie in $\mathbb Z[\omega]$ and satisfy $|\sigma_j(a_y)|\le2^m$ for all $y$ and $j$.
2. $r(\lambda)<\infty$ only if $\lambda\in\mathbb K$.
3. $r(\lambda)=0$ for $\lambda\in\{0,\pm1,\pm i\}$, and $r(\lambda)\ge\max\big(1,\log_2H(\lambda)\big)$ for every other $\lambda\in\mathbb K$.
4. $r(\lambda)=1$ for the twelve values $\omega^{\pm1},\omega^{\pm3},\pm(\sqrt2\pm1),\pm i(\sqrt2\pm1)$.

## Description

Corrected restatement of [[S42048]], whose formula $\prod_j\max(1,|\sigma_j\lambda|)^{1/4}$ omits the finite places and is not the Weil height outside $\mathbb Z[\omega]$ (for $\lambda=1/2$ it gives $1$, while $H(1/2)=2$); that formula also fails Northcott. The proof always bounded the true Weil height, and the census of [[S42049]] (`height_count.py`) computes exactly the $H$ defined here.

What it says. Part 1 is a size bound: after clearing a common scalar, every amplitude of a postselected stabilizer circuit on $m$ $T$ states is a sum of at most $2^m$ roots of unity, so the projective point has Weil height at most $2^m$. Comparing the amplitudes at $0^l$ and $1^l$ of $P_\lambda^{\otimes l}$ gives $H(\lambda)^l\le2^{m}$. The bound $r\ge1$ comes from the stabilizer nullity: every output on $m$ copies of $|T\rangle$ has nullity at most $m$ ([[S42089]] part 1; Beverland, Campbell, Howard, Kliuchnikov, arXiv:1904.01124), and $P_\lambda^{\otimes l}$ has nullity $l$ for non-stabilizer $P_\lambda$. Part 4: the twelve values are the single-qubit Clifford images of $|T\rangle$ (the octahedron's edge midpoints, one orbit).

Meaning. By Northcott, only finitely many $\lambda$ have rate below any given bound, so the route of [[S42047]] has a finite supply of cheap $\lambda$; [[S42049]] counts it. The height part is weak for $\omega^{\pm1},\omega^{\pm3}$ (height $1$); nullity covers those. Related: the dyadic monotone of the same paper uses the $2$-adic place only. A Weil-height bound for exact synthesis is not known to me from the literature; it is elementary.

Proof (pointer `attacks/auto-S42161-vandermonde-heights/README.md#01-vandermonde-heights`, Section 2: Propositions 2.1 and 2.2).

Does not move [[S41800]] or [[S41810]].

## Evidence

`attacks/auto-S42161-vandermonde-heights/README.md#01-vandermonde-heights`, Section 2.

## History

- 2026-12-02 created by agent A (claim PR #49, ids S42047-S42079), superseding [[S42048]] after its referee (`attacks/auto-S42161-vandermonde-heights/referees.md#04-referee-s42048`, defect D1) found the height formula incomplete.
- 2026-12-02 refereed Correct by the same fresh-context referee (section "S42052" of `attacks/auto-S42161-vandermonde-heights/referees.md#04-referee-s42048`): the coprime formula is the Weil height over all places; Parts 1, 2, 4 as checked for S42048, Part 3 with this height; nullity step covered by [[S42089]] part 1. Cosmetic fix afterwards in the proof file ("monomial matrix" for $Q_x$).
