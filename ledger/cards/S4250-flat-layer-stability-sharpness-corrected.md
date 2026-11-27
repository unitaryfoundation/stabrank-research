---
id: S4250
aliases: [S4250]
kind: proposition
title: sharpness of flat-layer stability corrected - Hamming cosets at density 1/d without swap pairs, even-block codes needing order eps^(-2/k) constraints, 1/eps big classes
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0041, S1640]
assumes: []
concludes: []
related: [S1642, S0065, S1641, S1644]
proofs: [attacks/round30-structure/02-flat-layer-stability.md, attacks/round36-referee/referee-N53.md]
referees: [attacks/round36-referee/referee-N116.md]
superseded_by:
tags: [Dicke, geometry, coding, stability, sharpness, round36]
lean:
statement_sha: b2a999e807de1eb8
---

## Statement

(1) For $n=2^c-1$ the $n+1$ cosets of the binary Hamming code partition $\mathbb F_2^n$; each has dimension $d=n-c$ and $\sigma=1$ ([[S1640]]), and some coset meets $\Lambda_k$ in at least $\binom nk/(n+1)\ge\binom dk/(n+1)$ points. So the order $d^{k-1}$ of [[S1640]](b) at $\sigma=1$ is attained; for $k=3$ the code has exactly $\binom n2/3$ weight-$3$ words, within a factor $4+o(1)$ of that bound.
(2) Let $k\ge2$ be even, $q$ fixed and $F=\{y\in\mathbb F_2^{qs}:|y\cap P_j|\text{ even},\ j\le q\}$ for $q$ blocks $P_1,\dots,P_q$ of size $s$; every $o(1)$ below is as $s\to\infty$ with $k,q$ fixed. The fraction $\epsilon$ of weight-$k$ words of $\mathbb F_2^{qs}$ lying in $F$ tends to $\epsilon_\infty:=k!\,[t^k](\cosh t)^q/q^k\le(k-1)!!\,q^{-k/2}$, and every $W\subseteq[qs]$ such that $F\cap\mathbb F_2^W$ contains a quarter of the weight-$k$ words of $F$ meets at least $(\frac14-o(1))q$ blocks; $F\cap\mathbb F_2^W$ then has codimension $\ge(\frac14-o(1))q$ in $\mathbb F_2^W$. If moreover $q\ge k$, then $\epsilon_\infty\ge(k-1)!!\,(2q)^{-k/2}$, so this codimension is $\ge(\frac18-o(1))((k-1)!!/\epsilon)^{2/k}$.
(3) If the columns of a $c\times d$ matrix $H$ run through all of $\mathbb F_2^c$, each $d2^{-c}$ times, then $\{Hy=0\}$ has $2^c$ swap classes of size $d2^{-c}$ and weight-$k$ density $2^{-c}(1+O(k^22^c/d))$.

## Description

Successor of [[S1642]], which round 36 refuted (referee N53). Items (1) and (3) are unchanged.

What was wrong. The last inequality of (2) was reversed: $\epsilon\le(k-1)!!\,q^{-k/2}$ gives $q\le((k-1)!!/\epsilon)^{2/k}$, not $\ge$. Counterexample to the sealed text: $k=12$, $q=1$, $F$ the even words of $\mathbb F_2^s$, $W=[s]$. Then $\epsilon=1$ for every $s$ and the codimension is $1$, while the sealed bound is $(\frac14-o(1))\cdot11!!^{1/6}>1.15-o(1)$. The sealed form survives only at $k=2$.

What changed. The false inequality is replaced by a true one of the same shape, at the price of the constant $\frac18$ and the hypothesis $q\ge k$. The hypothesis $k\ge2$ and the meaning of $o(1)$ are now written out. [[S1641]] moves from `uses` to `related`: no clause invokes it.

The message of the card stands: even-block codes need $\Omega_k(\epsilon^{-2/k})$ weight constraints, polynomially many in $1/\epsilon$, so no $O(\log1/\epsilon)$ codimension statement holds. [[S1641]] cannot be improved in kind. (1): the transition is at density $\Theta_k(1/d)$. (3): $\Theta(1/\epsilon)$ big blocks occur.

Proof of (2). Put $p(r)=[t^k](\cosh t)^r$. The weight-$k$ words of $F$ number $s^kp(q)(1+o(1))$, and inside a $W$ meeting $r$ blocks at most $s^kp(r)$. Since $(\cosh t)^r=\sum_m\binom rm(\cosh t-1)^m$, one has $p(r)=\sum_{m\ge1}c_m\binom rm$ with $c_m\ge0$ (not a polynomial with nonnegative monomial coefficients: $p(r)=\frac{r^2}8-\frac r{12}$ at $k=4$), and $\binom rm/r$ is nondecreasing, so $p(r)\le\frac rqp(q)$ for $r\le q$. Hence $\frac rq\ge\frac14-o(1)$. The parity constraints on the blocks met are independent, so the codimension is the number of blocks met. $\cosh t\le e^{t^2/2}$ coefficientwise gives the upper bound on $\epsilon_\infty$. For $q\ge k$: $p(q)\ge\binom q{k/2}2^{-k/2}\ge(q/4)^{k/2}/(k/2)!$, and $k!/(k/2)!=2^{k/2}(k-1)!!$ gives $\epsilon_\infty\ge(k-1)!!\,(2q)^{-k/2}$.

## Evidence

- `attacks/round30-structure/02-flat-layer-stability.md` Proposition 2.2. Its item 2 carries the reversed inequality and the false "nonnegative coefficients" step; the Description above replaces both.
- `attacks/round36-referee/referee-N53.md` Sections 2 and 4: the counterexample and the replacement bound.
- `attacks/round30-structure/09-referee-02.md`: exact checks of (1) to (3) on small cases.

## History

- 2026-10-31 created in round 36 by agent Y9 as the successor of S1642.
- 2026-10-31 Created by Y9 as the successor of S1642. attacks/round36-referee/Y9-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N116.md`): Correct. (1), (3) rechecked. (2): $p(r)=\sum_mc_m\binom rm$ gives $p(r)\le\frac rqp(q)$; $q\ge k$ gives $\epsilon_\infty\ge(k-1)!!(2q)^{-k/2}$, so constant $\frac18$. New inequality has the right direction. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
