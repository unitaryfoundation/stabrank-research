---
id: S3720
aliases: [S3720]
kind: lemma
title: a pair of equal-valuation terms cancelling mod varpi^3 on a set has constant phase ratio on that set
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0100, S2342]
assumes: []
concludes: []
related: [S3521, S2502, S2504, S2506]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: [attacks/round36-referee/referee-N72.md]
superseded_by:
tags: [phantom-clusters, 01-depth, m-cells, local-cancellation, round35]
lean:
statement_sha: 4548722a1349d24d
---

## Statement

Let $D$ be a non-empty set, $\tau_1,\tau_2:D\to\mu_4$ functions, $c_1,c_2\in\mathbb Q(i)$ with $v_\varpi(c_1)=v_\varpi(c_2)=-e$, and $d\ge3$ an integer. If $c_1\tau_1(x)+c_2\tau_2(x)\in\varpi^{-(e-d)}R$ for all $x\in D$, then there is $\zeta\in\mu_4$ with $\tau_1=\zeta\tau_2$ on $D$, and $c_1\zeta+c_2\in\varpi^{-(e-d)}R$.

## Description

Successor of clause (3) of [[S3521]]. Two things were wrong with that clause. At $d=2$ it is false, because $1\equiv-1$ mod $\varpi^2$: on $D=\mathbb F_2$, $\tau_1=1$, $\tau_2=(-1)^x$, $c_1=c_2=\frac12$. And for every $d$ its conclusion "on $W_T=\mathrm{aff}(\Omega_T)$" is false: the congruence on $\Omega_T$ gives a constant ratio on $\Omega_T$, not on the affine hull (Example E of the note, a linearly independent decomposition of a $0/1$ vector with a $4$-cell whose hull is strictly larger than the locus of constancy). Here the set $D$ is arbitrary and the conclusion stays on $D$. [[S3522]] uses it with $D=W_T$, where its hypothesis holds on the whole flat; the cell cards use $D=\Omega_T$. On $4$-cells with a gap the same fact is part of [[S2504]](1b); on $3$-cells it is [[S2502]](2). The proof is the injectivity of $\mu_4$ in $R/\varpi^3R$ ([[S2342]](1)).

## Evidence

`attacks/round35-repair/succ-14-note.md`, Section 2 (proof, the $d=2$ failure) and Section 1 (Example E).

## History

- 2026-10-30 created in round 35 by agent succ-14.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N72.md`): Correct. Divide by $\tau_2(x)$, multiply by $\varpi^e$; $\chi(x)\equiv-\alpha_2/\alpha_1$ mod $\varpi^3$; $\mu_4$ injects; last clause is the identity. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
