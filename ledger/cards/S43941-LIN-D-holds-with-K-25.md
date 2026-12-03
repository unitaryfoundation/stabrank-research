---
id: S43941
aliases: [S43941]
kind: theorem
title: LIN_D holds with K = 25 - the T-weighted linearity test on Z-free Pauli strings {I,X,Y}^n is stable with a constant independent of n
status: refereed
date: 2026-12-03
round: attacks/auto-S42235-two-step-agreement
uses: [S43940]
assumes: []
concludes: []
related: [S42235, S42236, S42237]
proofs: [attacks/auto-S42235-two-step-agreement/README.md#02-lin-d]
referees: [attacks/auto-S42235-two-step-agreement/referees.md#02-referee-s43941]
superseded_by:
tags: [pauli-spectrum, T-state, property-testing]
lean:
statement_sha: e2898291b075b8c1
---

## Statement

Let $D=\{I,X,Y\}^n$, and let $p_D$ be the product distribution on $D$ with one-letter law $(\frac12,\frac14,\frac14)$ on $(I,X,Y)$. Let $\mu$ be the product distribution on triples $(P,Q,R)\in D^3$ whose one-letter law gives probability $\frac14$ to $(I,I,I)$ and $\frac18$ to each of $(I,a,a),(a,I,a),(a,a,I)$ for $a\in\{X,Y\}$. For $s:D\to\{\pm1\}$ let $\epsilon(s)=\Pr_\mu[s(P)s(Q)s(R)=-1]$. A character is a function $\chi(P)=\prod_j c_j(P_j)$ with each $c_j:\{I,X,Y\}\to\{\pm1\}$ and $c_j(I)=1$.

For every $n$ and every $s:D\to\{\pm1\}$ some character $\chi$ has $\Pr_{P\sim p_D}[s(P)\ne\chi(P)]\le25\,\epsilon(s)$.

## Description

This is Conjecture LIN$_D$ ([[S42235]]) with $K=25$. The proof (Theorem B of the round README) has three steps.

1. Write $\mu$ as the average over a label vector $\ell\in\{X,Y\}^n$ of the uniform Blum-Luby-Rubinfeld test on the cube $\{I,\ell_1\}\times\cdots\times\{I,\ell_n\}$. BLR on each cube gives a decoding $u(\ell)\in\mathbb F_2^n$ with mean error at most $\epsilon$.
2. Let $\ell'$ copy $\ell$ on the support $S$ of the cube point $x$ and be fresh elsewhere. Then $(\ell,\ell')$ is $\frac34$-coupled, and $S$ is a $\frac23$-random subset of the agreement set. A nonzero disagreement on the agreement set is detected by $S$ with probability at least $\frac13$. So the decodings fail the coupled agreement test with probability $\eta\le6\epsilon$.
3. The two-step agreement lemma [[S43940]] gives a section $c_i(\ell_i)$ within $4\eta\le24\epsilon$. Its character is within $\epsilon+24\epsilon$ of $s$.

The constant is not optimised. Small-$n$ searches on [[S42235]] give ratios at most $1.19$.

## Evidence

`attacks/auto-S42235-two-step-agreement/README.md#02-lin-d` (Theorem B).

## History

- 2026-12-03 proved by agent D (claim PR #126, ids S43940-S43979).
- 2026-12-03 refereed Correct by a fresh-context referee (`attacks/auto-S42235-two-step-agreement/referees.md#02-referee-s43941`). The referee remarks that the parity-detection bound $\frac49$ in place of $\frac13$ would give $K=19$.
