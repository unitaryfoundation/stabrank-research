---
id: S1705
aliases: [S1705]
kind: lemma
title: integral decompositions need no coefficient bound - deg_eps(f) <= ceil(log2(rho_2(f)/eps)) <= ceil(log2(chi_R(f)/eps)) for 0/1 f
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0820]
related: [S0821, S0832, S1483, S1700, S1706]
proofs: [attacks/round30-structure/05-approx-degree-linear.md]
referees: [attacks/round30-structure/11-referee-05.md, attacks/round36-referee/referee-N98.md]
superseded_by:
tags: [approximate-degree, integral-rank, relaxed, round30]
statement_sha: 5712cee8bcccb040
---

## Statement

For every $f:\mathbb F_2^n\to\{0,1\}$ and $\epsilon\in(0,\frac12)$, with $\rho_2$ and $\chi_R$ as in [[S0820]] and $\deg_\epsilon(f)$ the least degree of $p\in\mathbb F_2[x_1,\dots,x_n]$ with $\Pr_x[p(x)\ne f(x)]\le\epsilon$ ($x$ uniform): $\deg_\epsilon(f)\le\lceil\log_2(\rho_2(f)/\epsilon)\rceil\le\lceil\log_2(\chi_R(f)/\epsilon)\rceil$.

## Description

If $f=\sum_{i\le K}r_is_i$ with $r_i\in R$ and unit-entry states $s_i$ on flats $A_i$, reduction modulo $\varpi$ gives $f=\sum_{i:\,r_i\notin\varpi R}\mathbf 1_{A_i}$ over $\mathbb F_2$ (entries of $s_i$ are $\equiv1$, $f$ is $0/1$), so $\rho_2(f)\le\chi_R(f)$ ([[S0821]](ii)). For a sum of $K'$ flats over $\mathbb F_2$, drop those of codimension $>s=\lceil\log_2(K'/\epsilon)\rceil$ (measure $<\epsilon$ in total); the rest has exact degree $\le s$. Route 44 Section 1.1(b) stated this as "ADL along every integral decomposition"; it was not carded. The point for coefficient control: after enlargement (depth $0$) the coefficients are $R$-integral, have no archimedean size, and none is needed; the degree is logarithmic in the number of pieces. Consequence for the depth-$0$ enlargement law: [[S1706]].

## Evidence

`attacks/round30-structure/05-approx-degree-linear.md` Section 1.4, Lemma 1.5; `attacks/round29-depth/44-approx-degree.md` Section 1.1(b).

## History

- 2026-10-10 created in round 30 by route 05.
- 2026-10-10 refereed Correct by round 30 route 11 (`attacks/round30-structure/11-referee-05.md` Section 6): reduction modulo $\varpi$ ($\mu_4\equiv1$), the dropped-flat measure $\le K'2^{-s-1}\le\epsilon/2$ and the exact degree of the kept part re-derived ($f=0$ trivial). Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N98.md`): Minor. Reduction mod $\varpi$ and truncation check; dropped measure $\le\epsilon/2$. Only slip: $f=0$ gives $\rho_2=\chi_R=0$ and $\log_20$; with $\deg0=-\infty$ that case is trivial. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
