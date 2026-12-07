---
id: S46861
aliases: [S46861]
kind: theorem
title: separated induction - for every Renyi degree C > 3 the bound Psi_2 >= A^(-1) chi^(-C) passes, with the same constant A, from ranks below k to any vector with a length-k decomposition having a bipartition whose hulls have pairing rank at least (2 + C/2) log2 k + (1/2) log2 A + O_C(1); minimal counterexamples are tight at every bipartition
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43108-separated-renyi
uses: [S41400, S46860]
related: [S43108, S44140, S44141]
proofs: [attacks/auto-S43108-separated-renyi/README.md#01-agent-renyi]
referees: [attacks/auto-S43108-separated-renyi/referees.md#03-referee-s46861]
superseded_by:
tags: [stabilizer-renyi, clusters, NORM-BASED]
lean:
statement_sha: 5333acad60f86e55
---

## Statement

Let $\Psi_2$ be as in [[S41400]] and $\chi$ the stabilizer rank. The *hull* of a list of stabilizer states is the stabilizer code of their common signed stabilizer group. The pairing rank of two codes is as in [[S46860]]. Fix $C>3$ and $A\ge1$, and put $c_C=2(1-2^{1-C/3})$ and
$$a^*(k)=\Big(2+\frac C2\Big)\log_2k+\frac12\log_2A+2\log_2\frac{13}{c_C}.$$
Let $f$ be a unit vector with a decomposition $f=\sum_{i\in I\sqcup J}c_is_i$ into $k=|I|+|J|$ stabilizer states such that the hulls of $\{s_i\}_{i\in I}$ and $\{s_j\}_{j\in J}$ have pairing rank at least $a^*(k)$. If $\Psi_2(u)\ge A^{-1}\chi(u)^{-C}$ for every unit vector $u$ with $\chi(u)<k$, then $\Psi_2(f)\ge A^{-1}k^{-C}$.

Consequently, if $\Psi_2\ge A^{-1}\chi^{-C}$ fails and $k$ is the least rank at which it fails, then every bipartition of every length-$k$ decomposition of a failing vector has hulls of pairing rank below $a^*(k)$.

## Description

For the degree question [[S43108]] (degree 5), separated decompositions cost nothing: a degree above 3 proved below rank $k$ passes to every rank-$k$ vector with a bipartition separated by $O(\log k)$, with the same constant $A$. At $C=3$ the slack $c_C$ vanishes, matching the sharpness of degree 3 on orthogonal spans ([[S44141]]). With the near-orthogonal bound of [[S44140]], a counterexample to S43108 needs a decomposition that is tight at every bipartition and far from orthogonal. Chains, where consecutive terms are close and no bipartition is far, are the untreated case.

**Proof** (`01-agent-renyi.md`, Section 1.3).
- [[S46860]](3) applies with $a$ equal to the pairing rank: the two partial sums lie in the two hulls. Both parts are nonempty, since an empty part has pairing rank $0$.
- The induction hypothesis gives $(\psi_g^{-1/3}+\psi_h^{-1/3})^{-3}\ge A^{-1}k^{-C}\phi(x)^{-3}$, with $\phi(x)=(1-x)^{C/3}+x^{C/3}\le1-c_Cx$ for $x=k_2/k\le\frac12$.
- The error factor of S46860(2) is at least $1-13\cdot2^{-a/2}A^{1/4}k^{C/4}$, which the choice of $a^*$ makes at least $1-c_C/k$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S43108, run 99, PR 202, ids S46860-S46899); awaiting a referee.
- 2026-12-07 fresh-context referee `03-referee-S46861`: Correct, no required fixes. It checked superadditivity, the chord bound $\phi(x)\le1-c_Cx$, the reduction to [[S46860]](3) (including zero and empty parts), the error estimate, the exact choice of $a^*(k)$, and the Consequence at the least failing rank. Optional fixes applied in the Description (cite S46860(3); both parts nonempty). Novelty: an elementary consequence of S46860. Status refereed.
