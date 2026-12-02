---
id: S42100
aliases: [S42100]
kind: computation
title: ZSP holds for m = 3 with n_j <= 9, for m <= 5 with n_j <= 5, and for n_j in {1,2} with m <= 6, and the computed bound equals the zero-sum packing in every case
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42094-half-pairing
uses: [S42095, S42260]
related: [S42098, S42099, S42094, S42097]
proofs: [attacks/auto-S42094-half-pairing/README.md#06-zsp-computation, attacks/auto-S42094-half-pairing/half_gen.py, attacks/auto-S42094-half-pairing/half_gen_psi3.log, attacks/auto-S42094-half-pairing/half_gen_psi4.log, attacks/auto-S42094-half-pairing/half_gen_psi5.log, attacks/auto-S42094-half-pairing/half_gen_TR6.log]
referees: [attacks/auto-S42094-half-pairing/referees.md#08-referee-s42100]
tags: [T-count, T-state, computation, barrier]
statement_sha: 3513f036715617df
---

## Statement

The conjecture [[S42098]] holds for every $\mathbf n=(n_1,\dots,n_m)$ in each of the following sets:
1. $m=3$ with $n_j\le9$;
2. $m\in\{4,5\}$ with $n_j\le5$;
3. $m\le6$ with $n_j\in\{1,2\}$.

Moreover, for each such $\mathbf n$, the largest cost, over all functions $F_\Psi$ of the parametrisation of [[S42095]] with $\Psi=\Psi_{n_1}\otimes\dots\otimes\Psi_{n_m}$ and all points of their supports, of the support in the quotient equals $\pi(\mathbf n)$.

## Description

The parametrisation, pull-back and quotient lemmas of [[S42095]] use the input vector only as a fixed vector in the sum, so they hold with any product vector $\Psi$ in place of $|T\rangle^{\otimes k}$. The maximal cost in the quotient is then an upper bound for the affine cost of every image. Here the cost is the codimension in the ambient quotient $R$, not in the hull of the support, and only the upper bound $c(\mathbf n)\le\pi(\mathbf n)$ is claimed. The script enumerates every subspace $D\subseteq\mathbb F_2^m$, every $l$ and every quadratic $q$, without symmetry reduction. It tests zeros exactly in $\mathbb Z[\omega]$ and computes costs with the cover search of [[S42095]].

The case $m=3$ with $n_j\le9$ has 165 multisets. Many have $\pi=0$, e.g. $(1,2,4)$, $(2,3,4)$, $(3,5,7)$, and every image of these has full support. With $(1,2,3)$, $(2,4,6)$ or $(3,4,7)$ there is one zero-sum set and cost $1$. For $m=4$ and $m=5$ there are 70 and 126 multisets. In range 3, $\Psi_2\propto|0\rangle+\sqrt2|1\rangle$, and the computation includes $c^*(k)$ for $k\le6$ as a check.

## Evidence

`attacks/auto-S42094-half-pairing/README.md#06-zsp-computation` (reduction, script, hand values of $\pi$ for range 3). Commands `half_gen.py --psi 3 9`, `--psi 4 5`, `--psi 5 5` and `half_gen.py 6`, through `scripts/run_capped.py` (numpy). Outputs are in the four logs listed in `proofs`.

## History

- 2026-12-02 Computed by agent B (round `attacks/auto-S42094-half-pairing`); awaiting a referee.
- 2026-12-02 Refereed Correct by a fresh-context subagent (`attacks/auto-S42094-half-pairing/referees.md#08-referee-s42100`; code read, not re-run). Minor points applied: $(1,1)$ and $(2,2)$ added to the hand list, the ambient-quotient meaning of the cost stated in the Description, and the run-from-root requirement noted.
