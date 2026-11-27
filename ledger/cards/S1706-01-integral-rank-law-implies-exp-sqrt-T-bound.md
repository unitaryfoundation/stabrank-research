---
id: S1706
aliases: [S1706]
kind: theorem
title: the 0/1 case of the depth-0 law S0832 implies chi(T^m) >= 2^(c sqrt m)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0302, S0820, S1420, S1705]
assumes: [S0832]
concludes: [S0023]
related: [S0833, S0831, S0834, S0990, S0991, S1423, S1424, S1346]
proofs: [attacks/round30-structure/05-approx-degree-linear.md, "literature: Smolensky STOC 1987 - there are eps0 < 1/2, c0 > 0 with every F2 polynomial of degree < c0 sqrt(n) disagreeing with MOD_3 on more than an eps0 fraction (the fixed pair of S1423)"]
referees: [attacks/round30-structure/11-referee-05.md, attacks/round37-referee/referee-R26.md]
superseded_by:
tags: [reduction, integral-rank, approximate-degree, MOD3, round30]
statement_sha: db97055ffc981a92
---

## Statement

If there is $C\ge1$ with $\chi_R(f)\le(n\chi(f))^C$ for every $n$ and every $f:\mathbb F_2^n\to\{0,1\}$ (the $0/1$ case of [[S0832]]), then there is $c>0$ with $\chi(T^{\otimes m})\ge2^{c\sqrt m}$ for all large $m$; in particular [[S0023]] holds.

## Description

Smolensky (quoted, the fixed pair $(\epsilon_0,c_0)$ of S1423): $c_0\sqrt n\le\deg_{\epsilon_0}(t^{(n)}_{3,0})$; [[S1705]]: $\deg_{\epsilon_0}\le\lceil\log_2(\chi_R/\epsilon_0)\rceil\le C\log_2(n\chi(t_{3,0}))+\log_2(1/\epsilon_0)+1$. Hence $\chi(t^{(n)}_{3,0})\ge2^{(c_0\sqrt n-O(1))/C}/n$, and [[S1420]] (upper half, $\chi(T^{\otimes8(n+2)})\ge\chi(t^{(n)}_{3,0})$) with monotonicity in $m$ (projection monotonicity, [[S0302]] Note 0) gives the claim, with any $c<c_0/(\sqrt8\,C)$. Only the MOD$_3$ targets are used: the proof needs just $\chi_R(t^{(n)}_{3,0})\le2^{o(\sqrt n)}\chi(t^{(n)}_{3,0})^C$. Compare [[S0833]] (S0832 implies the log enlargement law, hence superpolynomial bounds through the layer): this route gives $2^{c\sqrt m}$ directly. Caveat: the sieve towers, tensor powers of the $0/1$ sieve target, are themselves $0/1$, so the negative evidence on S0832 ([[S0834]], [[S0990]], [[S0991]]: multiplicative integral rank there would refute S0832) bears on the $0/1$ case as well; the MOD$_3$-only hypothesis is untouched by it.

## Evidence

`attacks/round30-structure/05-approx-degree-linear.md` Section 1.4, Corollary 1.6.

## History

- 2026-10-10 created in round 30 by route 05.
- 2026-10-10 refereed Correct after fixes by round 30 route 11 (`attacks/round30-structure/11-referee-05.md` Section 6): the inequality chain from Smolensky (quoted, not re-derived) through [[S1705]], the hypothesis and [[S1420]] re-derived; S0832 implies the $0/1$ hypothesis. `uses`: S0303 (not used) replaced by S0302 (monotonicity in $m$). Literature-dependent on Smolensky, so status stays `proved` with the `literature:` entry.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R26.md`): Correct. Smolensky, S1705 and S1420 plus projection monotonicity give $2^{c\sqrt m}$ for any $c<c_0/(\sqrt8C)$. Each cited card says what is claimed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
