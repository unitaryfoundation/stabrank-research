---
id: S4340
aliases: [S4340]
kind: theorem
title: One-term discrepancy and one ambient flat on every atom of a Type 2+1+1 cell, boundary shells included
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2240, S2342, S2940, S3321, S3660, S3662, S3672, S3920, S3928, S4341, S3622]
assumes: []
concludes: []
related: [S3325, S3331, S3929, S3930, S3688]
proofs: [attacks/round38-prove/P03-note.md#s4340]
referees: [attacks/round38-prove/referee-Q05.md]
superseded_by:
tags: [round38, unit-pivot, 4-cell, type-2plus1plus1, zero-crosstalk, boundary-shell]
lean:
statement_sha: 6e74aa4a02c619af
---

## Statement

In the setting of S3920 with $e_{\mathrm{sh}} := e_{\mathrm{cut}}$, $U := U_{\le T_*}$, let $d : H \to \mathbb{Q}(i)$ satisfy conditions (a), (b) of S3920. Let $Q = \{l_1, l_2, l_3, l_4\} \subseteq H_{\mathrm{deep}}$ with $e_1 := e_{l_1} = e_{l_2} > e_3 := e_{l_3} > e_4 := e_{l_4}$ and $e_1 \ge e_{\mathrm{sh}} + 3$, and let $a \in W_Q$ with $\Omega_{Q,a}^\circ \ne \emptyset$ (S3622). Then $\zeta := \tau_{l_2}\overline{\tau_{l_1}}$ is constant on $\Omega_{Q,a}^\circ$. Define $l_\sharp \in Q$ and $\gamma \in \mathbb{Q}(i)$ by:

- if $e_3 \le e_{\mathrm{sh}} + 2$: $l_\sharp := l_1$, $\gamma := d_{l_1} + \zeta d_{l_2}$;
- if $e_4 \le e_{\mathrm{sh}} + 2 < e_3$: $\eta := \tau_{l_3}\overline{\tau_{l_1}}$ is constant on $\Omega_{Q,a}^\circ$, and $l_\sharp := l_3$, $\gamma := d_{l_3} + \overline{\eta}(d_{l_1} + \zeta d_{l_2})$;
- if $e_4 \ge e_{\mathrm{sh}} + 3$: $\Omega_{Q,a}^\circ$ is one realized branch of S3660, and $l_\sharp := l_4$, $\gamma := L(d)$ with $L$ from S3662.

Then $\gamma \in \varpi^{-(e_{\mathrm{sh}}+2)}R$, with $\gamma \in \varpi^{-e_{\mathrm{sh}}}R$ in the last case; $\Delta_d = \gamma\tau_{l_\sharp}$ on $\Omega_{Q,a}^\circ$; and $g := \gamma\tau_{l_\sharp}\mathbf{1}_{A_{Q,a}}$ vanishes off $\Omega_{Q,a}^\circ \cup U \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$, with $\dim A_{Q,a} \ge \dim A_Q - 3$.

## Description

Successor of S3325, on all shells. S3672 is the case $e_4 \ge e_{\mathrm{sh}} + 3$. The sealed S3325 kept the formula $D\tau_{l_4}$ on the boundary, where no lock of $\tau_{l_4}$ exists and the formula is false: at $e_{\mathrm{sh}} = 0$ four pieces on $\mathbb{F}_2^n$ with $c = (\varpi^{-4}, \varpi^{-4}, \varpi^{-3}, \varpi^{-2})$, phases $1, i, -i, -i(-1)^{x_1}$ and S3688 give one slice on which $\tau_{l_4}\overline{\tau_{l_3}}$ takes both signs.

What replaces it: on the boundary the deepest unshifted pieces drop out, since $d = 0$ on them, and the discrepancy is carried by $\tau_{l_3}$ or $\tau_{l_1}$. The parity flat of S2940 still sees one value of the relative phases that matter. At $e_4 = e_{\mathrm{sh}} + 2$, $e_3 = e_4 + 1$ the two roots $\pm i\eta^*$ of the top triple are told apart by the parity of $\tau_{l_4}\overline{\tau_{l_3}}$, which survives modulo $\varpi^2$ although the sign does not. That is the case the round 32 review left open.

Proof: S4341(1) for $\zeta$. Valuations as in S3660, which need only $e_4 \ge e_{\mathrm{sh}} + 1$ at this step, give the table of $\eta$. On a slice $\Delta_d$ has $d = 0$ on the boundary pieces, and $\gamma$ is a known coefficient minus an element of $\varpi^{-e_{\mathrm{sh}}}R$. Vanishing off the atom: a point of $A_{Q,a}$ off $U \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$ has $J(x) = Q$.

## Evidence

`attacks/round38-prove/P03-note.md`, sections S4340 and S3325.

## History

- 2026-10-31 created in round 38 by agent P03, successor of S3325.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q05.md`): Correct. All three regimes redone: S4341(1) for $\zeta$, valuations for $\eta$, parity modulo $\varpi^2$ at $\delta_{34}=1$, depth of $\gamma$, (R6) for vanishing. Case (iii) is S3321(1) with S3672 clauses 2, 4. |
- 2026-10-31 attacks/round38-prove/P03-report.md: successor of S3325 on all shells.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
