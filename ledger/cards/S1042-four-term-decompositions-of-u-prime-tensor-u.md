---
id: S1042
aliases: [S1042]
kind: computation
title: complete lists - 589 orbits (77876) of 4-dim stabilizer spans containing u' tensor u' (168 orbits with a full 4-term decomposition), and the 11208 four-term decompositions of u' tensor u
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0373, S0580, S0583, S1044]
assumes: []
concludes: []
related: [S0588, S1040, S0589]
proofs: [attacks/round29-depth/22-A01-four.md, scripts/r29_22_u4.c, scripts/r29_22_base.py]
referees: [attacks/round29-depth/49-referee-22.md]
superseded_by:
tags: [exact, computation, enumeration, slice-and-lift, 0/1-target, round29]
lean:
statement_sha: c2d9f748109ac55c
---

## Statement

Let $a=u'\otimes u'=\mathbf 1_{\{x_0x_1=0=x_2x_3\}}$ on 4 qubits and $H$ its monomial symmetry group ($AGL(4,2)$-stabiliser of the support, order 72, times the four diagonal phases $(-1)^{c_1x_0x_1+c_2x_2x_3}$; $|H|=288$). The 4-dimensional stabilizer-spanned subspaces $U\ni a$ of $\mathbb Q(i)^{16}$ form exactly $589$ $H$-orbits, $77876$ spaces. Exactly $168$ of these orbits ($11414$ spaces) contain a decomposition of $a$ with four independent rays and nonzero coefficients, $16080$ such decompositions in all; the other $421$ orbits ($66462$ spaces) are $W\oplus\langle s\rangle$ with $W$ one of the two 3-spans of [[S0583]] and $|\Sigma(U)|=4$. The 4-term stabilizer decompositions of $u'\otimes u$ ($u=\mathbf 1_{\{|y|\le1\}}$ on 3 qubits; 5 qubits) number exactly $11208$: $114$ restrict on $\{y_1=0\}$ to an optimal decomposition of $a$ plus a piece supported on $\{y_1=1\}$, none to four pieces in a rigid 3-span of $a$, and $11094$ to four independent pieces.

## Description

The bottleneck of [[S0588]] (round 28 route 03 §4). By [[S0373]] (1),(2) every 4-term decomposition of $u'\otimes u=[a\,|\,u'\otimes\delta_{00}]$ has pieces $(u_j\,|\,v_j)$ with $v_j\in\{0\}\cup\mu_4P_ju_j$ when $u_j\ne0$; at least three $u_j$ are nonzero ($\chi(a)=3$, [[S0583]]), giving the three cases. The spans $U$ were enumerated in C over $s_1$ (309 orbit representatives of the rays meeting $\mathrm{supp}\,a$) and all $s_2$, grouping the 36720 rays by their image mod $\mathrm{span}(a,s_1,s_2)$ modulo $p=65537$; by the rank lemma [[S1044]] every test is exact, so the 36612 distinct candidate sets are exact $\Sigma(U)$ (re-verified over $\mathbb Z[i]$ for every orbit representative). The enumeration finds every 4-dim stabilizer-spanned $U\ni a$: if $a$ has a zero coefficient in some stabilizer basis of $U$ then $U$ contains a 3-span $W$ of [[S0583]] and is found from $s_1\in W$; otherwise from a full decomposition. Statement corrected by the referee (round 29 route 49): the original text attributed the full-decomposition property to all 589 orbits; only 168 have it (independent re-run, `attacks/round29-depth/49-referee-22.md`). Checks: all 90 product decompositions occur; the list is closed under all transpositions of the qubits of each factor (including the sliced one) and under the phases $(-1)^{x_0x_1},(-1)^{y_iy_j}$. The list is the input of [[S1040]] and of the 5-qubit family computation of route 22 §6.

## Evidence

- `attacks/round29-depth/22-A01-four.md` §2, §3.1, §3.1b; box logs `logs/r29_22_u4_{0..21}.log` (all `deg 0 zdeg 0`), `logs/r29_22_base_full.log`, `logs/r29_22_check_base.log`.

## History

- 2026-10-10 created in round 29 by route 22.
- 2026-10-10 refereed Correct by round 29 route 49 (`attacks/round29-depth/49-referee-22.md`).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
