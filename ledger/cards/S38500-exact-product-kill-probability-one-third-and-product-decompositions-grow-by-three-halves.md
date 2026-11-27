---
id: S38500
aliases: [S38500]
kind: theorem
title: exact product kill probability - a uniform stabilizer bra on m qubits is orthogonal to a fixed stabilizer state with probability (2^m - 1)/(3 2^m); random-bra count for any phi; product decompositions of W_m (x) Psi have |T| >= (3 2^m/(2^(m+1)+1))(1 - 40/m) chi(Psi), factor tending to 3/2
status: proved
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38331, S38332]
assumes: []
concludes: []
related: [S38252, S38334, S38335]
proofs: [attacks/round58-tower-growth/08-referee-03.md]
referees: []
superseded_by:
tags: [stabilizer-state, random, product, W-tower, increment-law, kill]
lean:
statement_sha: 7c8b44a402312f77
---

## Statement

Let $m\ge1$, $\sigma$ a uniformly random stabilizer state on a block $C$ of $m$ qubits (uniform over rays), and $s$ a fixed stabilizer state on $C$. Then $\Pr_\sigma[\langle\sigma|s\rangle=0]=\frac{2^m-1}{3\cdot2^m}$. Consequently, for every vector $\phi\ne0$ on $C$, every vector $\Psi\ne0$ on a disjoint qubit set $R$, and every finite set $T$ of stabilizer states on $C\cup R$ whose span contains $\phi\otimes\Psi$ and each of which is a product across $C|R$,
$$|T|\ \ge\ \frac{3\cdot2^m}{2^{m+1}+1}\,q_\phi\,\chi(\Psi),\qquad q_\phi=\Pr_\sigma[\langle\sigma|\phi\rangle\ne0],$$
and $q_{W_m}\ge1-\frac{40}m$, so product decompositions of $W_m\otimes\Psi$ have $|T|\ge\frac{3\cdot2^m}{2^{m+1}+1}(1-\frac{40}m)\chi(\Psi)$.

## Description

Proof of the probability: by Clifford transitivity take $s=|0^m\rangle$. The stabilizer states with $0$ in their support have a linear support of some dimension $k$ ($\binom mk_2$ choices) and, normalised by $\sigma(0)=1$, $4^k2^{\binom k2}$ phases; the Gaussian binomial theorem $\sum_k\binom mk_22^{\binom k2}z^k=\prod_{i=0}^{m-1}(1+2^iz)$ at $z=4$ counts them as $\prod_{i=2}^{m+1}(2^i+1)$, and the total number of rays is $2^m\prod_{i=1}^m(2^i+1)$, so $\Pr[\langle\sigma|0^m\rangle\ne0]=\frac{2^{m+1}+1}{3\cdot2^m}$. Values $\frac16,\frac14,\frac7{24}$ at $m=1,2,3$ (checked by direct count: 6, 60, 1080 states), limit $\frac13$; [[S38331]](ii) had only $\frac16\le p<0.59$.

Consequence: the proof of [[S38332]] uses $W_m$ only through $\Pr[\langle\sigma|W_m\rangle\ne0]$, so for every $\phi$ and every spanning set $T$, $|T|\ge q_\phi\chi(\Psi)+\sum_t\Pr[\langle\sigma|_Ct=0]$ (generalized random-bra count). For product terms each probability is the value above; solve for $|T|$. $q_{W_m}\ge1-\frac{40}m$ is [[S38331]](iii).

Checks: for $\phi$ a stabilizer state, $q_\phi=\frac{2^{m+1}+1}{3\cdot2^m}$ and the bound is $|T|\ge\chi(\Psi)$, attained (the averaging is lossless). For $\phi=T$ ($m=1$, $q_T=1$) it gives factor $\frac65$ for product-across-the-qubit decompositions, and the generalized count forces every term of a 2-term decomposition of $T^{\otimes2}$, and of a 6-term decomposition of $T^{\otimes6}$ ($\chi(T^{\otimes6})=\chi(T^{\otimes5})=6$), to be non-product across every single qubit (directly: $\langle s^\perp|$ kills a product term $|s\rangle\otimes t'$ and is not orthogonal to $T$). Improves the product constant of [[S38332]]$(a)$ ($\frac65$) and of line 01's [[S38252]] ($\frac76$) to $\frac32-o(1)$; for entangled terms line 01's constant $\frac17 2^{-r}$ remains the better one. Product decompositions of the tower achieve $\frac m2$, so the factor is not claimed sharp.

## Evidence

`attacks/round58-tower-growth/08-referee-03.md` §1.1 (exact count) and §1.2 (generalized count, checks).

## History

- 2026-11-23 created in round 58 by the referee of line 03 (file 08).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
