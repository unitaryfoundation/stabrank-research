---
id: S0067
aliases: [S0067]
kind: question
title: single-flat point capture, Conj 47.1(eps) for eps < 1/2
status: stated
priority: normal
date: 2026-09-28
round: attacks/round23-capture
uses: [S0040, S0039]
related: [S0068, S0069]
tags: [capture, open]
statement_sha: 4a65b539777c9832
---

## Statement

Let $\Gamma_p(d)$ be the largest fraction of a point $\delta_x$ captured (in the sense of [[S0040]]) by the span of $p$ stabilizer states supported on one $d$-dimensional flat. Conj 47.1($\epsilon$): $\Gamma_p(\lceil p^\epsilon\rceil)\le1/8$. Is it true for some $\epsilon<1/2$?

## Description

Equivalent forms (48b, refereed by 51): with $A(p)=\sup_d2^d\Gamma_p(d)$ supermultiplicative, $\sigma=\lim\log_2A(2^t)/t\in[2,\infty]$ exists; 04 Conj 3.2 (sharp $p^2$) is $\sigma=2$ and is **refuted** ($E(6)\le7$ gives $\sigma\ge6/\log_27\approx2.137$); 39 Conj 2.5 is polynomial growth of $\log_2A(2^t)$. Sharp bootstrapping (Thm 1.3): $\Gamma_p(h_0)\le1/8$ implies $\Gamma_p(d)\le2^{h_0-d}$. Rank-ball certificates cannot prove 47.1 for $\epsilon<1/2$ (Prop 5.3). Under 47.1($\epsilon$), hyperplane-only families need $M\ge n^{1/\epsilon-o(1)}$ and the class "dimension $\le n^{1-2/k-\eta}$ or codimension $\le C\log n$" is superquadratic once $\epsilon<1/(2+C)$. Necessary: $E(h)\ge(h/2)^{1/\epsilon}$ ([[S0069]]).

## Evidence

`attacks/round23-capture/REPORT.md` (Routes 47, 48b, 50, 51, 53).

## History

- 2026-10-02 card created (backfill of round 23).
- 2026-10-31 Since S3444 and S2305, $\Gamma_p(d)\le\frac18$ holds for $d\gg\sqrt p\log p$, which is Conj 47.1 at every $\epsilon>\frac12$. The open range $\epsilon<\frac12$ is an improvement of the Sinha-Lovitz exponent. S4532 carries the gadget.
