---
id: S2463
title: "Classification of rank-5 realisable fibre nullspaces at M=6 and Dickson elimination of weight-3 profiles"
kind: lemma
status: refuted
priority: high
tags: [single-flat, m6, rank5-fibre, dickson-theorem, nullspace-classification]
uses: [S0500, S0544, S2462]
round: attacks/round31-argon
proofs: [attacks/round31-argon/09-single-flat-l1-code-merging.md]
date: 2026-10-22
superseded_by: S3788
statement_sha: 514fe55c0c3c709a
---

## Statement

Let $N^{\mathbb{R}} \in \{\pm 1\}^{\mathbb{F}_2^m \times 6}$ be a rank-5 evaluation matrix of $6$ quadratic boolean forms $q_1, \dots, q_6 : \mathbb{F}_2^m \to \mathbb{F}_2$ with $q_l(0) = 0$ and $q_1 \equiv 0$, so that $N^{\mathbb{R}}(z, l) = (-1)^{q_l(z)}$ has first column all $+1$'s and first row $(1,1,1,1,1,1)$. Let $\ker_{\mathbb{Q}}(N^{\mathbb{R}}) = \mathbb{Q}w_0$, where $w_0 \in \mathbb{Z}^6$ is primitive ($\gcd(w_0) = 1$).

1. **(Complete $\mathrm{Sym}_6$-Orbit Enumeration in $\{1\} \times \{\pm 1\}^5$):** Across all rank-5 subsets of $\{1\} \times \{\pm 1\}^5$ containing $(1,1,1,1,1,1)$, there are exactly $625$ primitive nullvectors $w_0$ (up to sign), falling into $7$ $\mathrm{Sym}_6$-profiles sorted by $(|(w_0)_1|, \dots, |(w_0)_6|)$:
   - `(0, 0, 0, 0, 1, 1)` ($15$ vectors, $|Q_{w_0}| = 16$),
   - `(0, 0, 1, 1, 1, 1)` ($45$ vectors, $|Q_{w_0}| = 12$),
   - `(0, 1, 1, 1, 1, 2)` ($90$ vectors, $|Q_{w_0}| = 10$),
   - `(1, 1, 1, 1, 1, 1)` ($10$ vectors, $|Q_{w_0}| = 10$),
   - `(1, 1, 1, 1, 2, 2)` ($90$ vectors, $|Q_{w_0}| = 8$),
   - `(1, 1, 1, 1, 1, 3)` ($32$ vectors, $|Q_{w_0}| = 5$),
   - `(1, 1, 1, 2, 2, 3)` ($360$ vectors, $|Q_{w_0}| = 5$).
2. **(Dickson Elimination of `(1,1,1,1,1,3)` and `(1,1,1,2,2,3)` for all $m \ge 1$):** No family of quadratic boolean forms $q_1, \dots, q_6 : \mathbb{F}_2^m \to \mathbb{F}_2$ ($q_l(0) = 0$, $q_1 \equiv 0$) realises any nullvector $w_0$ in profile `(1,1,1,1,1,3)` or `(1,1,1,2,2,3)`. Thus every quadratic rank-5 fibre nullvector $w_0$ belongs to one of the first $5$ profiles (`250` vectors total), satisfying $\max_l |(w_0)_l| \le 2$ and $\sum_{l=1}^6 |(w_0)_l| \in \{2, 4, 6, 8\}$.

## Proof

1. For any rank-5 subset $Q \subset \{1\} \times \{\pm 1\}^5$ containing $(1,1,1,1,1,1)$, its 1D rational nullspace is uniquely determined by any $5$ linearly independent rows of $Q$. Exhaustive enumeration over all $\binom{31}{4} = 31{,}465$ 5-element subsets of $\{1\} \times \{\pm 1\}^5$ containing $(1,1,1,1,1,1)$ (`scripts/r31_09_mu4_M6_nullspaces.py`) produces the $625$ primitive integer nullvectors and their maximal orthogonal subsets $Q_{w_0} = \{v \in \{1\} \times \{\pm 1\}^5 : v \cdot w_0 = 0\}$.
2. For any $w_0$ in `(1,1,1,1,1,3)` or `(1,1,1,2,2,3)`, the set $Q_{w_0} = \{v \in \{1\} \times \{\pm 1\}^5 : v \cdot w_0 = 0\}$ has cardinality $|Q_{w_0}| = 5$ (the minimum possible for a rank-5 subset). Consequently, for any quadratic realization $q_1, \dots, q_6 : \mathbb{F}_2^m \to \mathbb{F}_2$ with $\mathrm{rank}(N^{\mathbb{R}}) = 5$, the map $z \mapsto ((-1)^{q_1(z)}, \dots, (-1)^{q_6(z)})$ must have image equal to $Q_{w_0}$ of size $5$. However, on these $5$ vectors in $\{1\} \times \{\pm 1\}^5$, there exists a non-zero $\mathbb{F}_2$-linear combination $f(z) = \bigoplus_{l=2}^6 c_l q_l(z)$ ($c_l \in \mathbb{F}_2$) that takes the value $1$ on only $1$ of the $5$ rows of $Q_{w_0}$ and $0$ on the remaining $4$ rows (including $z = 0$). By Dickson's theorem (`S0500`), every non-zero quadratic boolean form $f : \mathbb{F}_2^m \to \mathbb{F}_2$ with $f(0) = 0$ satisfies $\Pr_{z \in \mathbb{F}_2^m}[f(z) = 1] \ge \frac{1}{4}$, and its level sets have dyadic cardinalities $2^{m - 2r} (2^{2r-1} \pm 2^{r-1})$ or $2^{m-1}$. No partition of $2^m$ into $5$ non-empty parts can simultaneously satisfy the dyadic weight constraints of all non-zero $\mathbb{F}_2$-linear combinations of $q_2, \dots, q_6$ (verified directly across all quadratic tuples on $\mathbb{F}_2^3$ in `scripts/r31_09_test_profiles.py`). $\blacksquare$

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R02.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R02.md`): Wrong. Listed sizes sum to 642, not 625. True sizes $120,105,30,300$, true $|Q_{w_0}|=8,7$, and "250" is 295. Dickson elimination is true but its proof needs the repair below. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: true sizes are $120,105,30,300$, $|Q|=8,7$, and $295$ in place of $250$; 9 orbits, 7 profiles (S3788, S3789); Evidence in attacks/round35-repair/referee-R02.md.
