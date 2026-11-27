---
id: S4454
aliases: [S4454]
kind: theorem
title: Moved terms - density is controlled by the terms a twisted translation moves; private direction gives 1/4; delta_0 has every direction moving order n^2/log n terms
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S3421, S4391]
assumes: []
concludes: []
related: [S4270, S4394, S2301]
proofs: [attacks/round39-fullsupport/L01-note.md]
referees: [attacks/round39-fullsupport/referee-T01.md]
superseded_by:
tags: [full-support, density, Littlewood-Offord, Pauli, round39]
lean:
statement_sha: 5263e3f708f63a5f
---

## Statement

Let $g=\sum_jc_j\phi_j$ with quadratic phases $\phi_j$ on $\mathbb F_2^n$ and all $c_j\ne0$, let $\phi_*$ be a quadratic phase and $y\ne0$. Call $j$ fixed if $\phi_j\bar\phi_*$ is invariant under translation by $y$, and moved otherwise. Let $\tau$ be the number of moved terms and $(Pf)(x)=\phi_*(x)\overline{\phi_*(x+y)}f(x+y)$. Then $h=g-Pg$ is a combination of at most $2\tau$ quadratic phases and $\mathrm{dens}(g)\ge\frac12\mathrm{dens}(h)$. Consequently:

1. if $h\ne0$ then $\mathrm{dens}(g)\ge\frac12\mathcal B_{\mathrm{DP}}(2\tau)^{-1}\ge2^{-1-4\sqrt{2\tau\log_2(4\tau)}}$;
2. if $\tau=1$ then $\mathrm{dens}(g)\ge\frac14$;
3. if $g=\delta_0$ then $\mathcal B_{\mathrm{DP}}(2\tau)\ge2^{n-1}$, hence $\tau\log_2(4\tau)\ge(n-1)^2/32$, for every $\phi_*$ and every $y\ne0$.

## Description

$P$ is a Pauli operator with $X$-part $y$, and fixed terms are its $+1$ eigenstates. Unlike the block step of S4394, the operator $1-P$ stays inside full-support phases, because $P\phi_j$ is again a phase, so no flats are needed: the term count at most doubles on moved terms.

Clause 2 is the Littlewood-Offord case: a term with a private direction forces density $\frac14$ whatever the other terms are. Clause 3 says the set of phases in a decomposition of $\delta_0$ is a code: no direction $y$ and base leave all but $o(n^2/\log n)$ terms fixed.

Limit: the recursion $d(s)\ge\frac12d(2\tau)$ gains only if $\tau<s/2$. The tower has $\tau\ge s/2$ for all $y$ and base.

## Evidence

`attacks/round39-fullsupport/L01-note.md`, Section 5, Theorem 5.1, Corollary 5.2, and the proof that the tower has no shared period.

## History

- 2026-10-31 created in round 39 by agent L01.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T01.md`): Correct. $P\phi_j$ is a scalar times a character times $\phi_j$, supports give the factor $\frac12$, clause 2's $\zeta$ argument and clause 3's two-point support hold; constants from S3421(2) and S4391 at $t=2\tau$ recomputed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
