---
id: S1429
aliases: [S1429]
kind: computation
title: exact chi and e_min of t_(3,j) for n <= 6 (chi(t_(3,0)) = 1,3,3,3, e_min = -,0,2,2, unique optimal decompositions at n = 5,6) and chi(t^7_(3,0)) in [4,7]
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0180, S0371, S0373, S1340, S1347, S4200]
related: [S1350, S1346, S0182, S0721, S0723]
proofs: [attacks/round29-depth/41-mod3-target.md, scripts/r29_41_rank3.py, scripts/r29_41_lift.py, scripts/r29_41_plus1.py]
referees: [attacks/round29-depth/43-referee-41.md]
superseded_by:
tags: [computation, exact, targets, MOD3, round29]
lean:
statement_sha: 6a9cf37d299a2e64
---

## Statement

For $t^{(n)}_{3,j}=\mathbf 1_{\{|x|\equiv j(3)\}}$: $\chi(t^{(n)}_{3,0})=1,3,3,3$ for $n=3,4,5,6$; $t^{(4)}_{3,0}$ has exactly $197$ optimal decompositions (depths $0$ and $2$), $t^{(5)}_{3,0}$ and $t^{(6)}_{3,0}$ exactly one each (depth $2$); hence $e^{\min}(t^{(n)}_{3,0})=0,2,2$ for $n=4,5,6$. Also $\chi(t^{(5)}_{3,1})=\chi(t^{(5)}_{3,2})=3$ ($197$ resp. $1$ optimal decompositions), $4\le\chi(t^{(6)}_{3,1})=\chi(t^{(6)}_{3,2})\le6$, $4\le\chi(t^{(7)}_{3,0})\le7$, and every $4$-term decomposition of $t^{(7)}_{3,0}$ or $t^{(6)}_{3,1}$ (if one exists) has no term contained in a coordinate hyperplane $\{x_k=c\}$.

## Description

$\chi=3$ at $n=4,5,6$ and $\chi\ge3$ are proved by hand from the rank-2 classification [[S0180]] (support sizes $5,11,22$ admit none of its three shapes; Chevalley-Warning for quadric level sets); depth $\ge2$ at $n=5,6$ from S0346(1) (valid for every integral target) and $\rho_2=4$ ([[S1347]]). The lists are computed: all $\le3$-term decompositions of $t^{(4)}_{3,0}$ by an exact double-quotient enumeration, then the slice lemma [[S0373]](4) lifts complete lists while the rank stays $3$ (both slices cross-checked where both have rank $3$); an empty lift proves $\chi\ge4$. The $4$-term shape statement: one slice of rank $\ge4$ forces every term to meet it, and the shapes with three terms on the rank-$3$ slice plus one pure term were searched exhaustively with an exact stabilizer test (none). Upper bounds at $n=6,7$ are explicit: $t^{(7)}_{3,0}=\mathbf 1_{\{|x|\equiv3(4)\}}+X^{\otimes7}(W_7-|0^7\rangle+|1^7\rangle)$ and $t^{(6)}_{3,1}=\mathbf 1_{\{|x|\equiv0(4)\}}+W_6-|0^6\rangle$, where each mod-4 class has rank $\le2$ by the sieve identity $\mathbf 1_{\{|x|\equiv a(4)\}}=\frac12(\mathbf 1_P\pm(-1)^{e_2}\mathbf 1_P)$, $P$ the parity class of $a$, sign $+$ for $a\equiv0,1$ and $-$ for $a\equiv2,3$ (the case $a=1$ is [[S0182]]; $X^{\otimes7}$ maps class $1$ to class $2$, not $3$), and $W_n-|0\rangle$ is a sum of $\lfloor n/2\rfloor+1$ stabilizer pieces (pairs $\mathbf 1_{\{e_{2i-1},e_{2i}\}}$, a single $\mathbf 1_{\{e_k\}}$ if needed, and $\mathbf 1_{\{e_n\}}-\mathbf 1_{\{0\}}$) as in route 41 Computation 4.3(b). The unique optimal decompositions at $n=5,6$ are $\mathbf 1_{\Lambda_0}$ (resp. $\mathbf 1_{\{0,\mathbf 1\}}$) plus the depth-2 sieve pair of $D^5_3$ (resp. $D^6_3$); their top carries have shadow degree $3$. Answers [[S1350]] for $n\le6$: optimal decompositions of $t_{3,0}$ sit at depth $2$, like the sieve and the exact Dicke cells; small $n$ cannot test S1346, whose regime needs $c_0\sqrt n\gg1$.

## Evidence

`attacks/round29-depth/41-mod3-target.md` Prop 4.1, Computations 4.2-4.4, Section 5 (box logs `~/stabrank-research/logs/r29_41_rank3_n4_mod0_c*.log`, `r29_41_lift.log`, `r29_41_plus1_*.log`).

## History

- 2026-10-10 created in round 29 by route 41.
- 2026-10-10 refereed Correct after fix by round 29 route 43 (`attacks/round29-depth/43-referee-41.md` section S1429): hand proofs of $\chi=1,3,3,3$ and the depth claims re-derived; route 41's `r29_41_rank3.py 4 mod 0` and `r29_41_lift.py 8` re-run on the box (same output); an independent enumerator (`scripts/r29_43_enum.py`: states by Clifford closure, orthogonal-projection quotient, exact re-solve) finds the same 197 decompositions of $t^{(4)}_{3,0}$ (identical set, coefficients and depths; 115 of depth 0, 82 of depth 2) and of $t^{(4)}_{3,1}$, and an independent lift (`scripts/r29_43_lift.py`) reproduces every count up to $n=7$ and checks the two upper-bound identities; the three shape searches `r29_41_plus1.py` re-run (none found). Description: the sieve citation corrected (S0182 moved to `related`). Status set to refereed.
- 2026-10-30 Round 36: uses S0346(1) on $t_{3,0}$ with $r\le3$; S4200(1) seals it for every 0/1 vector. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
