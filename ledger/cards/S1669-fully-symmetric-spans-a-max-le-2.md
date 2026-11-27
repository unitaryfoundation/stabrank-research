---
id: S1669
aliases: [S1669]
kind: computation
title: every stabilizer span of fully symmetric functions has a_max <= 2 (511 spans, n >= 5); symmetric negative pieces force e_min <= 2
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0101, S0620, S1663, S1664, S1667, S4180]
related: [S1668, S0727, S1160, S0110]
proofs: [attacks/round30-structure/03-symmetry-classes.md, scripts/r30_03_sym.py]
referees: [attacks/round30-structure/12-referee-03.md]
superseded_by:
tags: [Dicke, symmetry, exact, 2-adic, computation]
statement_sha: fae02d1b3a0c37a0
---

## Statement

For every $n\ge5$ and every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ consisting of $S_n$-invariant functions, $a_{\max}(V)\le2$, with equality for $\mathrm{span}(\mathbf 1,(-1)^{\sigma_2})$. There are exactly $511$ such spans for each $n\ge5$. Consequently, if $k\ge2$ and every negative piece of an exact decomposition of $\mathbf 1_{\Lambda_k}$ is a symmetric stabilizer state, then $e^{\min}(V,\mathbf 1_{\Lambda_k})\le2$ and $N\le M\cdot D_k(a_N-1+\lceil5k/2\rceil)$.

## Description

By [[S1664]](a) the stabilizer states of such a $V$ are among the 18 symmetric rays, so $V$ is the closed span of a subset of them. Their value tables on the six reduced atoms ($w=0$, $w=n$ and the four interior residues of $w$ mod $4$; repeated atoms change neither $L_V$ nor $L_S$) depend only on $n\bmod4$ once $n\ge5$, so four values of $n$ cover all $n\ge5$. The $(\dim,a_{\max})$ histogram is $\{(1,0):18,(2,0):93,(2,1):8,(2,2):10,(3,0):132,(3,1):48,(3,2):72,(4,0):20,(4,1):8,(4,2):83,(5,2):18,(6,2):1\}$ at each of $n=8,9,10,11$. The consequence is [[S1667]] with [[S0620]], the constant case of [[S1668]] with the exact symmetric constant $E_0=2$ instead of $6\log_26$. It matches the layer data ($e^{\min}\in\{0,2\}$, [[S0727]]) in the regime where the top class is the symmetric sieve pair.

## Evidence

`uv run --with numpy python scripts/r30_03_sym.py emax N` for $N=8,9,10,11$ (closure enumeration by exact echelon forms over $\mathbb Q(i)$, Smith exponents by `smith_exponents` of `scripts/r26_04_amax.py`); route file Section 6.2.

## History

- 2026-10-10 created in round 30 by route 03.
- 2026-10-10 refereed by round 30 route 12 (`attacks/round30-structure/12-referee-03.md` Section 8): `emax N` re-run at $N=5,6,7,8,9,10,11$, 511 spans and the identical histogram each time, maximum $2$ at $\mathrm{span}(\mathbf 1,(-1)^{\sigma_2})$ (checked by hand: $(\mathbf 1+(-1)^{\sigma_2})/2$ integral, not a stabilizer state); the reduction to six atoms (injective, integrality-preserving), the dependence on $n\bmod4$ only, and completeness of the closure BFS checked. Correct after a Statement fix made before the first build: old "Consequently, if every negative piece", new "Consequently, if $k\ge2$ and every negative piece" ([[S0620]]). Status set to refereed.
- 2026-10-30 Edge S0103 re-pointed to S4180: only $e^{\min}\le a_{\max}$ is used; see attacks/round36-referee/Y2-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
