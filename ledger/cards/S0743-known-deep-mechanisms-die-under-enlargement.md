---
id: S0743
aliases: [S0743]
kind: proposition
title: known deep mechanisms die under polynomial enlargement - towers depth 0 at 2^n, sign-chain targets depth <= 2 at dimension M^2/2, A_01 records depth 0 at dimension 4 and 6
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0101, S0741, S0562, S0125, S0940, S0583, S1860]
related: [S0380, S0381, S0124, S0560, S0561, S0584, S0588, S0055, S0746, S0546]
proofs: [attacks/round29-depth/07-target-lever.md]
referees: [attacks/round29-depth/10-referee-07.md, attacks/round36-referee/referee-N56.md]
superseded_by:
tags: [exchange, relaxed, sign-chain, tower, 0/1-target]
statement_sha: 9c97fba9e677e861
---

## Statement

With $e^{(K)}$ as in [[S0741]]:
1. (Perturbations and sums.) If $t-t_0\in L_S(V_0)$ then $e^{(K+\dim V_0)}(t)\le e^{(K)}(t_0)$. If $t=\sum_jr_jt_j$ with $r_j\in R$ and $e^{(K_j)}(t_j)\le e$, then $e^{(\sum K_j)}(t)\le e$. Also $e^{(KK')}(a\otimes b)\le e^{(K)}(a)+e^{(K')}(b)$.
2. (Few qubits.) For every stabilizer-spanned $V$ on $n$ qubits, $L_V\subseteq R^{2^n}=L_S(\mathbb Q(i)^{2^n})$. Hence every $t\in L_V$ has $e^{(2^n)}(t)=0$. For the towers $V_2^{\otimes m}$ ($M=2^m$, $5m$ qubits) and $V_4^{\otimes m}$ ($M=4^m$, $4m$ qubits), every vector of $L_V$ has relaxed depth $0$ at dimension $M^5$, resp. $M^2$.
3. (Sign chains.) For a sign chain with $M$ pieces and any number of levels ([[S0562]]), the target $t=\pm\epsilon_L\mathbf 1_{Z_L\times L}$ satisfies $2t\in L_S(V')$ for a stabilizer span $V'$ with $\dim V'\le M^2/2$. So $e^{(M^2/2)}(t)\le2$, and every $t'\in t+L_S(V)$ has $e^{(M+M^2/2)}(t')\le2$.
4. ($A_{01}$ records.) $u'\otimes u'=\mathbf 1-\mathbf 1_{\{x_0=x_1=1\}}-\mathbf 1_{\{x_2=x_3=1\}}+\delta_{1111}$, so $e^{(4)}(u'\otimes u')=0$ while $e^{\min}=e^{(3)}=2$. And $\mathbf 1_{\{|x|\le2\}}=\mathbf 1-\sum_{|x|\ge3}\delta_x$ on $4$ qubits, so $e^{(6)}=0$ while $e^{\min}=2$.

## Description

Route 07 of round 29, Lemma 0.4, Prop 0.5, Prop 6.1. Item 3: the two top partitions $G_L=\bigsqcup_aT^L_a=\bigsqcup_j(F^{L-1}_j+c_j)$ of [[S0562]] have flat cells $C$, at most $|T^L|\,|F^{L-1}|\le M^2/4$ of them. On each cell $\epsilon_L\equiv e_j$, and $\epsilon_L\mathbf 1_{Z_L\cap C}=\frac12(e_j\mathbf 1_{C\times L}+(-1)^{q^L_a}\mathbf 1_{C\times L})$. Item 1 is the relaxed analogue of [[S0380]]/[[S0381]]: generic perturbations add only $\dim V_0$ to the dimension, so the relaxed worst case at rank $M$ is the relaxed depth of lattice vectors of $M$-dimensional spans. The mechanism of S0381 transfers unchanged (minimality still adds nothing). What changes is the quantity, which is no longer $A(M)$. Whether it is small is [[S0746]].

Consequence: suppose sign chains do gain depth $2$ per level (routes 02 and 03). Through their targets, that would not refute [[S0745]] or [[S0746]], since item 3 covers the chain's target and its $L_S(V)$-perturbations. It would refute S0746 only if some other vector of a chain's $L_V$ stayed deep after polynomial enlargement, and that is open. The tensor towers, the deep chain [[S0055]] (which represents a single flat) and the $0/1$ records of rank $2$ and $3$ are shallow after polynomial enlargement. For sign chains this is shown for the targets only. The layer is provably not shallow: [[S0740]].

## Evidence

`attacks/round29-depth/07-target-lever.md` §0 Lemma 0.4, Proposition 0.5; §6 Proposition 6.1.

## History

- 2026-10-10 created in round 29 route 07.
- 2026-10-10 refereed by round 29 route 10 (fixes applied before first build): `uses` now include the data cards S0125, S0546, S0583, S0589 (S0380 moved to related); Description restricted to chain targets (full $L_V$ open).
- 2026-10-14 uses updated from S0589 to its replacement [[S1860]].
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N56.md`): Minor. Items 1 to 4 all check. Item 3's proof needs $F^{L-1}$, undefined at $L=0$; repaired with cells $T^0_a$ and $V'=V$, $\dim\le M\le M^2/2$. The sealed $KK'$ form is the route's $K^2$ proof verbatim. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
