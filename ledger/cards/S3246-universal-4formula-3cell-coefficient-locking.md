---
id: S3246
aliases: [S3246]
kind: lemma
title: "Universal 4-formula 3-cell coefficient locking modulo varpi^-(e_3-2) and zero-sum phantom cluster deletion"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S2240, S2242, S2342, S2344, S2400, S2401, S2422, S2621, S2622, S2641, S2642, S2680, S2681, S2682]
assumes: []
concludes: []
related: [S0351, S0622, S2149, S3247]
proofs: [attacks/round31-argon/48-computational-wave3-chained-pipeline.md]
referees: []
tags: [deep-3-cell, coefficient-locking, valuation-gap, phantom-cluster, downward-induction, round31, wave3]
superseded_by: S4029
statement_sha: 9817ec3bf595fb1e
---

## Statement

In the setting of [[S2641]] and [[S2622]], let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ have a non-empty deep 3-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ with strict $2+1$ valuation hierarchy $e_1 = e_2 = e > e_3 = e - \delta \ge e_{\mathrm{sh}} + 2$ ($\delta = e_1 - e_3 \ge 1$) under the $\varpi^3$-phase normalization $c_{l_j} = \varpi^{-e_j}(1 + \varpi^3 r_j)$ ($r_j \in R$) of [[S2342]](1) and the [[S2641]] anchor phase alignment ($\tau_3(x) \in \{\pm \tau_1(x)\}$ for $\delta \ge 3$ and $\tau_3(x) \in \{\pm i \tau_1(x)\}$ for $\delta = 2$). Then:

1. **(Universal 4-Formula Locking of $c_{l_3}$ Modulo $\varpi^{-(e_3-2)} R$):**
   At any $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, the 3-cell congruence $c_1 \tau_1(x) + c_2 \tau_2(x) + c_3 \tau_3(x) \equiv 0 \pmod{\varpi^{-(e_3-2)} R}$ locks the third coefficient $c_3 = c_{l_3}$ modulo $\varpi^{-(e_3-2)} R$ to one of the four universal linear combinations of $(c_1, c_2) = (c_{l_1}, c_{l_2})$:
   $$c_3 \pmod{\varpi^{-(e_3-2)} R} \in \Bigl\{\pm(c_1 - c_2),\ i(c_1 + c_2),\ c_1 + i c_2,\ i(c_1 - i c_2)\Bigr\}.$$
   Specifically, since $2 c_3 = -i\varpi^2 c_3 \in \varpi^{-(e_3-2)} R$ implies $+c_3 \equiv -c_3 \pmod{\varpi^{-(e_3-2)} R}$:
   - **($\delta \ge 3$):** $\tau_2(x) = -\tau_1(x)$ and $\tau_3(x) = \pm \tau_1(x)$ lock $c_3 \equiv \pm(c_1 - c_2) \pmod{\varpi^{-(e_3-2)} R}$;
   - **($\delta = 2$):** $\tau_2(x) = +\tau_1(x)$ and $\tau_3(x) = \pm i \tau_1(x)$ lock $c_3 \equiv i(c_1 + c_2) \pmod{\varpi^{-(e_3-2)} R}$;
   - **($\delta = 1$):** $\tau_2(x) = +i\tau_1(x), \tau_3(x) = \pm\tau_1(x)$ locks $c_3 \equiv c_1 + i c_2 \pmod{\varpi^{-(e_3-2)} R}$, while $\tau_2(x) = -i\tau_1(x), \tau_3(x) = \pm i\tau_1(x)$ locks $c_3 \equiv i(c_1 - i c_2) = i c_1 + c_2 \pmod{\varpi^{-(e_3-2)} R}$.

2. **(Zero-Sum Phantom Cluster Deletion on $A_{T'}$):**
   If $T' \subseteq H$ ($m' = |T'| \ge 2$) satisfies $\dim A_{T'} > d_{\mathrm{cut}}(m')$ and is flat-closed in $H$ ($\{l \in H : A_l \supseteq A_{T'}\} = T'$), then [[S2622]](2)-(3) forces $g_{T'}^H(x) = \sum_{l \in T'} c_l s_l(x) = 0$ identically on $A_{T'}$, so at every $x \in A_{T'}$:
   $$t_H(x) = \sum_{l \in H \setminus T'} c_l s_l(x) = t_{H \setminus T'}(x),$$
   reducing active overlap multiplicity at every point of $A_{T'}$ by $m' = |T'|$.

## Description

Combines [[S2401]] and [[S2641]] to show that across all valuation gaps $\delta = e_1 - e_3 \ge 1$, the third coefficient $c_{l_3}$ of any deep 3-cell is locked modulo $\varpi^{-(e_3-2)} R$ to one of the four linear combinations $\{\pm(c_1 - c_2), i(c_1 + c_2), c_1 + i c_2, i(c_1 - i c_2)\}$ because $2c_3 \in \varpi^{-(e_3-2)} R$ collapses signs at $\delta = 1, 2$, and combines this with the zero-sum phantom cluster deletion law of [[S2622]](3).

## Evidence

Proved in `attacks/round31-argon/48-computational-wave3-chained-pipeline.md`, Section 4.1 (Lemma 4.1), and verified numerically in [[S3247]].

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R20.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 3 by agent 48.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R20.md`): Wrong. Clause 2 drops `S2622(2)` superset hypothesis; explicit counterexample with $g_{T'}^H=x_2$. Clause 1 holds only conditionally; alignment not from `S2641`; `S2641(2)` itself fails. |
- 2026-10-30 attacks/round35-repair/W2-L-report.md: the four-set omits two values, the alignment hypothesis is unsupplied, and clause 2 dropped the superset hypothesis; clause 2 is S2622(2)-(3).
