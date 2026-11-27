---
id: S1422
aliases: [S1422]
kind: proposition
title: "the top-level counting relation of S0346(3) is satisfiable for every 0/1 target with log2 r <= n/2^floor(D/2) + D, and with r <= (n+1)/4 + 1 once 2^floor(D/2) >= n"
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S1349, S4200]
assumes: []
concludes: []
related: [S1346, S1348, S0341, S2301, S2304]
proofs: [attacks/round29-depth/41-mod3-target.md]
referees: [attacks/round29-depth/43-referee-41.md]
superseded_by: 
tags: [obstruction, level-counting, targets, MOD3, round29]
lean:
statement_sha: e6bd171ab1a12869
---

## Statement

Let $m=2^{\lfloor D/2\rfloor}$ and let $r_D(f)$ be the quantity of [[S1349]] for a $0/1$ vector $f$ on $\mathbb F_2^n$ (least $r$ such that $f$ is an $\mathbb F_2$-sum of indicators of intersections of at most $m$ of $4r$ allowed subsets). Then $r_D(f)\le\lceil m\,2^{\lceil n/m\rceil}/4\rceil$ if $m\le n$, and $r_D(f)\le\lceil(n+1)/4\rceil$ if $m\ge n$. In particular $\log_2r_D(t_{3,0})\le n\,2^{-\lfloor D/2\rfloor}+\lfloor D/2\rfloor$, and the answer to the second question of [[S1349]] is no.

## Description

(a) Split the coordinates into $m$ blocks of size $\le\lceil n/m\rceil$; the coordinate flats $\{x_B=a\}$ are allowed sets, and every point indicator is the intersection of $m$ of them, so $f=\sum_{y\in\mathrm{supp}f}\mathbf 1_{\{y\}}$ is of the required form. (b) The flats $\{x_k=1\}$ and the cube: the algebraic normal form of $f$ has degree $\le n\le m$. Consequence: the lower bound $\log_2(4r)\ge c_0\sqrt n\,2^{-\lfloor D/2\rfloor}-O(1)$ of [[S1346]] has the right dependence on $D$ (only $\sqrt n$ versus $n$ in front is open), and, for decompositions with $r\ge\lceil(n+1)/4\rceil$ terms, counting the sets of the top level relation can never certify depth above $2\lceil\log_2n\rceil+1$, for any target. Any poly($D$) improvement must use the vanishing of the lower digits as identities in $x$ (the carry structure), which the relation forgets. The free-input relaxation with unit weights has top digit $g_k(|y|)=\mathrm d_{2k}(|y|)$ of exact degree $\ge2^k=2^{D/2}$ (Lucas; Proved: $2^k=(-i)^k\varpi^{2k}$ with $(-i)^k\equiv1\bmod\varpi$, so $g_k(m+2^k)=1+g_k(m)$ and $g_k$ is not a function of $m\bmod2^k$), but its digit is not the binary digit for $k\ge3$ (computed, `scripts/r29_41_digits.py`), so route 37's threshold heuristic is not literal.

## Evidence

`attacks/round29-depth/41-mod3-target.md` Proposition 2.3, Remark 2.4.

## History

- 2026-10-10 created in round 29 by route 41.
- 2026-10-10 refereed Correct after fix by round 29 route 43 (`attacks/round29-depth/43-referee-41.md` section S1422). Statement (unbuilt) amended: old "$4r_D(f)\le m\,2^{\lceil n/m\rceil}$ if $m\le n$", new "$r_D(f)\le\lceil m\,2^{\lceil n/m\rceil}/4\rceil$ if $m\le n$" (the old form fails at $n=m=1$; the log bound is unaffected). Description: Lucas step proved, "certify" sentence qualified. Status set to refereed.
- 2026-10-30 Round 36: the relation studied here is S4200(3); the upper-bound proof needs no other clause. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
