---
id: S1423
aliases: [S1423]
kind: question
title: approximate-degree law - is log2(4 chi(f)) >= c deg_eps0(f) for every 0/1 vector f
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001]
related: [S1421, S1346, S1424, S1425, S1427]
proofs: []
referees: [attacks/round29-depth/43-referee-41.md]
superseded_by:
tags: [question, approximate-degree, targets, MOD3, round29]
lean:
statement_sha: eedb0804b4241e5c
---

## Statement

For $f:\mathbb F_2^n\to\{0,1\}$ let $\deg_\epsilon(f)$ be the least degree of a polynomial $p\in\mathbb F_2[x_1,\dots,x_n]$ with $\Pr_x[p(x)\ne f(x)]\le\epsilon$, $x$ uniform on $\mathbb F_2^n$. Fix once and for all constants $0<\epsilon_0<1/2$ and $c_0>0$ such that $\deg_{\epsilon_0}(\mathbf 1_{\{|x|\equiv0\ (3)\}})\ge c_0\sqrt n$ for all large $n$ (they exist by Smolensky's theorem). Is there $c>0$ such that $\log_2(4\chi(f))\ge c\deg_{\epsilon_0}(f)$ for every $n$ and every $f:\mathbb F_2^n\to\{0,1\}$, with $\chi$ the exact stabilizer rank over $\mathbb C$?

## Description

The depth-free principle behind the MOD$_3$ lever: stabilizer rank controls approximate $\mathbb F_2$-degree logarithmically. Known: $\deg_\epsilon(f)\le\chi(f)(\log_2(\chi/\epsilon)+4)$ ([[S1421]]), and at depth $D$ the Sketch [[S1346]] gives $\deg_{\epsilon_0}\le2^{\lfloor D/2\rfloor+1}\log_2(4r)$; the law is that bound with no depth factor. It is equivalent to the depth law $(\mathrm L_0)$ of [[S1427]]. A yes answer gives $\chi(T^{\otimes m})\ge2^{c'\sqrt m}$ ([[S1424]]), far beyond the goal, so it is expected to be hard; a counterexample is a $0/1$ family with $\chi(f)=2^{o(\deg_{\epsilon_0}f)}$. Checked classes (route 41 Section 3): flats, rank-2 $0/1$ vectors (symmetric differences of flats and quadric level sets, degree $\le3$, [[S0180]]), sparse layers, tensor products; no counterexample known.

## Evidence

`attacks/round29-depth/41-mod3-target.md` Section 3, Proposition 3.1 (iii), (iv).

## History

- 2026-10-10 created in round 29 by route 41.
- 2026-10-10 checked by round 29 route 43 (`attacks/round29-depth/43-referee-41.md` section Questions): well posed after fix; equivalence with $(\mathrm L_0)$ of S1427 re-derived (an optimal decomposition has $\mathbb Q(i)^\times$ coefficients). Statement (unbuilt) amended: old "Let $\epsilon_0>0$ be the constant of Smolensky's theorem for MOD$_3$ ($\deg_{\epsilon_0}(\mathbf 1_{\{|x|\equiv0(3)\}})\ge c_0\sqrt n$, where $\deg_\epsilon(f)$ is the least degree of an $\mathbb F_2$-polynomial disagreeing with $f$ on at most an $\epsilon$ fraction of $\mathbb F_2^n$). Is there ... every $f:\mathbb F_2^n\to\{0,1\}$?", new: $\deg_\epsilon$ defined first, a fixed pair $(\epsilon_0,c_0)$ with $0<\epsilon_0<1/2$ given by Smolensky's theorem (the constant is not unique, and the law depends on it), $\chi$ over $\mathbb C$. Question, status stays `stated`.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
