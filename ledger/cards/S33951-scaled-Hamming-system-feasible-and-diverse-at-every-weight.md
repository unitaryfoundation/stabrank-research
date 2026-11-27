---
id: S33951
aliases: [S33951]
kind: proposition
title: scaled Hamming barrier - the uniform odd-Hamming system at any weight W >= n - 2 covers, survives every small restriction, and is 2W/(n+1)-diverse, so linear constraints cannot prove TD even with quadratic floors
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S33563, S33805]
assumes: []
concludes: []
related: [S33801, S33802, S33803, S33565, S33710]
proofs: [attacks/round52-first-rungs/44-referee-39.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, barrier, Hamming-code]
lean:
statement_sha: 0d41dc535fdbd7ac
---

## Statement

Let $n=2^k-1\ge15$, let $W\ge n-2$, and give each distinct coordinate relabeling $\pi(s_H)$ of the odd Hamming term $s_H$ of [[S33563]] the same weight, with total weight $W$. Then every $x\in\mathbb F_2^n$ with $|x|=3$ lies in supports of total weight $\frac W{n-2}$; every relabeling meets every subcube $\{x_J=\beta\}$ with $|J|\le\frac{n-3}2$; and for every Hermitian Pauli operator $Q$ and $\lambda\in\{\pm1\}$ the total weight of the relabelings with $Q\pi(s_H)=\lambda\pi(s_H)$ is $0$ if the $X$-weight of $Q$ is odd or $2$ or $Q=\pm Z^z$ with $1\le|z|\le3$, and at most $\frac{2W}{n+1}$ if the $X$-weight of $Q$ is at least $4$.

## Description

[[S33805]] and the covering count of [[S33563]], scaled by $\frac W{n-2}$, plus one observation: the dual of the direction space of $s_H$ (simplex code plus $\mathbf 1$) has no nonzero word of weight $<\frac{n-1}2$, so the coordinates on any $J$ with $|J|\le\frac{n-3}2$ map the support onto $\mathbb F_2^J$ and no restriction of codimension $\le\frac{n-3}2$ kills a copy.

Why it is needed. S33805 and line 39 (Section 1.6) read the barrier as "TD ([[S33803]]) cannot be proved from covering, slice and stabilizer-sharing constraints". At weight $n-2$ this only holds while the floors are $\le n-4$; TD's conclusion $|T|\ge\chi(D^m_3)+\epsilon m$ is relative, and an inductive argument may feed in large floors, which the unscaled system violates. The scaled system closes that gap. Take $n=m+1$ and $W=\chi(D^m_3)$. It meets covering, every restriction floor $\le W$ ($\chi(D^m_3)$, $\chi(D^{m+1-|J|}_3)$, $\chi(D^m_2)$, the pair-cut floor $\chi(D^{m-1}_3)$, ...), every sharing constraint of [[S33801]] at $X$-weight $\ge4$ with floor $\chi(D^{m-3}_3)$ if $\chi(D^m_3)-\chi(D^{m-3}_3)\ge\frac2{n+1}\chi(D^m_3)$, the constraints of [[S33802]], and $\epsilon m$-diversity if $\chi(D^m_3)\le\frac\epsilon2(n^2-1)$. Its weight is $\chi(D^m_3)<\chi(D^m_3)+\epsilon m$. These side conditions hold in every smooth scenario $\chi(D^j_3)\approx cj^2$ with $c<\frac\epsilon2$ and $\chi(D^j_2)\le\chi(D^j_3)$, which is consistent with the conclusion of [[S33804]]. So these linear constraints cannot prove TD even with quadratic floors fed in by induction: a proof needs junk cancellation or other non-linear input, as for HW [[S33565]]. At other lengths, the shortening of [[S33710]] keeps the copies diverse (their $X$-supports still lie in relabelled $V_H$).

## Evidence

`attacks/round52-first-rungs/44-referee-39.md`, Section 4.2.

## History

- 2026-11-22 created in round 52 by referee line 44 (scope fix for the barrier reading of S33805, line 39).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
