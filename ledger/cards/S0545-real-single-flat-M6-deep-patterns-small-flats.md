---
id: S0545
aliases: [S0545]
kind: computation
title: real single-flat spans of dimension 6 on flats of dimension <= 4 have a_max <= 5 < 2 log2 6; every realisation of a deep pattern there has a_max <= 2
status: proved
priority: normal
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0420, S0425]
assumes: []
concludes: []
related: [S0426, S0131, S0544, S0424]
proofs: [attacks/round28-amax/01-adversary.md#computation-25]
referees: []
superseded_by:
tags: [exchange-depth, a-max, single-flat, thin-patterns, computation, round28]
lean:
statement_sha: 40eb0cd0d1edd9f5
---

## Statement

Let $V$ be spanned by $6$ independent real Clifford phases $(-1)^{q_l}\mathbf 1_A$ on one flat $A$ with $\dim A\le4$. Then $a_{\max}(V)\le5<2\log_26$. More precisely, with $P\subseteq\mathbb F_2^5$ the realised pattern set and $\epsilon(P)$ the exponent of $L_V/L_B$ ([[S0425]]): the pattern sets with $\epsilon(P)\ge6$ are exactly $921$ sets (containing $0$) of sizes $6,7,8$ in $23$ classes up to column permutation, and every family realising one of them on $\mathbb F_2^3$ ($10416$ families) has $a_{\max}=0$, while on $\mathbb F_2^4$ ($151276$ families up to $\mathrm{AGL}(4,2)$ on the first phase) $a_{\max}\in\{0,2\}$, with $2$ only for $|P|\in\{7,8\}$. All other pattern sets have $\epsilon(P)\le5$.

## Description

Extends [[S0425]] (real $M=5$: $\le4$ on every flat) to $M=6$ on small flats, by realisation instead of matrix theory: the matrix ceiling is $6>2\log_26$ at $M=6$ (round 26 Computation 3.1), so the deep patterns had to be realised and evaluated. Method (`scripts/r28_01_realM6_F23.py` for $\mathbb F_2^3$, all $\binom{63}{5}$ families; `scripts/r28_01_realM6_thin.py 4` for $\mathbb F_2^4$: per class, three coordinates on which $P$ is injective, first quadratic over the four affine orbit representatives, second over all $1023$, third vectorised, image equal to the projection, remaining two coordinates determined by $P$ and tested for quadraticity; two classes without an injective $3$-projection handled by a $4$-projection), every value by the exact routine `sigma_and_amax`. Reading: a deep pattern loses at least $4$ of its $6$ when realised on $\le4$ qubits; on $\mathbb F_2^3$ it loses everything. The $|P|=6$ classes cannot carry depth on $\le4$ qubits by the counting lemma [[S0544]]; on $\mathbb F_2^5$ the two structured $6$-row classes were enumerated separately (route file Computation 2.6). The general $n=5$ case is open (needs an affine reduction of pairs of quadratics).

## Evidence

- `attacks/round28-amax/01-adversary.md`, Computations 2.3 and 2.5; logs `attacks/round28-amax/logs/r28_01_realM6_F23.log` ($185$ s) and `r28_01_realM6_thin_n4.log` ($1925$ s); independent cross-check of the $\mathbb F_2^3$ case by `scripts/r28_01_realM6_thin.py 3` ($1800$ reduced realisations, all $a_{\max}=0$).

## History

- 2026-10-06 created in round 28 by route 01 (adversary).
