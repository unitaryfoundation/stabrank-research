---
id: S41579
aliases: [S41579]
kind: proposition
title: Liouville transfer - if chi(T^n) > r then every span of r stabilizer states is at distance >= 2^(-n(r+1)) from T^n, so chi_delta(T^n) >= min(chi(T^n), ceil(log2(1/delta)/n) - 1)
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0040]
related: [S41570, S41575, S3601]
proofs: [attacks/round64-spectral-point/02-approximate-rank.md]
referees: [attacks/auto-S41569-referee-liu-zhou-chain/08-referee-S41579.md]
superseded_by:
tags: [T-state, lower-bound, approximate-rank, galois, liouville, round64]
lean:
statement_sha: 7dbf442ac37279d0
---

## Statement

Let $n,r\ge1$ with $\chi(T^{\otimes n})>r$. Then every span $W$ of $r$ stabilizer states on $n$ qubits satisfies $\mathrm{dist}(T^{\otimes n},W)\ge2^{-n(r+1)}$, for the unit vector $T^{\otimes n}$. Consequently, for every $0<\delta<1$,
$$\chi_\delta(T^{\otimes n})\ \ge\ \min\Big(\chi(T^{\otimes n}),\ \Big\lceil\frac{\log_2(1/\delta)}n\Big\rceil-1\Big).$$

## Description

What exact rank gives for approximate rank with no further input: equality up to $\delta$ of order $2^{-n\chi}$, nothing at constant $\delta$.

Proof. Scale stabilizer states to have entries in $\{0,\pm1,\pm i\}$ and put $t=\sum_x\zeta^{|x|}|x\rangle$, $\zeta=e^{i\pi/4}$, so $\|t\|^2=2^n$. Let $s_1,\dots,s_{r'}$, $r'\le r$, be a basis of $W$ among the states, $G'$ their Gram matrix and $G$ that of $s_1,\dots,s_{r'},t$. Then $\mathrm{dist}(t,W)^2=\det G/\det G'$, with $\det G'\le2^{nr'}$ (Hadamard) and $\det G>0$ because $t\notin W$. The entries of $G$ are in $\mathbb Z[\zeta]$ and $\det G$ is real, so $\det G\in\mathbb Z[\sqrt2]$. The automorphism $\sigma:\zeta\mapsto\zeta^3$ sends $\sqrt2$ to $-\sqrt2$ and commutes with complex conjugation, so $\sigma(G)$ is the Gram matrix of the conjugated vectors, whose entries are again $0$ or roots of unity: $0\le\sigma(\det G)\le2^{n(r'+1)}$. The norm $\det G\cdot\sigma(\det G)$ is a nonzero rational integer, hence $\det G\ge2^{-n(r'+1)}$ and $\mathrm{dist}(t,W)^2\ge2^{-n(2r'+1)}$. Divide by $2^n$. For the display: if $r<\chi(T^{\otimes n})$ and $r+1<\log_2(1/\delta)/n$ then no span of $r$ stabilizer states is within $\delta$.

With $c_T>0$ ([[S41570]]) this gives $\chi_\delta(T^{\otimes n})\ge\lfloor n^a\rfloor$ at $\delta=2^{-n^{a+1}-n}$ for every fixed $a$: superpolynomial approximate rank at superexponentially small $\delta$. With the unconditional exact bounds it gives nothing new. The same proof works for any target with entries in a fixed number field, with the number of conjugates in the exponent.

The mechanism (integrality, size, Galois conjugation) is that of round 48, lines 27 and 36, used there for rank; the conjugation is the one behind [[S3601]].

## Evidence

`attacks/round64-spectral-point/02-approximate-rank.md`, Section 5.

## History

- 2026-11-26 created; not refereed.
- 2026-12-02 referee (`attacks/auto-S41569-referee-liu-zhou-chain/08-referee-S41579.md`, fresh-context subagent, agent B's pull request 28): Correct. Minor: two one-line steps are left implicit (a real element of $\mathbb Z[\zeta]$ lies in $\mathbb Z[\sqrt2]$; the norm $\det G\cdot\sigma(\det G)$ is nonzero); the display holds under the "distance at most $\delta$" convention of [[S0040]] since $\lceil x\rceil-1<x$. Status set to refereed.
