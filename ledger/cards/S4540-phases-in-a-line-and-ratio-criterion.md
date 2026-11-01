---
id: S4540
aliases: [S4540]
kind: proposition
title: Phases in a two-dimensional span of phases, lambda* >= 1/2 at s = 2, and the ratio criterion for a closed list
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S3505]
assumes: []
concludes: []
related: [S4460, S4461, S4462, S4509]
proofs: [attacks/round40-conditioning/M01-note.md]
referees: [attacks/round40-conditioning/referee-U01.md]
superseded_by:
tags: [gram, conditioning, phase-basis, closed-span, full-support, round40]
lean:
statement_sha: 164eac4b11fe6ad9
---

## Statement

For a space $V$ of functions on $\mathbb F_2^n$ with a basis of phases, let $\lambda^*(V)$ be the largest least Gram eigenvalue over bases of $V$ made of phases, with $\langle f,g\rangle=\mathbb E\bar fg$.

(1) Let $p$ be a nonconstant phase and $V=\mathrm{span}(1,p)$. If $p$ is a function of one nonconstant affine form $\ell$, then $V$ contains exactly the four phases $\omega^\ell$, $\omega\in\mu_4$, up to scalars, and $\lambda^*(V)=1$. Otherwise $V$ contains exactly the phases $1,p$ up to scalars, and $\lambda^*(V)=1-|\mathbb Ep|\ge\frac12$. Equality holds at $p=(-1)^{x_1x_2}$.

(2) Let $\phi_1,\dots,\phi_s$ be pairwise non-proportional unimodular functions. If the $s^2-s+1$ functions $1$, $\bar\phi_j\phi_l$ ($j\ne l$) are linearly independent, then every unimodular function in $\mathrm{span}(\phi_j)$ is a scalar multiple of some $\phi_j$.

(3) If the $\phi_j$ are real phases, the $\binom s2+1$ functions $1$, $\phi_j\phi_l$ ($j<l$) are linearly independent, and no $\phi_j\phi_l$ is $\pm(-1)^\ell$ with $\ell$ affine, then every phase in $\mathrm{span}(\phi_j)$ is a scalar multiple of some $\phi_j$.

## Description

First step on the question of how many phases a span contains. Clause (1) answers it at $s=2$: the map $z\mapsto a+bz$ sends the unit circle to a circle that meets it in at most two points, so a third phase forces $p$ to be two-valued, and a two-valued phase with quotient $\pm i$ has an affine exponent, by the derivative law. Clauses (2), (3) expand $|f|^2=1$. They say that a generic list is closed, so that $\lambda^*$ of its span is $\lambda_{\min}$ of the list. They are sufficient, not necessary: the gadget list fails the hypothesis and is closed by S4542.

Benchmarks in the note: closed span, $s$ phases; chain space of S4461, at least $3s-2$; $\mathrm{span}(1,Z_1,\dots,Z_{s-1})$, exactly $s^2$; whole space on $m$ bits, at least $s^{(\log_2s-1)/2}$. The general maximum is open.

## Evidence

`attacks/round40-conditioning/M01-note.md`, Section 0 (Lemma 0.1), Section 1 (Prop 1.1, Lemma 1.2).

## History

- 2026-10-31 created in round 40 by agent M01.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U01.md`): Correct. Circle intersection, Lemma 0.1 (derivative law), the rank-one case via S3505, and both expansions of $\lvert f\rvert^2$ rechecked. Every clause proved, including equality at $(-1)^{x_1x_2}$ and the real case with $\pm i$
