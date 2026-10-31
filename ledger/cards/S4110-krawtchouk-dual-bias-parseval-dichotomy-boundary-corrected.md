---
id: S4110
aliases: [S4110]
kind: theorem
title: Krawtchouk dual-bias layer bound, Parseval column-class second moment, and codimension-bias dichotomy with the boundary case corrected
status: refereed
priority: high
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S2560, S2563]
assumes: []
concludes: []
related: [S2564, S1643, S1644, S2561, S2562, S2569]
proofs: [attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md, attacks/round36-referee/referee-N04.md]
referees: [attacks/round36-referee/referee-N43.md]
superseded_by:
tags: [krawtchouk, fourier-analysis, dual-bias, column-classes, parseval, successor]
lean:
statement_sha: 41dc6a027b3ba987
---

## Statement

Let $A=\{x\in\mathbb F_2^n:Mx=b\}=x_0+A_0$ be a $d$-dimensional affine flat with dual code $A_0^\perp=\mathrm{rowspan}(M)$, $|A_0^\perp|=2^{n-d}$, and column class sizes $s_0(A)=|C_0(A)|$, $s_v(A)=|C_v(A)|$ ($v\in\mathbb F_2^{n-d}\setminus\{0\}$) as in [[S2560]]. Let $B_k(b;n)$ be the envelope of [[S2563]]; maxima of $B_k$ run over $b\equiv n\pmod2$, and an empty maximum is $0$.

1. **(Parseval.)**
   $$\frac1{2^{n-d}}\sum_{h\in A_0^\perp}(n-2|h|)^2=s_0(A)^2+\sum_{v\ne0}s_v(A)^2,\qquad\sum_{h\in A_0^\perp\setminus\{0\}}(n-2|h|)^2=2^{n-d}\Big(s_0(A)^2+\sum_{v\ne0}s_v(A)^2\Big)-n^2.$$

2. **(Dual-bias layer bound.)** For $\Delta\in\{0,1,\dots,n\}$ put $N_{>\Delta}:=|\{h\in A_0^\perp\setminus\{0\}:|n-2|h||>\Delta\}|$. Then
   $$N_{>\Delta}\le\frac{2^{n-d}\big(s_0(A)^2+\sum_{v\ne0}s_v(A)^2\big)-n^2}{(\Delta+1)^2},$$
   $$|A\cap\Lambda_k|\le\frac1{2^{n-d}}\binom nk+\Big(1-\frac{N_{>\Delta}+1}{2^{n-d}}\Big)\max_{0\le b\le\Delta}B_k(b;n)+\frac{N_{>\Delta}}{2^{n-d}}\max_{\Delta<b\le n}B_k(b;n).$$

3. **(Codimension-bias dichotomy.)** Let $1\le k\le n/2$, $\Delta\ge0$ and $\eta\in(0,1]$ with $\max_{0\le b\le\Delta}B_k(b;n)\le\frac\eta2\binom nk$, and let $|A\cap\Lambda_k|\ge\eta\binom nk$. Then $N_{>\Delta}+1>\frac\eta22^{n-d}$ and
   $$\max_{v\in\mathbb F_2^{n-d}}s_v(A)=\max\big(s_0(A),s_{\max}(A)\big)\ge\frac n{2^{n-d}}+\frac{(\Delta+1)^2}n\Big(\frac\eta2-\frac1{2^{n-d}}\Big).$$
   In particular, either $n-d<\log_2(2/\eta)$, or $N_{>\Delta}\ge\max\big(1,\frac\eta22^{n-d}-1\big)$.

## Description

Successor of S2564. Parts 1 and 2 are the root's text. Part 3 changes only at the boundary.

What was wrong. S2564(3) says $N_{>\Delta}\ge\frac\eta22^{n-d}-1>0$ in its second alternative, and its first alternative is strict. At $2^{n-d}=2/\eta$ neither holds as written: $n=3$, $k=1$, $\eta=1$, $\Delta=1$, $A=\{x_1+x_2+x_3=1\}$ has $n-d=1=\log_2(2/\eta)$ and $\frac\eta22^{n-d}-1=0$ (`attacks/round36-referee/referee-N04.md`). The root's proof treats only $2^{n-d}>2/\eta$.

What changed. The strict bound $N_{>\Delta}+1>\frac\eta22^{n-d}$ replaces the chain, and $\max(1,\cdot)$ replaces "$>0$". The lower bound on $\max_vs_v$ now holds with no case split. The bound $\max_bB_k(b;n)\le\binom nk$, which the root used without proof, is below. S1643 was cited for the Krawtchouk expansion and does not contain it; the expansion is one line. S0004, S1640 were never invoked. S1644 is a proved obstruction, not an open gap, so "resolving" is dropped from the title.

Proof. Part 1: for $h=u^TM$, $n-2|h|=\sum_i(-1)^{\langle u,m_i\rangle}$; square and average over $u$. Part 2: Markov, then $\mathbf 1_A=2^{-(n-d)}\sum_{h\in A_0^\perp}(-1)^{\langle h,x_0\rangle}(-1)^{\langle h,\cdot\rangle}$ summed over $\Lambda_k$ gives $|A\cap\Lambda_k|=2^{-(n-d)}\binom nk+2^{-(n-d)}\sum_{h\ne0}(-1)^{\langle h,x_0\rangle}K_k(|h|;n)$; apply [[S2563]](2) term by term. Part 3: with $m=\lfloor(n-b)/2\rfloor$ and $b\equiv n$ mod $2$, $B_k(b;n)=[t^k](1+t^2)^m(1+t)^b\le[t^k](1+t)^{2m+b}=\binom nk$. Put $N=N_{>\Delta}$. Part 2 gives $\eta\le\frac{N+1}{2^{n-d}}+(1-\frac{N+1}{2^{n-d}})\frac\eta2$, so $\frac\eta2\le\frac{N+1}{2^{n-d}}(1-\frac\eta2)$ and $N+1>\frac\eta22^{n-d}$. If $2^{n-d}\ge2/\eta$ this gives $N+1>1$, so $N\ge1$. Finally Part 1 gives $N(\Delta+1)^2\le2^{n-d}\sum_vs_v^2-n^2$, $\sum_vs_v^2\le n\max_vs_v$ since $\sum_vs_v=n$, and $\frac N{2^{n-d}}>\frac\eta2-\frac1{2^{n-d}}$.

## Evidence

- `attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md`, Theorem 4.2.
- `attacks/round36-referee/referee-N04.md`, sections 2 and 4, S2564.

## History

- 2026-10-30 created in round 36 by agent Z4 as successor of S2564.
- 2026-10-30 attacks/round36-referee/Z4-report.md: successor of S2564.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N43.md`): Correct. Parseval, Markov, the Fourier split and the dichotomy all check; $\Delta\ge n$ is excluded by $B_k(n;n)=\binom nk$. |
