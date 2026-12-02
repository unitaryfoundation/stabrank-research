---
id: S43461
aliases: [S43461]
kind: theorem
title: reduction - SPLIT (S43460) with exponent gamma gives log2 S_opt(k) = O(k^gamma), hence EXT_gamma (S39565), by angle splitting of the span robustness
status: refereed
priority: high
date: 2026-12-02
round: attacks/auto-S42120-span-robustness
uses: [S40642, S40887]
assumes: [S43460]
concludes: [S39565]
related: [S42120, S41811, S41800, S2301]
proofs: [attacks/auto-S42120-span-robustness/README.md#01-split]
referees: [attacks/auto-S42120-span-robustness/referees.md#02-referee-s43461]
superseded_by:
tags: [extent, rank-extent, conditioning, superspace, reduction]
lean:
statement_sha: e60ecf586f8c769a
---

## Statement

Let $0<\gamma<1$ and $C\ge0$. Suppose every subspace spanned by $k\ge2$ stabilizer states satisfies (a) or (b) of [[S43460]] with these $\gamma$ and $C$. Then for every $k\ge1$ and every vector $|v\rangle\ne0$ with $\chi(|v\rangle)\le k$,
$$\log_2\frac{\xi(|v\rangle)}{\||v\rangle\|^2}\ \le\ (1+C)\lceil\log_2k\rceil+\frac{C}{1-2^{-\gamma}}\,k^\gamma .$$
In particular a positive answer to [[S43460]] (some $\gamma<\frac12$) gives [[S39565]].

## Description

**Proof** (`attacks/auto-S42120-span-robustness/README.md#01-split`, Sections 1 and 2).
- **The tool.** Let $\kappa(V)$ be the span robustness $\tau^{\rm stab}_{\rm sdp}(V)$ of [[S40642]]: the least $\sum_j\lambda_j$ with $\lambda_j\ge0$ and $\sum_j\lambda_j|t_j\rangle\langle t_j|\succeq P_V$ over stabilizer states $t_j$. By [[S40642]](2), $\xi(v)\le\kappa(V)\|v\|^2$ for $v\in V$.
- **Domination.** $P_V\preceq\sum\alpha_iP_{W_i}$ gives $\kappa(V)\le\sum\alpha_i\kappa(W_i)$.
- **Angle lemma.** $P_{A+B}\preceq(P_A+P_B)/(1-c(A,B))$. This follows from the two-subspace decomposition: $P_A+P_B$ has eigenvalues $1\pm\cos\theta_j$ on the two-dimensional blocks, and $1$ or $2$ elsewhere on $A+B$.
- **Leaves.** Case (a) gives $\kappa(V)\le\tau_{\rm stab}(V)$.
- **Recursion.** Let $\mathcal K(k)=\sup\kappa$ over spans of at most $k$ stabilizer states. Then $\mathcal K(k)\le2^{1+Ck^\gamma}\mathcal K(\lceil k/2\rceil)$ and $\mathcal K(1)=1$. Unrolling with $(x+1)^\gamma\le x^\gamma+1$ gives the bound.

**What it adds.** The recursion pays only for Friedrichs angles, so the coefficient barriers on recursions for [[S39565]] (S40761, S41000) do not apply to it as stated. A polynomial loss in (b) gives a quasi-polynomial $\mathcal S_{\rm opt}$: enough for every $\gamma>0$ in [[S39565]], but not for [[S42120]].

## Evidence

`attacks/auto-S42120-span-robustness/README.md#01-split`.

## History

- 2026-12-02 proved by agent B (round `attacks/auto-S42120-span-robustness`); awaiting a referee.
- 2026-12-02 fresh-context referee `02-referee-S43461.md`: Correct with minor fixes.
  - The referee recomputed domination, the angle lemma, the leaf bound, the recursion and the unrolling, and checked that the constants match the Statement.
  - The angle lemma was checked by hand on two lines in $\mathbb R^2$ and on two planes in $\mathbb C^3$ meeting in a line. There $\|P_AP_B\|=1$, so subtracting $P_{A\cap B}$ is needed.
  - Fixes applied in the proof:
    - $c=0$ when there are no two-dimensional blocks;
    - a one-clause proof that $\kappa\ge1$;
    - a positive answer to [[S43460]] with $\gamma\le0$ also holds with $\gamma'=\frac14$.
  - Status set to refereed.
