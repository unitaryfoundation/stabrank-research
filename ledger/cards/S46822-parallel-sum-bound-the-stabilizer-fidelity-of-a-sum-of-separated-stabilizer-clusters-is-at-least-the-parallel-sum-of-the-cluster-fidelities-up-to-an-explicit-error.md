---
id: S46822
aliases: [S46822]
kind: theorem
title: parallel-sum bound - a sum of separated stabilizer clusters has stabilizer fidelity at least h (1 - eps/h)^2 / (1 + eps), with h the parallel sum of the cluster fidelities and eps = k 2^R 2^(-D/2); near-orthogonality with the sharp constant 1/k, transfer of polynomial fidelity from clusters to separated sums, and F >= 1/(132k) for separated clusters of at most three terms
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43021-rank-three-fidelity
uses: [S46501, S44620, S0040, S43190, S46502]
related: [S43021, S46821, S42229, S43742]
proofs: [attacks/auto-S43021-rank-three-fidelity/README.md#01-agent-triples]
referees: [attacks/auto-S43021-rank-three-fidelity/referees.md#04-referee-s46822]
superseded_by:
tags: [fidelity, clusters, NORM-BASED]
lean:
statement_sha: 5ee5c97e92c621a0
---

## Statement

Let $F$ be the stabilizer fidelity, $d$ the Lagrangian distance of [[S44620]], and $f=\sum_{i\le k}c_is_i$ a unit vector with $s_i$ stabilizer states of Lagrangians $L_i$. Let $\{1,\dots,k\}=C_1\sqcup\dots\sqcup C_p$ and let $\Lambda_1,\dots,\Lambda_p$ be Lagrangians with $d(\Lambda_a,L_i)\le R$ for $i\in C_a$ and $d(\Lambda_a,\Lambda_b)\ge D$ for $a\ne b$. Put $f_a=\sum_{i\in C_a}c_is_i$, keep only the clusters with $f_a\ne0$, and let $F_a=F(f_a/\|f_a\|)$, $h=(\sum_aF_a^{-1})^{-1}$ and $\epsilon=k2^R2^{-D/2}$.
1. If $\epsilon<h$, then $F(f)\ge h(1-\epsilon/h)^2/(1+\epsilon)$.
2. (Near-orthogonality.) If all pairwise distances $d(L_i,L_j)$, $i\ne j$, are at least $D$, then $F(f)\ge\frac1k(1-k^22^{-D/2})^2/(1+k2^{-D/2})$ whenever $k^22^{-D/2}<1$.
3. (Transfer.) Let $A\ge1$ and $C\ge1$. If $F_a\ge A^{-1}|C_a|^{-C}$ for every cluster and $2^{D/2}\ge2Ak^{C+1}2^R$, then $F(f)\ge(6A)^{-1}k^{-C}$.
4. If every cluster has at most three terms and $2^{D/2}\ge44k^22^R$, then $F(f)\ge1/(132k)$. If every cluster has at most two terms and $2^{D/2}\ge\frac{16}3k^22^R$, then $F(f)\ge1/(16k)$.

## Description

$1/F$ of a separated sum is at most the sum of the clusters' $1/F$, up to an explicit error. The far sums of [[S46821]] show this is sharp as $D\to\infty$, and so is the constant $\frac1k$ in part 2. That constant improves the $\frac1{2k}$ of the $R=0$ case of [[S46501]]. For [[S43021]] this means a polynomial fidelity bound of degree $C\ge1$ needs to be proved only for clusters: separation costs a factor 6. What it leaves open:
- applying it over several scales, where the number of levels is not bounded in terms of $k$ (the stall of [[S46501]] and [[S43742]]);
- chains, where consecutive terms are close and far terms are far, the open core named in [[S42229]].

**Proof** (`01-agent-triples.md`, Theorem PS, Corollaries NO and TR).
- Expand each cluster in the orthonormal basis of $\Lambda_a$, on at most $|C_a|2^R$ basis states (as in [[S46501]]). Cross overlaps between clusters are at most $2^{-D/2}$ ([[S44620]](1)).
- This gives $\sum_a\|f_a\|^2\ge1/(1+\epsilon)$.
- A witness $\phi_a$ of $F_a$ has $2^{d(L(\phi_a),\Lambda_a)/2}\le\sqrt{|C_a|2^R/F_a}$. By the triangle inequality its overlap with the other clusters is at most $\epsilon m/\sqrt{F_a}$.
- Choose the cluster maximising $F_a\|f_a\|^2$.
- Parts 3 and 4 follow with $\epsilon\le h/2$. Part 4 uses the floors $3/8$ ([[S43190]]) and $1/22$ ([[S46502]]).

## Evidence

Proof file above, with a check against the exact rank-2 values of [[S43190]].

## History

- 2026-12-07 proved by agent B (claim S43021, run 98b, PR 201, ids S46820-S46859); awaiting a referee.
- 2026-12-07 fresh-context referee `04-referee-S46822`: Correct. It checked every inequality of the main bound: frames, norm, witness localisation, cross terms and choice of cluster. Part 2 is PS with singletons, and part 4 is part 3 with $C=1$ and $A=8/3$ or $22$. Required fixes:
  - part 2 must carry $k^22^{-D/2}<1$, which the card does (without it the bound fails: 9 product states on 3 qubits at $D=2$);
  - add that hypothesis, and the step $h=1/p'\ge1/k$, to Corollary NO in the proof file (applied);
  - zero clusters are dropped from $h$ while $\epsilon$ keeps $k$, which the card states (made explicit in the proof file).

  Novelty: a modest but genuine strengthening of [[S46501]]; the witness localisation is new. Status refereed.
