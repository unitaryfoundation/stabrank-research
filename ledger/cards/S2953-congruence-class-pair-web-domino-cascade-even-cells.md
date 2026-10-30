---
id: S2953
aliases: [S2953]
slug: congruence-class-pair-web-domino-cascade-even-cells
kind: theorem
title: General-2m domino cascade absorption of tiered (2+2+...+2) deep cells and (2m+1)-cell extinction
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2240, S2342, S2343, S2344, S2682, S2683, S2943, S2952]
assumes: []
concludes: []
related: [S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: []
tags: [domino-cascade, even-cells, odd-cell-extinction, congruence-class-exchange, round31, wave3]
superseded_by: S3848
statement_sha: 89c80ddf2bffba22
---

## Statement

Under the congruence-class pair-web exchange $\widetilde{G}_H^{(2)}$ of `S2952`, let $T \subseteq H_{\mathrm{deep}}$ be a deep cell whose pieces are ordered by non-increasing depth $e_1 \ge e_2 \ge \dots \ge e_{|T|} \ge e_{\mathrm{sh}} + 1$:

1. (**General tiered $(2+2+\dots+2)$ $2m$-cell domino cascade absorption**) Suppose $|T| = 2m$ ($m \ge 1$) has $m$ valuation tiers $e_{2j-1} = e_{2j}$ ($1 \le j \le m$) with inter-tier gaps $\delta_j := e_{2j} - e_{2j+1} \ge 2$ ($1 \le j \le m-1$). If every tier $j \in \{1, \dots, m-1\}$ has $e_{2j-1} \ge e_{\mathrm{sh}} + 3$ and $l_{2j-1} \equiv_{\mathrm{sh}} l_{2j}$ (which for $\delta_j \ge 3$ is forced inductively by $l_1 \equiv_{\mathrm{sh}} l_2$ alone), then on $\Omega_T^\circ$:
   - Every tier $j \in \{1, \dots, m-1\}$ satisfies $\tau_{l_{2j}}(x) = -\tau_{l_{2j-1}}(x)$ and $\tilde{c}_{l_{2j-1}} - \tilde{c}_{l_{2j}} = c_{l_{2j-1}} - c_{l_{2j}} \in \varpi^{-e_{\mathrm{sh}}} R$;
   - The bottom tier $j = m$ satisfies $c_{l_{2m-1}}\tau_{l_{2m-1}}(x) + c_{l_{2m}}\tau_{l_{2m}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ (forcing $\tau_{l_{2m}}(x) = -\tau_{l_{2m-1}}(x)$ and $l_{2m-1} \equiv_{\mathrm{sh}} l_{2m}$ if $e_{2m-1} \ge e_{\mathrm{sh}} + 3$);
   - Consequently, $\widetilde{G}_H^{(2)}(x) = \mathbf{1}_{\Lambda_k}(x)$ holds identically on $\Omega_T^\circ$ with zero $2m$-cell pieces added.

2. (**General tiered $(2+2+\dots+2+1)$ $(2m+1)$-cell and $(2+2+\dots+2+1+1)$ $(2m+2)$-cell extinction**) Suppose $|T| = 2m + 1$ ($m \ge 1$) has $m$ pairs $e_{2j-1} = e_{2j}$ ($1 \le j \le m$) with $\delta_j = e_{2j} - e_{2j+1} \ge 2$ ($1 \le j \le m$) and $l_{2j-1} \equiv_{\mathrm{sh}} l_{2j}$ ($1 \le j \le m$), plus a single bottom piece $l_{2m+1}$ of depth $e_{2m+1} \ge e_{\mathrm{sh}} + 1$ (or two bottom pieces $e_{2m+1} > e_{2m+2} \ge e_{\mathrm{sh}} + 1$). Then $\Omega_T^\circ = \emptyset$ identically.

## Description

Generalizes `S2952` and `S2943`(3) by induction on the number of valuation tiers $m \ge 1$: in any tiered deep cell where successive equal-depth pairs are separated by gaps $\delta_j \ge 2$ and satisfy $l_{2j-1} \equiv_{\mathrm{sh}} l_{2j}$, each pair anti-aligns ($\tau_{l_{2j}} = -\tau_{l_{2j-1}}$) and collapses into $\varpi^{-e_{\mathrm{sh}}} R$, so tiered $2m$-cells are completely absorbed by the 1-flat pair-web $\widetilde{G}_H^{(2)}$ at zero cost while tiered $(2m+1)$-cells and $(2+\dots+2+1+1)$-cells are identically empty off $U_{\le T_*}$.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 6, Theorem 6.4).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R09.md`, under this card.

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R09.md`): Wrong. Clause 2 fails at $\delta_m=2$: $\varpi^{-3}\cdot 1+\varpi^{-3}(-1)^{x_1}+\varpi^{-1}i\,\mathbf{1}_{x_1=0}=0$ has $\Omega_T^\circ\ne\emptyset$, $e=(3,3,1)$, $l_1\equiv_{\mathrm{sh}}l_2$. Clause 1 pare
- 2026-10-30 attacks/round35-repair/W2-D-report.md: Wrong; parenthetical of (1) false, (2) false at gap 2 and true at bottom gap $\ge3$; successors S3848, S3849.
