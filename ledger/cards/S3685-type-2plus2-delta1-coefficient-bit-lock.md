---
id: S3685
aliases: [S3685]
kind: theorem
title: Type 2+2 gap-one secondary lock by the coefficient bit at e_3 >= e_sh + 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2400, S2860, S3682]
assumes: []
concludes: []
related: [S3340, S3341, S3345, S3348, S2683]
proofs: [attacks/round35-repair/succ-05a-note.md#type22]
referees: [attacks/round36-referee/referee-N77.md]
superseded_by:
tags: [gaussian-integers, quadric-atoms, 4-overlap, coefficient-locking, valuation-stratification]
lean:
statement_sha: a82fe9748cbacb83
---

## Statement

In the setting of [[S3682]], let $\delta = 1$ and $e_3 \ge e_{\mathrm{sh}} + 3$. Write $c_{l_j} = \varpi^{-e_j}(1 + \varpi^3 r_{l_j})$ as in [[S2342]](1), and let $\rho_{12} := (r_{l_1} + r_{l_2}) \bmod \varpi \in \mathbb{F}_2$. Then every $x \in \Omega_T^\circ$ satisfies
$$\beta_{34}(x) \oplus \ell_{34}(x)\,\ell_{13}(x) = 1 \oplus \rho_{12}.$$

## Description

The true content of the $\gamma_{12}$ clauses of refuted S3341 and of the Type $(2+2)$ clause of S3345(2). On $\{\ell_{34} = 0\}$ it reads $\beta_{34} = 1 \oplus \rho_{12}$; on $\{\ell_{34} = 1\}$ it reads $\beta_{34} \oplus \ell_{13} = 1 \oplus \rho_{12}$.

What was wrong. S3340(2) defines $\gamma_{12}$ by an equation with no solution at $\ell_{12} = 0$ (left side of valuation at least 2, right side of valuation 1), and S3341 uses it only there. The level-$\varpi^3$ datum is not a function of $x$ at all: it is the constant $\rho_{12}$, the remainder of the top pair, which is $0$ iff $c_{l_1} - c_{l_2} \in \varpi^{4 - e_1}R$. So read $\gamma_{12} = 1 \oplus \rho_{12}$. The sealed depth $e_3 \ge e_{\mathrm{sh}} + 2$ is off by one: this lock is a congruence modulo $\varpi^4$, so it needs $e_1 \ge e_{\mathrm{sh}} + 4$. At $e_3 = e_{\mathrm{sh}} + 2$ the choice $\omega_{12} = 1$, $\omega_{34} = i$, $r = 0$ leaves $\omega_{13} \in \{1, i\}$ both allowed. The same remark corrects S3345(2): a congruence modulo $\varpi^3$ cannot see $\ell_{13}$ on that branch.

Route Thm 1.2(3) proves the case $\rho_{12} = 0$ under the stronger hypothesis $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}}R$.

Proof: reduce the balance modulo $\varpi^4$. By S3682, $\omega_{12} = \pm 1$, so the remainders contribute $\rho_{12}\varpi^3$. On $\{\ell_{34} = 0\}$ the term $\varpi\omega_{13}(1 + \omega_{34})$ is $0$ or $\equiv \varpi^3$. On $\{\ell_{34} = 1\}$ use $1 + \omega_{34} = \varpi(-i)^{\beta_{34}}$ and divide by $\varpi^2$.

Intended user: the successor of S3348(1) (agent succ-05b). The exact $\mathbb{Z}[i]$ identity of route Thm 4.1 needs more than this: $\omega_{13} = -i$, $\omega_{34} = i$, $\omega_{12} = 1$ satisfies this lock and gives the sum $4 \ne 0$.

## Evidence

Note section 2.

## History

- 2026-10-30 created in round 35 by agent succ-05a, as a successor to the $\gamma_{12}$ clauses of S3341.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N77.md`): Correct. Balance mod $\varpi^4$ on both fibres of $\ell_{34}$ redone; constants, the factor $\varpi^2$ and $e_1 \ge e_{\mathrm{sh}} + 4$ all check. Numerical spot checks agree. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
