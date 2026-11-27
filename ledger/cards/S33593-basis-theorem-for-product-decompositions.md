---
id: S33593
aliases: [S33593]
kind: theorem
title: basis theorem - in a product decomposition of W_a (x) W_b, for every basis of the distinct L-factors, |T| >= ceil(b/2) + (1 - 1/ceil(a/2)) times the number of terms whose L-factor lies in the basis
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0317, S33592]
related: [S33375, S33373, S33440, S32894, S0339, S0319, S33090]
proofs: [attacks/round52-first-rungs/32-two-sided-products.md]
referees: [attacks/round52-first-rungs/37-referee-32.md]
superseded_by:
tags: [W-state, lower-bound, product-class, two-sided]
lean:
statement_sha: ea1c25086f9aa263
---

## Statement

Let $T=\{c_ju_j\otimes v_j\}$ be a decomposition of $W_a\otimes W_b$ with stabilizer states $u_j$ on $L$ ($a$ qubits) and $v_j$ on $R$ ($b$ qubits), $Z_Rv_j=-v_j$. Let $\Lambda$ be the set of distinct $u_j$ up to scalars, $m(\lambda)=\#\{j:u_j\propto\lambda\}$, and $\Lambda'\subseteq\Lambda$ a basis of $\operatorname{span}\Lambda$, $m(\Lambda')=\sum_{\lambda\in\Lambda'}m(\lambda)$, $s=|T|-m(\Lambda')$. With $A=\lceil a/2\rceil$, $B=\lceil b/2\rceil$:
$$m(\Lambda')\ \ge\ A\,(B-s),\qquad\text{equivalently}\qquad|T|\ \ge\ B+\Bigl(1-\frac1A\Bigr)m(\Lambda').$$
More generally, if the $v_j$ of the $s$ terms outside $\Lambda'$ can be annihilated by a composition of $s^*$ maps of [[S33592]], then $|T|\ge s+A(B-s^*)$. The same holds with $L$ and $R$ exchanged (for $Z_L$-odd $u_j$).

## Description

Line 32, Theorem 4 and Corollary 5. Two-sided: the $L$-side enters by linear algebra (expand the non-basis factors in the basis; the independent basis factors then carry rows $\alpha_kW_b$ plus combinations of the non-basis rows, with at least $A$ nonzero $\alpha_k$ by [[S0030]]), the $R$-side by peels that kill the non-basis rows while lowering $\chi(W_b)$ by one per killed state. It uses no bras, so it is not subject to the caps [[S33373]], [[S33440]].

Consequences: linearly independent $L$-factors force $|T|\ge AB$; a basis leaving $s\le(1-c)B$ terms outside forces $|T|\ge c\,AB$; so a decomposition with $|T|<c\,AB$ leaves more than $\frac{(1-c)AB}{A-1}$ terms outside every $L$-basis, and more than $(1-c)A$ outside every $R$-basis. Exact on the pair products, on $\psi_{3,3}$ ($3\ge2+\frac12\cdot2$), on the $\psi_{9,9}$ block of [[S0319]] ($m(\Lambda')=19$, bound $20.2$, size $21$) and on the five-term product decomposition of $\psi_{3,5}$; $173.7$ against $183$ for the $\psi_{27,27}$ block. At $a=3$ with three factors spanning two dimensions it gives $|T|\ge2B-\min m$, the bound of [[S32894]] for all such decompositions. It does not reach decompositions with many light, dependent factors on both sides (the shape of the fake in [[S33440]] (2)); see [[S33595]], [[S33596]].

## Evidence

`attacks/round52-first-rungs/32-two-sided-products.md`, Section 1.3 (Theorem 4, Corollary 5, tightness checks), Section 1.4.

## History

- 2026-11-22 created in round 52 (wave 3) by line 32.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/37-referee-32.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
