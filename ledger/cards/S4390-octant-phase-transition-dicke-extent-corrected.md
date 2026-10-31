---
id: S4390
aliases: [S4390]
kind: theorem
title: Exact variational octant phase transition at (3-sqrt(3))/4 for Dicke stabilizer extent, with corrected values
status: refereed
priority: high
date: 2026-10-31
round: attacks/round38-prove
uses: [S4301]
assumes: []
concludes: []
related: [S3424, S2603, S0001, S0004, S0040, S3423]
proofs: [attacks/round38-prove/P08-note.md]
referees: [attacks/round38-prove/referee-Q15.md]
superseded_by:
tags: [Dicke, extent, magic-states, product-probes, phase-transition, round38, successor]
lean:
statement_sha: 9a2179dfbeda3502
---

## Statement

For $p\in(0,\frac12]$ let $q(p)=q_{\pi/4}(p)=\max\bigl(1-p,\frac12+\sqrt{p(1-p)/2}\bigr)$ be the stabilizer fidelity of $\sqrt{1-p}\,|0\rangle+e^{i\pi/4}\sqrt p\,|1\rangle$ (S4301(1)). It is uniquely minimized at $p_M=\frac{3-\sqrt3}6$, with $q(p_M)=1-p_M$ and $\frac{1-p_M}{p_M}=2+\sqrt3$. For $c\in(0,\frac12]$ put
$$R(c,p)=\lim_{n\to\infty}\frac1n\log_2\frac{\binom n{\lfloor cn\rfloor}p^{\lfloor cn\rfloor}(1-p)^{n-\lfloor cn\rfloor}}{q(p)^n}=H_2(c)+c\log_2p+(1-c)\log_2(1-p)-\log_2q(p),$$
and $c_M^*=\frac{3-\sqrt3}4=\frac32p_M$.

1. $R(c,\cdot)$ has a unique maximizer $p^*(c)$ on $(0,\frac12]$, with $p^*(c)=p_M$ for $0<c\le c_M^*$ and
$$p^*(c)=\frac12\Bigl(1-\frac{1-2c}{2-\sqrt{1+4c(1-c)}}\Bigr)\qquad(c_M^*\le c\le\tfrac12).$$
2. $\beta(c):=R(c,p^*(c))\le\liminf_n\frac1n\log_2\xi(|D^n_{\lfloor cn\rfloor}\rangle)$. On $(0,c_M^*]$, $\beta(c)=H_2(c)-c\log_2(2+\sqrt3)$. The function $\beta$ has its unique global maximum on $(0,\frac12]$ at $c=p_M$, with value $\log_2(3-\sqrt3)=0.342497$. Further $\beta(c_M^*)=0.298809$ and $\beta(\frac12)=\log_2(4-2\sqrt2)=0.228447$, each rounded to six places. For every $c\in(0,\frac12)\setminus\{p_M\}$, $\beta(c)>R(c,c)$.
3. (Second-order transition.) $\beta$ is $C^1$ on $(0,\frac12]$, with $\beta'(c)=\log_2\frac{(1-c)p^*(c)}{c(1-p^*(c))}$. The function $p^*$ is continuous, with one-sided slopes $0$ and $\frac43$ at $c_M^*$, and $\beta''(c_M^*{+})-\beta''(c_M^*{-})=8/\ln2$.

## Description

Successor of S3424. What was wrong with the root: its value $\beta(c_M^*)\approx0.3016412$ is false (true $0.298809$), and the last digits of $0.3424968$, $0.2284469$ are off (true $0.3424969$, $0.2284467$). Its inline proof states $f'=(1+2s)^{-2}$, which is false; the true value is $f'=\frac{1+4s}{4s(1+2s)^2}$, still positive. "Second-order" is now a precise clause.

Proof idea. $R(c,p)=-D(c\|p)-\log_2q(p)$. Left of $p_M$, $R$ increases in $p$. Right of it, $(\ln2)\partial_pR=(c-f(p))/(p(1-p))$ with $f=\frac{p+s}{1+2s}$ strictly increasing from $c_M^*$ to $\frac12$. Maximum over $c$: the identity gives $\beta(c)\le-\log_2q(p^*(c))\le-\log_2q(p_M)$, with equality only at $c=p_M$.

## Evidence

`attacks/round38-prove/P08-note.md`, section S3424. Source: `attacks/round32-krypton/09-writeup-mod3-and-dicke-extent-rank-paper.md`.

## History

- 2026-10-31 created in round 38 by agent P08 as the successor of S3424.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q15.md`): Correct. Corner, derivative, $f'$, maximizer, closed form, values and the jump $8/\ln2$ all rederived; $\beta(c_M^*)=0.298809$ recomputed two ways. |
- 2026-10-31 Created in round 38 as the successor of S3424, with corrected values and a precise second-order clause; see attacks/round38-prove/P08-report.md.
