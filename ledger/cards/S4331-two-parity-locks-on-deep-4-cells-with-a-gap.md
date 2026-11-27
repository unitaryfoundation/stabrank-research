---
id: S4331
aliases: [S4331]
kind: lemma
title: Two parity locks on a deep 4-cell with leader gap at least 2, and no Hadamard atom there
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2240, S2940, S3622]
assumes: []
concludes: []
related: [S3265, S2943, S3872, S3260, S4332, S4335]
proofs: [attacks/round38-prove/P02-note.md#s4331]
referees: [attacks/round38-prove/referee-Q03.md]
superseded_by:
tags: [Dicke, 4-cells, parity-locking, phase-atom, hadamard, successor, round38]
lean:
statement_sha: e24185d2c1bf4fd0
---

## Statement

In the setting of [[S2240]] with all $c_l\in\mathbb Q(i)^\times$, $e_l:=-v_\varpi(c_l)$, and phases $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$ as in [[S2940]], let $Q=\{l_1,l_2,l_3,l_4\}\subseteq H_{\mathrm{deep}}$ with $\Omega_Q^\circ:=\{x\in\mathbb F_2^n\setminus U_{\le T_*}:T_{\mathrm{deep}}(x)=Q\}\ne\emptyset$ and $e_{l_1}=e_{l_2}\ge e_{l_3}+2$, $e_{l_3}\ge e_{l_4}$. Suppose that either (a) $e_{l_3}>e_{l_4}$, or (b) $e_{l_3}=e_{l_4}\ge e_{\mathrm{sh}}+2$. Then on $\Omega_Q^\circ$:

1. the ratio $\tau_{l_2}/\tau_{l_1}$ is constant;
2. $\lambda_{l_3}-\lambda_{l_1}$ mod $2$ is constant in case (a), and $\lambda_{l_4}-\lambda_{l_3}$ mod $2$ is constant in case (b).

Consequently at least two independent relative parities are locked on $\Omega_Q^\circ$, at most two atoms of $Q$ are active, and no atom of $Q$ is a Hadamard atom of [[S3622]].

## Description

Successor of [[S3265]], which is refuted. The sealed card asked for two locks from a condition on classes of the $q_l$ and $e_{l_1}\ge e_{\mathrm{sh}}+2$. Neither is the right hypothesis. The locks come from the valuation gap: Examples A, B, C of the note give cells with the sealed hypotheses and fewer locks, the last at depths $(3,3,2,1)$ with three active atoms.

Compared with [[S2943]](2): that card locks $z_2$ alone in valuation Types $(2+2)$, $(2+1+1)$, and its two-lock bullet in Type $(2+2)$ assumes $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$. Here no coherence is assumed, and Type $(2+1+1)$ is covered. Compared with [[S3872]]: that is a 3-cell statement.

Proof idea: reduce $\sum_rc_{l_r}\tau_{l_r}\in\varpi^{-e_{\mathrm{sh}}}R$ ([[S2240]](1)) at scale $\varpi^{e_{l_3}}$. The leader sum then has a forced valuation, at least $2$, and the facts $v(\xi-\xi')\in\{1,2\}$ for distinct $\xi,\xi'\in\mu_4$ and $R/\varpi=\mathbb F_2$ fix the leader ratio. What is left is a congruence mod $\varpi^2$ on the lower terms, which sees exactly the parity. Proportional columns exclude a Hadamard atom, so [[S3622]] gives depth at most $e_{\mathrm{sh}}+2$ there.

The hypotheses are sharp at $e_{\mathrm{sh}}=0$: gap $1$ fails in (a) at $(3,3,2,1)$ and in (b) at $(3,3,2,2)$, and $e_{l_3}=e_{\mathrm{sh}}+1$ fails in (b) at $(3,3,1,1)$. At gap $1$ a relation survives between the sign of $\tau_{l_2}/\tau_{l_1}$ and the second parity, and this is not a relation on $W_Q$.

## Evidence

`attacks/round38-prove/P02-note.md`, sections S3265 and S4331.

## History

- 2026-10-31 created in round 38 by agent P02 as the successor of S3265.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q03.md`): Correct. Reduction $(*)$ at scale $\varpi^{e_{l_3}}$ recomputed: leader sum valuation $D$ or $\ge D+1$, so $w$ is constant; congruence mod $\varpi^2$ gives the parity in each case. Proportional columns exclude Hadamard. |
- 2026-10-31 Created in round 38 as the successor of S3265: two parity locks from a leader gap at least 2; see attacks/round38-prove/P02-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
