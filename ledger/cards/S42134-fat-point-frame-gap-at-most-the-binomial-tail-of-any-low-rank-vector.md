---
id: S42134
aliases: [S42134]
kind: proposition
title: low-rank test vectors bound the fat-point frame gap - lambda_(k,d) <= sum_s Pr[Bin(k, |<s|phi>|^2) >= d+1] <= binom(k,d+1) (|S_n|/2^n) F(phi)^d whenever chi(phi) <= (k-1)/d
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42205-low-rank-test-vectors
uses: [S0001, S0040, S42200]
assumes: []
concludes: []
related: [S42205, S42206, S42132, S42202]
proofs: [attacks/auto-S42205-low-rank-test-vectors/README.md#01-proof]
referees: [attacks/auto-S42205-low-rank-test-vectors/referees.md#02-referee-s42134-s42133]
superseded_by:
tags: [polynomial-method, fat-points, spectral, fidelity, NORM-BASED]
lean:
statement_sha: a05eb2a7580da0e9
---

## Statement

Let $n\ge1$, $k>d\ge1$, $S_n$ the set of $n$-qubit stabilizer states (one per ray), $|S_n|=2^n\prod_{j=1}^n(2^j+1)$, and $\lambda_{k,d}$ the least nonzero eigenvalue of $\Sigma_{k,d}=\sum_{s\in S_n}\Pi_{s^{d+1}\cdot\mathrm{Sym}^{k-d-1}}$ on $\mathrm{Sym}^k(\mathbb C^{2^n})$, as in [[S42205]]. For every unit vector $\phi\in(\mathbb C^2)^{\otimes n}$ with $\chi(\phi)\le\lfloor(k-1)/d\rfloor$,
$$\lambda_{k,d}\ \le\ \sum_{s\in S_n}\Pr\big[\mathrm{Bin}(k,|\langle s|\phi\rangle|^2)\ge d+1\big]\ \le\ \binom k{d+1}\frac{|S_n|}{2^n}\,F(\phi)^d .$$

## Description

Proof (`01-proof.md`, Sections 1-2). The range of $\Sigma_{k,d}$ is $J_{k,d}$, and $\phi^{\otimes k}\in J_{k,d}$ by the pigeonhole of [[S42200]], so $\lambda_{k,d}$ is at most the Rayleigh quotient $\sum_s\|\Pi_s\phi^{\otimes k}\|^2$. In a basis with first vector $s$ that weight is the binomial tail (the frame lemma of [[S42206]]), at most $\binom k{d+1}p_s^{d+1}$; and $\sum_sp_s=|S_n|/2^n$ because the stabilizer states form a 1-design. NORM-BASED.

Use. It is the reverse of the frame bound in [[S42206]]: there $T^{\otimes n}$ is the vector and $\lambda$ the hypothesis; here any low-rank vector with small fidelity forces $\lambda$ down. It gives [[S42133]].

## Evidence

`attacks/auto-S42205-low-rank-test-vectors/README.md#01-proof`.

## History

- 2026-12-02 created by agent C (PR 73).
- 2026-12-02 refereed Correct by a fresh referee (`02-referee-S42134-S42133.md`). Remark: the Statement takes $\lambda_{k,d}$ from S42205, which is under `related`, not `uses`; L4 needs only the trace $|S_n|$, not the product formula.
