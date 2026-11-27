---
id: S1961
aliases: [S1961]
kind: theorem
title: tensor gain - chi(u (x) v) >= chi(u) + 1 whenever the support of v is not an affine flat; tensor products gain one per non-flat factor
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0373, S0316, S0401, S4223]
related: [S0317, S0134, S0581, S0005, S1962, S1963, S1964]
proofs: [attacks/round30-structure/18-block-composition.md]
referees: [attacks/round36-referee/referee-N109.md]
superseded_by:
tags: [tensor, lower-bound, structure, composition, round30]
statement_sha: dac1b5ead9914fd9
---

## Statement

Let $u\ne0$ be any vector on $n_1$ qubits and $v$ any vector on $n_2$ qubits whose support is not an affine flat of $\mathbb F_2^{n_2}$. Then $\chi(u\otimes v)\ge\chi(u)+1$. Consequently, for nonzero $u_1,\dots,u_k$ and $i_0$ with $\chi(u_{i_0})$ maximal, $\chi(u_1\otimes\cdots\otimes u_k)\ge\chi(u_{i_0})+\#\{j\ne i_0:\mathrm{supp}\,u_j\text{ is not a flat}\}$; in particular $\chi(g^{\otimes k})\ge\chi(g)+k-1$ for every $0/1$ vector $g$ that is not a flat indicator.

## Description

Proof (route 18, Theorem 4.2). Let $r=\chi(u)$ and suppose $u\otimes v=\sum_{j\le r}c_js_j$. Pick $a,b,c\in\mathrm{supp}\,v$ with $d=a+b+c\notin\mathrm{supp}\,v$ (a set is a flat iff it is closed under $x+y+z$). The slice at $y\in\{a,b,c\}$ is $v(y)u$, of rank $r$, so no $(s_j)_y$ vanishes ([[S0373]](1)). The support of $s_j$ is a flat, its projection to the second factor is a flat containing $a,b,c$, hence $d$: $(s_j)_d\ne0$. Restricted to the affine line $\{c,d\}$ the target is $v(c)|0\rangle\otimes u$, of rank $r$, and the $r$ restricted terms are nonzero stabilizer states, so they form an optimal decomposition of a vector supported in the flat $\{z=0\}$; by [[S0401]] (from [[S0316]], [[S0400]]) every term lies in that flat, contradicting $(s_j)_d\ne0$. The product statement is induction (stabilizer factors do not lower the rank).
Sharp: $\chi(u'\otimes u')=3$ for $u'=\mathbf 1_{\{x_0x_1=0\}}$ ([[S0589]] class list). The hypothesis cannot be dropped: $\chi(T\otimes T)=2=\chi(T)$ ([[S0005]]), $T$ of full support. It is not Clifford invariant, which can help: $\mathrm{maj}_3$ (non-flat support) is Clifford-equivalent to the $CCZ$ state, so $\chi(CCZ^{\otimes k})\ge k+1$. Compare [[S0317]] (additive in both ranks, W-like vectors only) and [[S0134]] (multiplicativity for the sieve vector, open beyond $m=2$, [[S0581]]). Used for block compositions in [[S1964]].

## Evidence

`attacks/round30-structure/18-block-composition.md` Theorem 4.2, Corollary 4.4. Consistent with every exact value of route 18's table ([[S1965]]) and with S0589's 4-qubit list ($u'\otimes u'$).

## History

- 2026-10-10 created in round 30 by route 18.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N109.md`): Minor. Theorem 4.2 re-derived. Product step wrongly says flat factors are stabilizer states; any nonzero factor keeps rank by slicing. Repaired in one line. |
- 2026-10-31 Edge S0400 re-pointed to S4223: only the eigenvector clause is used, through S0401; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
