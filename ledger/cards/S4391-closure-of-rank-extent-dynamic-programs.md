---
id: S4391
aliases: [S4391]
kind: lemma
title: Closure of the rank-extent dynamic programs - log2 S_DP(t) <= 2 sqrt(2) sqrt(t log2(2t)) and log2 B_DP(t) <= 4 sqrt(t log2(2t))
status: refereed
priority: high
date: 2026-10-31
round: attacks/round38-prove
uses: [S3420, S3421]
assumes: []
concludes: []
related: [S2300, S2301, S2302, S3442, S3444, S3443, S4283]
proofs: [attacks/round38-prove/P08-note.md]
referees: [attacks/round38-prove/referee-Q15.md]
superseded_by:
tags: [extent, rank-extent, Clifford-norm, quadratic-uncertainty-principle, dynamic-programming, exponent-constant, round38]
lean:
statement_sha: 7f7148be440259a8
---

## Statement

Let $\mathcal S_{\mathrm{DP}}$ and $\mathcal B_{\mathrm{DP}}$ be the sequences of S3420(2) and S3421(1). For every integer $t\ge1$, with $L_t=\log_2(2t)$,
$$\log_2\mathcal S_{\mathrm{DP}}(t)\le2\sqrt2\,\sqrt{tL_t},\qquad\log_2\mathcal B_{\mathrm{DP}}(t)\le4\sqrt{tL_t}.$$
More precisely, let $(\gamma,\alpha)$ be $(2,2\sqrt2)$ or $(4,4)$, $\Phi(t)=\alpha\sqrt{tL_t}$, $x_t=\frac\alpha4\sqrt{t/L_t}$. If $x_t>1$ and $r=\lceil x_t\rceil$, then $2\le r\le t$, $(2t)^{2r-3}\le2^{\Phi(t)}$, and for every integer $q$ with $r\le q\le\min(t,2r-2)$ and every value $\Psi\le2^{\Phi(t-q)}$ (with $\Psi=0$ if $q=t$),
$$(2t)^{2(q-1)}+\gamma\Psi\le2^{\Phi(t)}.$$
Consequently, $\chi(|v\rangle)\le k$ implies $\xi(|v\rangle)\le2^{2\sqrt2\sqrt{kL_k}}\||v\rangle\|^2$; $\chi_C(A)\le s$ implies $\Lambda_C(A)^2\le2^{4\sqrt{sL_s}}2^{-n}\|A\|_F^2$; and every linear combination $g$ of $s\ge1$ $\mathbb Z_4$-quadratic phases on $\mathbb F_2^n$ has $\max_x|g(x)|^2\le2^{4\sqrt{sL_s}}\mathbb E_x|g(x)|^2$.

## Description

S3420 proves the constant $4$ and S3421 the constant $4\sqrt2$, both by bounding the program with $\mathcal S_*$, $\mathcal B_*$, which use one $r$ at all steps. The programs may choose $r$ afresh at each $t$. That choice, $r\approx x_t\propto\sqrt{t/L_t}$, gains a factor $\sqrt2$ in the exponent, hence a factor $2$ in every rank lower bound of the form $(\log_2\xi)^2/\log n$. The same arithmetic gives the constant $2\sqrt{2\log_2\gamma}$ for branching factor $\gamma$.

Proof idea. Strong induction. Rounding is absorbed by the $-6$ in $4r-6$: $(2t)^{4r-6}<2^{\Phi(t)}(2t)^{-2}$. Next $\Phi(t)-\Phi(t-r)\ge\log_2\gamma\,(1+\frac r{4t})$, by $\sqrt t-\sqrt{t-r}\ge\frac r{2\sqrt t}(1+\frac r{4t})$ and $r\ge x_t$. The surplus $\frac r{4t}$ in the exponent pays for the term $(2t)^{-2}$. For $x_t\le1$ use $\mathcal S_{\mathrm{DP}}(t)<2^t$, $\mathcal B_{\mathrm{DP}}(t)<4^t$.

Checks: $\log_2\mathcal S_{\mathrm{DP}}(20)=15.7\le29.2$; the estimate $926.7$ of referee N102 at $t=9283$ lies below $1026$, while $4\sqrt{tL_t}=1451$ there.

## Evidence

`attacks/round38-prove/P08-note.md`, section S4391.

## History

- 2026-10-31 created in round 38 by agent P08, for S3425, S3443, S3444.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q15.md`): Correct. Every step of the arithmetic lemma and both induction branches rechecked, also at $t=1,2,3,9$; unified recursion matches S3420(2), S3421(1) verbatim. |
- 2026-10-31 Created in round 38: adaptive $r$ closes the programs of S3420, S3421 at $2\sqrt2$ and $4$; used by S3444, S4392, S4394; see attacks/round38-prove/P08-report.md.
