---
id: S36823
aliases: [S36823]
kind: theorem
title: NP-B-poly with exponent A implies chi(W_m x W_m) >= m^(1+epsilon) and chi(D^n_2) >= n^(1+epsilon) for every epsilon < min(1/7, 1/(A+1)) - the milestone S1125
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0320, S36821, S36660, S35821, S36372]
assumes: [S36822]
concludes: [S1125]
related: [S36476, S36661, S36477, S36472, S0338]
proofs: [attacks/round55-beyond-linear/11-polynomial-gap.md]
referees: [attacks/round55-beyond-linear/13-referee-11.md]
superseded_by:
tags: [W-state, product, Dicke, second-layer, reduction, rate, padding, NORM-BASED, milestone]
lean:
statement_sha: fd63f5ed448a3aab
---

## Statement

If S36822 holds with constants $A\ge1$ and $p_*$, then for every $\epsilon$ with $0<\epsilon<\min\{\frac17,\frac1{A+1}\}$ there is $m_0$ such that $\chi(W_m\otimes W_m)\ge m^{1+\epsilon}$ for all $m\ge m_0$, and $\chi(D^n_2)\ge n^{1+\epsilon}$ for all sufficiently large $n$. In particular S1125 holds.

## Description

Reduction, NORM-BASED through S36821(b) (S2303(2)). Its core is a descent inequality (Proposition D of the proof file). Assume S36822 with an arbitrary threshold function $p_0(r_0)$ in place of $\max(p_*,r_0^A)$. Let $K=\gamma(m,m)$ and $\pi=\frac{m^2}{16K}-\frac12$, and let $k\ge2$ satisfy $k(k+1)(\Lambda(K)+\log_2k)<\pi-1$, $p_0(k-1)\le\pi$ and $\pi\ge6$. Then $K\ge\frac m4(k+1)$.

Proof of the inequality. Descend from $(m,m)$ while both blocks are $\ge\lceil m/2\rceil$. At each stage take an optimal, lexicographically profile-minimal decomposition, a top term and the block of larger projection. Block reach (S36372) gives $p_i\ge\pi$. S36821(b) gives (A) or (B), and S36822 at $r_0=k-1$ excludes (B). So a block-directed Pauli fixes $k+1$ terms, and S35821 removes them with two coordinates. There are $\ge m/4$ stages; telescope.

The theorem follows with $k=\lfloor m^\beta\rfloor$, $\epsilon<\beta<\min\{\frac{1-3\epsilon}4,\frac{1-\epsilon}A\}$, using $\Lambda(N)=N^{1/2+o(1)}$. Transfer: S0320 and monotonicity of $\chi(D^n_2)$ in $n$.

Other thresholds, from the same inequality: any $p_0$ gives $\gamma(m,m)/m\to\infty$ (this re-proves S36661 from the weaker hypothesis); $p_0(r)=3^{\alpha r}$ gives $\gamma(m,m)\gtrsim\frac1{4\alpha}m\log_3m$. The best exponent of the route is $\frac87$ (when $A\le6$): the rate $(p/\Lambda(K))^{1/2}$ loses $k^2$ in the cokernel sum and $K^{1/2}$ in the uncertainty principle. This lifts the ceiling recorded in S36661, where the factor-$3^k$ trichotomy gave at most $m\log m$ even under NP.

Not a restatement: see S36822. Neither hypothesis nor conclusion is local, and the hypothesis is a structural statement about optimal decompositions.

## Evidence

`attacks/round55-beyond-linear/11-polynomial-gap.md`, Section 1.5 (Proposition D, Theorem S, remarks).

## History

- 2026-11-22 created in round 55 by line 11.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/13-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
