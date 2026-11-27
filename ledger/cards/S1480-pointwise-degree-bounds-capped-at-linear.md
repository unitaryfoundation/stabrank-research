---
id: S1480
aliases: [S1480]
kind: proposition
title: pointwise approximate-degree bounds are capped at linear - B(r) >= r/2 - C sqrt(r), so S1425 needs the linear relation
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001]
related: [S0340, S1421, S1425, S1423]
proofs: [attacks/round29-depth/44-approx-degree.md]
referees: [attacks/round29-depth/45-referee-44.md]
superseded_by:
tags: [obstruction, approximate-degree, pointwise, barrier, round29]
lean:
statement_sha: 018790962343b47d
---

## Statement

Let $B_\epsilon(r)$ be the least function such that $\deg_\epsilon(f)\le B_\epsilon(r)$ for every $n$ and every $f:\mathbb F_2^n\to\{0,1\}$ of the form $f(x)=\Phi(s_1(x),\dots,s_r(x))$ with $s_i$ stabilizer states and $\Phi$ arbitrary, where $\deg_\epsilon(f)$ is the least degree of a polynomial $p\in\mathbb F_2[x_1,\dots,x_n]$ with $\Pr_x[p(x)\ne f(x)]\le\epsilon$, $x$ uniform on $\mathbb F_2^n$. Then for every fixed $\epsilon\in(0,\frac12)$ there is $C_\epsilon$ with $B_\epsilon(r)\ge r/2-C_\epsilon\sqrt r$ for all $r\ge1$.

## Description

Every $f$ on $n$ bits is a function of the values of the $n$ full-support states $(-1)^{x_k}$, and a random $f$ has $\deg_\epsilon\ge n/2-C_\epsilon\sqrt n$ (counting Reed-Muller codewords against Hamming balls). So any argument that bounds the approximate degree of $f=\sum c_is_i$ using only that $f$ is a function of the term values (as [[S1421]] does; by comparison with its published abstract, the Peleg-Shpilka-Volk approximate-rank argument (Razborov-Smolensky approximation of stabilizer states as quadratics on flats) appears to be of the same type, but that identification is a comparison from the abstract, not a checked statement) gives at best $\deg_\epsilon\lesssim r$: exponent $\beta\ge1$ in [[S1425]], and never more than $\chi(t^{(n)}_{3,0})\ge n$ for the MOD$_3$ target. The analogue of [[S0340]] for the approximate-degree route: the Smolensky half is global and unaffected, but the upper-bound half must use the linear relation $f=\sum_ic_is_i$ with $f\in\{0,1\}$ everywhere (as [[S1481]] and [[S1483]] do).

## Evidence

`attacks/round29-depth/44-approx-degree.md` Proposition 2.1.

## History

- 2026-10-10 created in round 29 by route 44.
- 2026-10-10 refereed Correct after fix by round 29 route 45 (`attacks/round29-depth/45-referee-44.md` section S1480): representation by the $n$ states $(-1)^{x_k}$ and the Reed-Muller/Hamming-ball count re-derived (Hoeffding gives $C_\epsilon=\sqrt{\ln(1/(1-H(\epsilon)))/2}+1$; threshold tabulated by `scripts/r29_45_symdeg.py`). Statement (unbuilt) amended: old "($\deg_\epsilon$ as in [[S1423]])", new: $\deg_\epsilon$ defined inline (S1423 is an open question, not in `uses`). Description: the PSV identification marked as a comparison from the abstract. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
