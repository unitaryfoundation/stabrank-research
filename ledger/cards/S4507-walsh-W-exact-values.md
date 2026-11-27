---
id: S4507
aliases: [S4507]
kind: theorem
title: Walsh form of W - fs(F_{B,1}) lies between ceil(n/2) and min(p,q) + ceil(2|p-q|/3), the minimum over B is ceil(n/2), and fs(sum u_j) = 1, 2, 2, 3 for n <= 4
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S0004, S0030, S4260]
assumes: []
concludes: []
related: [S4284, S4501, S4508, S3502]
proofs: [attacks/round39-fullsupport/L06-note.md]
referees: [attacks/round39-fullsupport/referee-T12.md]
superseded_by:
tags: [W-state, walsh-hadamard, full-support, exact-values, round39]
lean:
statement_sha: 361f09b7454da5c2
---

## Statement

For $B\in\mathrm{Sym}_n(\mathbb F_2)$ let $F_{B,1}(y)=\sum_ji^{B_{jj}}(-1)^{y_j}$, and let $q=\sum_jB_{jj}$ (as an integer), $p=n-q$. Then $\lceil n/2\rceil\le\chi_{\mathrm{fs}}(F_{B,1})\le\min(p,q)+\lceil\frac23|p-q|\rceil$. In particular $\min_B\chi_{\mathrm{fs}}(F_{B,1})=\lceil n/2\rceil=\chi(W_n)$, attained at every $B$ with $|p-q|\le1$. Moreover $\chi_{\mathrm{fs}}(\sum_{j\le n}(-1)^{y_j})=1,2,2,3$ for $n=1,2,3,4$, so for $n=4$ no alternating $B$ attains the minimum.

## Description

$F_{B,1}$ sees only the diagonal of $B$. Pair: $u_1+iu_2=(1+i)\,i^{y_1-y_2+2y_1y_2}$. Triple: $u_1+u_2+u_3=2\mathrm{Maj}+u_1u_2u_3$, with $\mathrm{Maj}=(-1)^{y_1y_2+y_1y_3+y_2y_3}$. Value set: if $c_1\tau_1+c_2\tau_2$ has a zero, its nonzero moduli lie in $|c_1|\{\sqrt2,2\}$, since $|1-\zeta|\in\{0,\sqrt2,2\}$ for $\zeta\in\mu_4$. At $n=4$, $\sum_ju_j$ has a zero and takes the moduli $2$ and $4$, so two phases are impossible.

So real frames lose already at $k=1$. The optimal decomposition at $p=q$ is orthonormal. The exact value of $\chi_{\mathrm{fs}}(\sum_{j\le n}u_j)$ for $n\ge5$ is open; the upper bound is $\lceil2n/3\rceil$ and the lower bound $\lceil n/2\rceil$.

## Evidence

`attacks/round39-fullsupport/L06-note.md`, Section 7 (Theorem 7.1).

## History

- 2026-10-31 created in round 39 by agent L06.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T12.md`): Correct. Pair and triple identities checked at all points; rest count equals $\lceil2r/3\rceil$; value set excludes two phases at $n=4$ (moduli $2,4$, ratio $2$); three phases exist; lower bound is S4260(1) with S0030. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
