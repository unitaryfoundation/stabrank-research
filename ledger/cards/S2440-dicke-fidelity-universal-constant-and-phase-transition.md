---
id: S2440
aliases: [S2440]
kind: theorem
title: universal pivot-coordinate bound C_k <= (3 + 2 sqrt 2)^k and the exact exponential phase transition of Dicke stabilizer fidelity F_S(D^n_k)
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0040, S0345, S3796]
assumes: []
concludes: []
related: [S0032, S0063, S0310, S2301, S2305]
proofs: [attacks/round31-argon/08-dicke-extent-subcube-projections.md]
referees: []
superseded_by: S4300
tags: [Dicke, fidelity, phase-transition, pivot-coordinates, round31]
lean:
statement_sha: a5f98aa2b52d26fc
---

## Statement

(1) For every integer $k\ge0$ and every integer $d\ge0$, $2^{-d}\bigl(\sum_{j=0}^{\min(k,d)}\binom dj\bigr)^2\le(3+2\sqrt2)^k$; hence the Dicke fidelity constant of [[S0348]] satisfies $C_k\le(3+2\sqrt2)^k=2^{2\log_2(1+\sqrt2)\,k}$.
(2) For every $n\ge2$ and $1\le k\le n-1$, put $k_*=\min(k,n-k)$ and $c=k_*/n\in(0,1/2]$. Then the stabilizer fidelity $F_S(|D^n_k\rangle)=\max_{|s\rangle\in\mathrm{Stab}_n}|\langle s|D^n_k\rangle|^2$ obeys the two-sided bounds
$$\frac{1}{\binom nk}\max_{k_*\le m\le n}2^{-(m-1)}\binom{m}{k_*}^2\ \le\ F_S(|D^n_k\rangle)\ \le\ \frac{1}{\binom nk}\max_{0\le d\le n}2^{-d}\Bigl(\sum_{j=0}^{\min(k_*,d)}\binom dj\Bigr)^2\ \le\ \frac{\min\bigl((3+2\sqrt2)^{k_*},\,2^{(2H_2(c)-1)n}\bigr)}{\binom nk}.$$
(3) Consequently, for every fixed $c\in(0,1/2]$ and $k=\lfloor cn\rfloor$, $\lim_{n\to\infty}-\frac1n\log_2 F_S(|D^n_{\lfloor cn\rfloor}\rangle)=\gamma(c)$, where $\gamma(c)=H_2(c)-2\log_2(1+\sqrt2)\,c$ for $0<c\le 1-1/\sqrt2$ and $\gamma(c)=1-H_2(c)$ for $1-1/\sqrt2\le c\le 1/2$, with $\gamma(c)>0$ for all $c\in(0,1/2)$.

## Description

Establishes the universal closed-form upper bound $C_k\le(3+2\sqrt2)^k$ on the Dicke stabilizer fidelity constant $C_k=\sup_{d\ge0}2^{-d}\binom{d}{\le k}^2$ of [[S0348]], together with its finite-$n$ refinement over $0\le d\le n$ and matching lower bound. Proof: for any $x\in(0,1]$, $\sum_{j=0}^{\min(k,d)}\binom dj\le x^{-k}(1+x)^d$, so $2^{-d}\binom{d}{\le k}^2\le x^{-2k}((1+x)^2/2)^d$. Setting $x=\sqrt2-1$ makes $(1+x)^2/2=1$ and $x^{-2}=(\sqrt2+1)^2=3+2\sqrt2$, proving (1) for all $d\ge0$. When $c=k_*/n\in[1-1/\sqrt2,1/2]$, setting $x=c/(1-c)\in[\sqrt2-1,1]$ makes $(1+x)^2/2\ge1$, so for all $0\le d\le n$ the right-hand side is maximized at $d=n$, where $x^{-2k_*}((1+x)^2/2)^n=2^{(2H_2(c)-1)n}$. The lower bound is attained by the constant-phase stabilizer state on the $(m-1)$-dimensional subcube parity flat $A_m=\{x\in\mathbb F_2^n:\sum_{i=1}^m x_i\equiv k_*\pmod 2,\ x_{m+1}=\dots=x_n=0\}$ at $m=\min(n,\lfloor(2+\sqrt2)k_*\rfloor)$. The exponential rate $\gamma(c)$ has a second-order phase transition at $c^*=1-1/\sqrt2\approx0.29289$ (where subcube localization $m<n$ transitions to full-cube parity saturation $m=n$) and attains its global maximum $\gamma(\sin^2(\pi/8))=-\log_2\cos^2(\pi/8)\approx0.22845$ at $c=\sin^2(\pi/8)=\frac{2-\sqrt2}{4}\approx0.14645$.

## Evidence

`attacks/round31-argon/08-dicke-extent-subcube-projections.md` Section 1 (Theorem 1.1); verified numerically in `scripts/r31_08_dicke_extent_check.py`.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N122.md`, under this card.

## History

- 2026-10-22 created in round 31 by agent 08.
- 2026-10-30 attacks/round35-repair/W2-A-report.md: S0348 re-pointed to S3796, where only the range changes, to $n\ge3$.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N122.md`): Wrong. Last inequality of (2): the min is proved only for $c\ge1-1/\sqrt2$. At $n=8,k=1$ it gives $F_S\le0.2027$, but the card's own lower bound and S3796 give $9/32$. |
- 2026-10-31 Last inequality of (2) is false below $c^*$: $n=8$, $k=1$ gives $F_S\le0.2027<9/32$ (attacks/round36-referee/referee-N122.md); what stands is S4300, see attacks/round36-referee/Y14-report.md.
