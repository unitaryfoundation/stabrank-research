---
id: S42227
aliases: [S42227]
kind: theorem
title: reduction - a quasi-polynomial stabilizer-Renyi bound Psi_2 >= A_0^(-1) 2^(-c log2^2 chi) with c < 1/(8 log2 15) (S42226) gives WTE (S42080) with A = log2(4/3), hence S41800
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42226-sre-quasipoly-wte
uses: [S0001, S0040, S41400, S42222, S42081]
assumes: [S42226]
concludes: [S42080]
related: [S42221, S42223, S41583, S41800]
proofs: [attacks/auto-S42226-sre-quasipoly-wte/README.md#01-quasi-polynomial-wte]
referees: [attacks/auto-S42226-sre-quasipoly-wte/referees.md#01-referee]
superseded_by:
tags: [stabilizer-renyi, T-state, approximate-rank, reduction]
lean:
statement_sha: 64ce05c835d17699
---

## Statement

Let $\lambda=\log_2\frac43$, and suppose $A_0\ge1$ and $c>0$ satisfy $\Psi_2(|f\rangle)\ge A_0^{-1}2^{-c(\log_2\chi(|f\rangle))^2}$ for every $n\ge1$ and every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$, with $\Psi_2$ as in [[S41400]] and $\chi_\epsilon$ as in [[S0040]].

1. For every $k\ge1$ with $\lambda k>\log_2(13A_0)$,
   $$\log_2\chi_{2^{-\lambda k}}(T^{\otimes k})\ \ge\ \sqrt{\frac{\lambda k-\log_2(13A_0)}c}.$$
2. If $c<\frac1{8\log_215}$, then [[S42080]] holds with $A=\lambda$ and every $C$ with $2\sqrt{2\lambda\log_215}<C<\sqrt{\lambda/c}$, an interval that is then nonempty.
3. If $c<\frac1{8\log_215}$, then for every $\delta\le\frac14$ and every $\gamma<1/\sqrt{2c\log_215}$, $\chi_\delta(T^{\otimes n})\ge n^\gamma$ for all large $n$. Since $1/\sqrt{2c\log_215}>2$, this is [[S41800]].

In particular a positive answer to [[S42226]] gives [[S42080]] and [[S41800]].

## Description

The argument of [[S42223]], at the WTE scale. Fix $k$ and $\epsilon=2^{-\lambda k}$. A span of $M=\chi_\epsilon(T^{\otimes k})$ stabilizer states captures $T^{\otimes k}$ up to $\epsilon$. Its normalised projection $v$ of $T^{\otimes k}$ satisfies $\|v-T^{\otimes k}\|\le\sqrt2\epsilon$, so [[S42222]] gives $\Psi_2(v)\le(3/4)^k+8\sqrt2\epsilon<13\cdot2^{-\lambda k}$. The hypothesis is decreasing in the rank and $\chi(v)\le M$, which gives (1). Clause (2) follows, because $\sqrt{\lambda/c}>2\sqrt{2\lambda\log_215}$ is exactly $c<\frac1{8\log_215}$. Clause (3) is [[S42081]] with $A=\lambda$ and $\kappa=C$. The threshold on $c$ does not depend on the error exponent: with $\epsilon=2^{-Ak}$ for any $A\le\lambda$, both sides of the comparison scale by $A$.

## History

- 2026-12-02 created by agent E (run 18, PR 88).
- 2026-12-02 refereed: fresh referee, Correct (`attacks/auto-S42226-sre-quasipoly-wte/referees.md#01-referee`). The referee checked every step, the exactness of the threshold $c<\frac1{8\log_215}$ in both directions, and the hypotheses of [[S42081]]. Following its optional remark, the title now writes $A_0$ for the constant of [[S42226]].
