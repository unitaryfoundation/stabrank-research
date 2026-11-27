---
id: S4341
aliases: [S4341]
kind: theorem
title: Leader ratio is constant on atoms of Type 2+1+1 and Type 2+2 cells, and among cells meeting H_top Hadamard atoms occur only in Type 4 at depth e_sh+3 or e_sh+4
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2240, S2342, S2400, S2940, S3622, S3664, S3920, S3928]
assumes: []
concludes: []
related: [S3331, S3325, S3329, S3626, S3640]
proofs: [attacks/round38-prove/P03-note.md#s4341]
referees: [attacks/round38-prove/referee-Q05.md]
superseded_by:
tags: [round38, 4-cell, hadamard, phase-atom, smith-form]
lean:
statement_sha: 50f10a9adc390dab
---

## Statement

In the setting of S3920 with $e_{\mathrm{sh}} := e_{\mathrm{cut}}$, let $Q = \{l_1, l_2, l_3, l_4\} \subseteq H_{\mathrm{deep}}$ and $a \in W_Q$ with $\Omega_{Q,a}^\circ \ne \emptyset$, in the notation of S3622 at cutoff $T_*$. Write $e_l = -v_\varpi(c_l)$.

1. If $e_{l_1} = e_{l_2} \ge e_{\mathrm{sh}} + 3$ and $e_{l_1} > e_{l_3} \ge e_{l_4}$, then $\tau_{l_2}\overline{\tau_{l_1}}$ is constant on $\Omega_{Q,a}^\circ$, the atom $(Q,a)$ is not a Hadamard atom of S3622, and $\epsilon(Q,a) \le 2$.
2. If $(Q,a)$ is a Hadamard atom and $\max_{l \in Q} e_l \ge e_{\mathrm{sh}} + 3$, then all four $e_l$ equal one $e \in \{e_{\mathrm{sh}} + 3, e_{\mathrm{sh}} + 4\}$, and $f_l = c_l$ $(l \in Q)$ is the unique solution of the system of S3622.

## Description

S3622 gives depth $e_{\mathrm{sh}} + 2$ on a 4-atom unless it is a Hadamard atom, where the depth is $e_{\mathrm{sh}} + 4$. This card says where the exception lives. A 4-cell meeting depth $\ge e_{\mathrm{sh}} + 3$ has an even number of deepest pieces. If two, it is Type $(2+1+1)$ or Type $(2+2)$ at any lower depth, boundary shells included, and its leaders have one ratio on each atom, so two columns of the sign matrix are proportional. So among cells meeting $H_{\mathrm{top}}$ the $\varpi^4$ loss of S2941, S3640 is confined to Type $(4)$, and only at two depths: a Hadamard matrix has full rank, so the solution there is $c$ itself, whose depth Smith form bounds.

This is the honest form of the route 04 claim that high 4-cells cost no increase of the threshold. It fails exactly on Type $(4)$ at those two depths: there $c$ is the only solution on the atom, of depth above $e_{\mathrm{sh}} + 2$.

Proof of 1 for $e_{l_3} > e_{l_4}$: S3928 fixes the ratio unless the gap is $1$. At gap $1$, the ratios $\pm i$ have $w_+ - w_- \equiv \varpi \pmod{\varpi^2}$ for $w_\pm = \varpi^{e_{l_3}}(c_{l_1} \pm ic_{l_2})$, which forces opposite parities of $\tau_{l_3}\overline{\tau_{l_1}}$, against the atom. For $e_{l_3} = e_{l_4}$: S3664(3) and the pair depth of $c_{l_3} \pm ic_{l_4}$.

Example: at $e_{\mathrm{sh}} = 0$, $c = \varpi^{-e}(1,1,1,1)$ with Hadamard rows has sums $4\varpi^{-e}$ and $0$, which lie in $R$ exactly for $e \le 4$.

## Evidence

`attacks/round38-prove/P03-note.md`, section S4341.

## History

- 2026-10-31 created in round 38 by agent P03.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q05.md`): Correct. Part 1: gap-1 parity subtraction and S3664(3) redone; a constant ratio gives proportional columns. Part 2: S2400(1) leaves 2 or 4 leaders; rank 4 forces $f=c$; $\epsilon=4$ bounds the depth. |
- 2026-10-31 attacks/round38-prove/P03-report.md: leader ratio on atoms and location of Hadamard atoms; used by S4340, S4342.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
