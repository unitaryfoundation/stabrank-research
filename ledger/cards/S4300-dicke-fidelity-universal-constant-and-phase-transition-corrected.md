---
id: S4300
aliases: [S4300]
kind: theorem
title: universal bound C_k <= (3 + 2 sqrt 2)^k and the Dicke fidelity phase transition, with the case split in the upper bound
status: refereed
priority: high
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0004, S0040, S0345, S3796, S4090]
assumes: []
concludes: []
related: [S2440, S0032, S0063, S0310, S2301, S2305]
proofs: [attacks/round31-argon/08-dicke-extent-subcube-projections.md, attacks/round36-referee/referee-N122.md]
referees: [attacks/round36-referee/referee-N123.md]
superseded_by:
tags: [Dicke, fidelity, phase-transition, pivot-coordinates, round36, successor]
lean:
statement_sha: 819cb14ca6c4a190
---

## Statement

(1) For every integer $k\ge0$ and every integer $d\ge0$, $2^{-d}\bigl(\sum_{j=0}^{\min(k,d)}\binom dj\bigr)^2\le(3+2\sqrt2)^k$; hence the Dicke fidelity constant $C_k:=\sup_{d\ge0}2^{-d}\bigl(\sum_{j=0}^{\min(k,d)}\binom dj\bigr)^2$ of [[S3796]] satisfies $C_k\le(3+2\sqrt2)^k=2^{2\log_2(1+\sqrt2)\,k}$.
(2) For every $n\ge2$ and $1\le k\le n-1$, put $k_*=\min(k,n-k)$, $c=k_*/n\in(0,1/2]$ and $c^*=1-1/\sqrt2$. Then the stabilizer fidelity $F_S(|D^n_k\rangle)=\max_{|s\rangle\in\mathrm{Stab}_n}|\langle s|D^n_k\rangle|^2$ obeys
$$\frac{1}{\binom nk}\max_{k_*\le m\le n}2^{-(m-1)}\binom{m}{k_*}^2\ \le\ F_S(|D^n_k\rangle)\ \le\ \frac{1}{\binom nk}\max_{0\le d\le n}2^{-d}\Bigl(\sum_{j=0}^{\min(k_*,d)}\binom dj\Bigr)^2\ \le\ \frac{(3+2\sqrt2)^{k_*}}{\binom nk},$$
and if moreover $c\ge c^*$, the last numerator may be replaced by $2^{(2H_2(c)-1)n}$. In all cases, with $\gamma$ as in (3), $F_S(|D^n_k\rangle)\le\sqrt{8nc(1-c)}\,2^{-\gamma(c)n}$.
(3) For every fixed $c\in(0,1/2]$ and $k=\lfloor cn\rfloor$, $\lim_{n\to\infty}-\frac1n\log_2 F_S(|D^n_{\lfloor cn\rfloor}\rangle)=\gamma(c)$, where $\gamma(c)=H_2(c)-2\log_2(1+\sqrt2)\,c$ for $0<c\le c^*$ and $\gamma(c)=1-H_2(c)$ for $c^*\le c\le1/2$, with $\gamma(c)>0$ for all $c\in(0,1/2)$.

## Description

Successor of S2440, refuted by `attacks/round36-referee/referee-N122.md`. What was wrong: the last inequality of the sealed (2) took a min of the two numerators for every $c$. The second numerator is proved only for $c\ge c^*$, and below $c^*$ the sealed bound is false. At $n=8$, $k=1$ it gives $F_S\le0.2027$, while the sealed lower bound at $m=3$ and S3796 give $F_S(W_8)=9/32$. The function $2H_2(c)-1-2\log_2(1+\sqrt2)c$ is concave with a double zero at $c^*$, so the second numerator is always the smaller one, and the min asserted rate at least $1-H_2(c)$ for every $c$, against the sealed (3).

What changed: the min is replaced by the two cases of route Theorem 1.1(2). The route's display $F_S\le\sqrt{8nc(1-c)}\,2^{-\gamma(c)n}$ is added, since S2442 and S4303 need it and it holds by the same split. $C_k$ is defined here instead of by a pointer to deprecated S0348. Everything else is the sealed text.

Proof. (1): for $x\in(0,1]$, $\sum_{j\le\min(k,d)}\binom dj\le x^{-k}(1+x)^d$, so $2^{-d}(\cdot)^2\le x^{-2k}((1+x)^2/2)^d$; take $x=\sqrt2-1$. (2): the flat formula is S0345. The pivot bound $|A\cap\Lambda_{k_*}|\le\sum_{j\le k_*}\binom{\dim A}{j}$ is S4090(1), which gives the middle bound, and (1) gives the last. For $c\ge c^*$ take $x=c/(1-c)\in[\sqrt2-1,1]$: the base $(1+x)^2/2\ge1$ lets $d$ go up to $n$, which gives $2^{(2H_2(c)-1)n}$. Below $c^*$ the base is less than 1 at this $x$ and the step fails. The lower bound is the constant-phase state on $\{x:\sum_{i\le m}x_i\equiv k_*\bmod 2,\ x_{m+1}=\dots=x_n=0\}$. The $\gamma$ display follows from $\binom n{k_*}\ge2^{H_2(c)n}/\sqrt{8nc(1-c)}$ in each case. (3): take $m=\lfloor(2+\sqrt2)k_*\rfloor\le n$ for $c\le c^*$ and $m=n$ for $c\ge c^*$. The route's positivity argument is loose for a piecewise $\gamma$; use concavity on $(0,c^*]$ with $\gamma(0)=0<\gamma(c^*)$, and $1-H_2(c)>0$ on $[c^*,1/2)$.

The rate has a second-order phase transition at $c^*$ and its global maximum $-\log_2\cos^2(\pi/8)\approx0.22845$ at $c=\sin^2(\pi/8)$.

`uses`: as in S2440, with S4090 added. S3796 carries $C_k$ through Note 7 but does not state the pivot bound.

## Evidence

- `attacks/round31-argon/08-dicke-extent-subcube-projections.md`, Section 1 (Theorem 1.1).
- `attacks/round36-referee/referee-N122.md`: table row, "Clauses that stand" and the note on S2440 (counterexample and repair).
- `scripts/r31_08_dicke_extent_check.py`, named by the root; not re-run here.

## History

- 2026-10-31 created in round 36 by agent Y14 as the successor of S2440 (`attacks/round36-referee/Y14-report.md`).
- 2026-10-31 Successor of S2440 with the case split in (2); attacks/round36-referee/Y14-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N123.md`): Correct. Case split repairs the root; $x=c/(1-c)$ step needs $c\ge c^*$, as sealed. Both $\gamma$ cases follow from the entropy bound; $\gamma$ is continuous, so (3) survives $c_n\ne c$. Hand checks at $n=2,3,4$. |
