---
id: S1642
aliases: [S1642]
kind: proposition
title: sharpness of flat-layer stability - Hamming cosets at density 1/d without swap pairs, even-block codes needing eps^(-2/k) constraints, 1/eps big classes
status: refuted
priority: normal
date: 2026-10-10
round: attacks/round30-structure
uses: [S0041, S1640, S1641]
related: [S0065, S4250]
proofs: [attacks/round30-structure/02-flat-layer-stability.md]
referees: [attacks/round30-structure/09-referee-02.md]
superseded_by: S4250
tags: [Dicke, geometry, coding, stability, sharpness]
statement_sha: 9683f202c5407251
---

## Statement

(1) For $n=2^c-1$ the $n+1$ cosets of the binary Hamming code partition $\mathbb F_2^n$; each has dimension $d=n-c$ and $\sigma=1$ ([[S1640]]), and some coset meets $\Lambda_k$ in at least $\binom nk/(n+1)\ge\binom dk/(n+1)$ points. So the order $d^{k-1}$ of [[S1640]](b) at $\sigma=1$ is attained; for $k=3$ the code has exactly $\binom n2/3$ weight-$3$ words, within a factor $4+o(1)$ of that bound.
(2) Let $k$ be even, $q$ fixed and $F=\{y\in\mathbb F_2^{qs}:|y\cap P_j|\text{ even},\ j\le q\}$ for $q$ blocks of size $s$. As $s\to\infty$ the fraction $\epsilon$ of weight-$k$ words of $\mathbb F_2^{qs}$ lying in $F$ tends to $k!\,[t^k](\cosh t)^q/q^k\le(k-1)!!\,q^{-k/2}$, and every $W\subseteq[qs]$ such that $F\cap\mathbb F_2^W$ contains a quarter of the weight-$k$ words of $F$ meets at least $(\frac14-o(1))q$ blocks; $F\cap\mathbb F_2^W$ then has codimension $\ge(\frac14-o(1))q\ge(\frac14-o(1))((k-1)!!/\epsilon)^{2/k}$ in $\mathbb F_2^W$.
(3) If the columns of a $c\times d$ matrix $H$ run through all of $\mathbb F_2^c$, each $d2^{-c}$ times, then $\{Hy=0\}$ has $2^c$ swap classes of size $d2^{-c}$ and weight-$k$ density $2^{-c}(1+O(k^22^c/d))$.

## Description

Shows that [[S1641]] cannot be improved in kind. (1): the transition is at density $\Theta_k(1/d)$; above $(k+1)/(d-2k+1)$ a flat must have a swap pair, at density $\approx1/d$ it need have none, and [[S1641]] is then vacuous. (2): "few weight constraints" means polynomially many in $1/\epsilon$; no $O(\log1/\epsilon)$ codimension statement holds. Proof of (2): counts are $s^kp(r)(1+o(1))$ with $p(r)=[t^k](\cosh t)^r$, a nonnegative combination $\sum_{m\ge1}c_m\binom rm$ (not a polynomial with nonnegative monomial coefficients: $p(r)=\frac{r^2}8-\frac r{12}$ at $k=4$), and $\binom rm/r$ is nondecreasing in $r$, so $p(r)\le\frac rqp(q)$ for $r\le q$; $\cosh t\le e^{t^2/2}$ coefficientwise. (3): $\Theta(1/\epsilon)$ big blocks occur. In the polynomial regime $\epsilon\approx n^{-2}$ relevant to cheap decompositions every structural conclusion is empty ([[S1644]]).

## Evidence

Route file Proposition 2.2.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N53.md`, under this card.

## History

- 2026-10-10 created in round 30 by route 02.
- 2026-10-10 refereed Correct after fixes by round 30 route 09 (`attacks/round30-structure/09-referee-02.md`): (1) to (3) re-derived; exact checks with `scripts/r30_09_ham.py` ($7=\binom72/3$ weight-3 words at $n=7$; even-block densities and quarter-block counts at $(k,q)=(4,4),(4,8),(6,6),(2,8)$). Description fix: old "a polynomial with nonnegative coefficients and $p(0)=0$, so $p(r)\le\frac rqp(q)$", new "a nonnegative combination $\sum_{m\ge1}c_m\binom rm$ (...), and $\binom rm/r$ is nondecreasing in $r$, so $p(r)\le\frac rqp(q)$ for $r\le q$" (the old reason is false at $k=4$; the conclusion holds). Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N53.md`): Wrong. Last inequality of (2) is reversed: $\epsilon\le(k-1)!!q^{-k/2}$ gives $q\le((k-1)!!/\epsilon)^{2/k}$. At $k=12$, $q=1$, $W=[s]$: codimension $1$, sealed bound $\to1.16\ldots$. |
- 2026-10-31 Referee N53: last inequality of (2) reversed; counterexample k=12, q=1, W=[s]. Successor S4250 keeps (1), (3), corrects (2). attacks/round36-referee/Y9-report.md.
