---
id: S35312
aliases: [S35312]
kind: proposition
title: the star ladder - layer-k star numbers P_k(m) satisfy P_0(m) = m - 3, P_(k-1)(m-1) <= P_k(m) <= sum_p P_(k-1)(m-p) <= binom(m-3,k+1), chi(D^m_k) <= 2 P_k(m) + 2, and P_1(m) = m - 4 for m <= 7
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S34132, S34734]
assumes: []
concludes: []
related: [S34738, S34735, S1125, S0338]
proofs: [attacks/round53-pg/03-low-dimension-normal-form.md]
referees: [attacks/round53-pg/07-referee-03.md]
superseded_by:
tags: [Dicke, junk, star, construction, restricted-class, ladder]
lean:
statement_sha: f6f65f2fd2d021a0
---

## Statement

For $0\le k\le3$ and $m\ge k+4$ let $\Pi_k\subseteq\mathbb F_2^m$ be the strings of the parity of $k$, $M^{(k)}=\{x:|x|\equiv k\ (\mathrm{mod}\ 4)\}$, $E^{(k)}=M^{(k)}\cap\{|x|\ge k+4\}$, and let $P_k(m)$ be the least number of affine flats $F_j\subseteq\Pi_k$ with no point of weight $k$ whose sets $F_j\cap M^{(k)}$ partition $E^{(k)}$. Then:
(a) $P_0(m)=m-3$;
(b) $P_{k-1}(m-1)\le P_k(m)\le\sum_{p=1}^{m-k-3}P_{k-1}(m-p)\le\binom{m-3}{k+1}$ for $1\le k\le3$;
(c) $\chi(D^m_k)\le2P_k(m)+2$ for $1\le k\le3$;
(d) $P_1(5)=1$, $P_1(6)=2$, $P_1(7)=3$.

## Description

$P_3$ is the star number $P(n)$ of [[S34734]]; this card puts it on a ladder. (a): first-one cells give $m-3$; the per-face polynomial argument of [[S34734]] at layer $0$ (flats avoiding $0$ lie in hyperplanes $\langle a,u\rangle=1$, and $\prod_j(1+\langle a_j,u\rangle)(1+\sum u_i)(1+e_2(u))=\delta_0$) gives $\ge m-3$. (b) lower: the traces on the face $x_1=1$ form a layer-$(k-1)$ family on $m-1$ coordinates; upper: split $E^{(k)}$ by the first one $p$ and lift optimal layer-$(k-1)$ families on the coordinates after $p$; hockey stick for the closed form. (c): $\mathbf 1_{\Pi_k}-\sum_j\mathbf 1_{F_j}=\delta_{m,k}$ on $M^{(k)}$ and the mod-4 sieve ([[S34132]]). (d): lower bound $m-4$ from (a), (b); explicit families of 1, 2, 3 flats (evidence file, Section 1.5(iii)).

Readings. Lower bounds climb: $P(n)\ge P_2(n-1)\ge P_1(n-2)\ge n-6$. So the weak form of the star question [[S34738]] ($P(n)\ge n^{1+\delta}$) follows from $P_2(m)\ge m^{1+\delta}$, which [[S1125]] implies via (c), or from $P_1(m)\ge m^{1+\delta}$, which (d) makes doubtful. Upper bounds descend: $\chi(D^n_3)\le2n\max_{m<n}P_2(m)+2$, the star-class form of the first-one recursion. The star class at layer 3 beats the low-junk floor only if $P(n)=o(n^3/\log^3n)$.

## Evidence

`attacks/round53-pg/03-low-dimension-normal-form.md`, Section 1.5(iii).

## History

- 2026-11-22 created in round 53 by line 03.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); cites cards not adopted: S35311; refereed by attacks/round53-pg/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
