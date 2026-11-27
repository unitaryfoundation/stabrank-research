---
id: S38723
aliases: [S38723]
kind: question
title: Q BK*-dim at j = 1 - does some optimal decomposition of W_m (x) W_m lose a fixed fraction of its span dimension under a stabilizer-preserving map whose image has rank >= ceil(m/2)? a negative answer refutes BK* although TG-prime holds at j = 1
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0030]
assumes: []
concludes: []
related: [S38501, S38721, S38720, S38724, S0336, S0337, S0338, S0339, S0321, S0325, S37385]
proofs: []
referees: []
superseded_by:
tags: [W-tower, second-layer, BK-star, collapse, open]
lean:
statement_sha: 274706dd16ae6573
---

## Statement

Are there $\delta'>0$ and $m_0$ such that for every $m\ge m_0$ there exist a set $T$ of $\chi(W_m\otimes W_m)$ stabilizer states on $2m$ qubits with $W_m\otimes W_m\in\mathrm{span}\,T$ and a linear map $F$, from vectors on the $2m$ qubits to vectors on some qubit set, sending every stabilizer state to a stabilizer state or to $0$, with $\chi(F(W_m\otimes W_m))\ge\lceil m/2\rceil$ and $\dim\mathrm{span}\{Ft:t\in T\}\le(1-\delta')|T|$?

## Description

Why it matters: by [[S38721]](iii),(iv), BK$^*$ ([[S38501]]), even in its dimension form, implies a positive answer. TG$'$ at $j=1$ is a theorem ($\chi(W_m^{\otimes2})\ge m^{6/5-o(1)}$, [[S37385]]). So a negative answer for infinitely many $m$ refutes BK$^*$ while TG$'$ holds, and it is the smallest such instance. A positive answer gives nothing towards the goal.

Known (`attacks/round59-bk-star/04-calibration-adversary.md` §1.2(b)):
- Exact cells. At $m=3$ both optimal decompositions ([[S0321]]) are $\frac12(U\otimes U+V\otimes V)-\eta\otimes\eta$ and $\frac12(U\otimes V+V\otimes U)+\eta\otimes\eta$, with $U=\mathbf 1_{O_3}$, $V=(-1)^{x_1x_2}\mathbf 1_{O_3}$, $\eta=|111\rangle$. $\langle e_1|$ on one block kills $\eta\otimes\eta$, image $W_3$: fraction $\frac13$. At $m=4$ every optimal decomposition ([[S0325]]) has a Pauli projection with drop $2=\frac K2$ ([[S0336]] data), image of rank $2=\chi(W_4)$.
- Sufficient conditions (each PROVED to imply a positive answer at that $m$):
  - (a) some optimal decomposition has $\ge cK$ terms of Schmidt rank $\le2^{r_0}$ across the blocks (RB, [[S38332]]: $\delta'=\frac c{12}2^{-r_0}-\frac{40}m$; products give $\frac c3-\frac{41}m$);
  - (b) one of the known product-type decompositions is optimal ([[S38724]]);
  - (c) $\chi(W_m^{\otimes2})\le m^{6/5}2^{O(\sqrt{\log m})}$, i.e. [[S37385]] is tight ([[S38720]]);
  - (d) compression: $\chi(\mathbf 1_A*\mathbf 1_A)\ge\lceil m/2\rceil$ for one $m$-element $A\subseteq\mathbb F_2^k$ with $2^k\le(1-\delta')\chi(W_m^{\otimes2})$. The map $|x,y\rangle\mapsto|Lx+Ly\rangle$ with $Le_i=a_i$ is a CNOT circuit followed by $\langle+|$ contractions, and its output space has dimension $2^k$. This needs a rank bound of order $2^{k/2}$ for an explicit integer-valued function, which nothing in the program provides.
- Against: if $\chi(W_m^{\otimes2})\ge cm^2$ ([[S0338]], [[S0339]]), the descent certifies only $2^{O(\sqrt{\log m})}$ kills. A negative answer forces almost every term of every optimal decomposition to be entangled across the blocks at a level $\to\infty$ (RB), and none of the known decompositions to be optimal.

Restatement checks: (1) not TG$'$ at $j=1$ (that is S37385); (2) not vacuous ($T$ and $F=\langle e_1|$ exist; the question is the size of the collapse); (3) weaker than the ray form, so a negative answer refutes both forms; (4) [[S0336]]'s $c$-separability gives only a drop of $cm$ per projection, $o(K)$ when $K\approx m^2$, so it does not decide this question.

## Evidence

`attacks/round59-bk-star/04-calibration-adversary.md` §1.2(b), §1.3.

## History

- 2026-11-23 created in round 59 by line 04 (calibration and adversary).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
