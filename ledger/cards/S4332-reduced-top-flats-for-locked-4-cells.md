---
id: S4332
aliases: [S4332]
kind: theorem
title: Reduced top-level flats for locked 4-cells - slicing inequality and cap T_*(e_sh+2)+Delta_4+1
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2940, S3621, S3622, S3623, S3624, S4331]
assumes: []
concludes: []
related: [S3265, S3260, S3626, S3277]
proofs: [attacks/round38-prove/P02-note.md#s4332]
referees: [attacks/round38-prove/referee-Q03.md]
superseded_by:
tags: [Dicke, ambient-subflat, 4-cells, reduced-equation, slicing, successor, round38]
lean:
statement_sha: 21a45c16039b4e42
---

## Statement

In the setting of [[S3624]] with $\mu_0=4$, let $\mathcal L$ be the set of 4-cells $Q\in\binom{H_{\mathrm{deep}}}4$ with an active atom that satisfy the hypotheses of [[S4331]], for a fixed ordering of each. On $A_Q$, $Q\in\mathcal L$, let $\pi_Q$ be the affine form $\lambda_{l_4}-\lambda_{l_1}$ mod $2$ in case (a) and $\lambda_{l_3}-\lambda_{l_1}$ mod $2$ in case (b). For an active atom $(Q,a)$ let $B_{Q,a}$ be the flat of $x\in A_Q$ with $\pi_Q(x)$ equal to the value of $\pi_Q$ on $A_{Q,a}$ if $Q\in\mathcal L$, and $B_{Q,a}:=A_{Q,a}$ otherwise. Select level $3$ as in [[S3624]] and level $4$ by
$$(Q,a)\in\mathcal H_4\iff\dim B_{Q,a}>T_*(e(Q,a))+\Delta_4,$$
and let $E$, $\mathrm{Res}_3$, $\mathrm{Res}_4$ be as in [[S3623]] for this selection. Then
$$\binom nk\le h_E(k)\le|L|\,D_k(T)+h_{\mathrm{Res}_3}(k)+h_{\mathrm{Res}_4}(k)+h_{\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U_{\le T}}(k),\qquad T=T_*(e_{\mathrm{sh}}+2),$$
and if $Q\in\mathcal L$ has an active atom outside $\mathcal H_4$, then $\dim A_Q\le T_*(e_{\mathrm{sh}}+2)+\Delta_4+1$.

## Description

The true form of the elimination in [[S3265]](2): every locked cell with $\dim A_Q\ge T_*(e_{\mathrm{sh}}+2)+\Delta_4+2$ contributes nothing to $\mathrm{Res}_4$. It is the variant that [[S3626]] and the note of [[S3623]] mention and leave uncarded. No exponent depends on it. It lowers a cap by $2$ on the class $\mathcal L$, against [[S3626]].

Proof idea: off $U\cup\mathrm{Ov}_5(H_{\mathrm{deep}})$ a point of $B_{Q,a}$ has $T_{\mathrm{deep}}=Q$, so the locks of [[S4331]] place it in $A_{Q,a}$. So the reduced web agrees with the web of [[S3623]] off $E$, and [[S3621]] applies as in [[S3624]] with the larger flats. The cap uses that no atom of $Q$ is Hadamard, so depth is at most $e_{\mathrm{sh}}+2$.

Only the top level can be reduced. Level $3$ flats must keep both equations, for vertical containment ([[S2940]](3)).

## Evidence

`attacks/round38-prove/P02-note.md`, section S4332.

## History

- 2026-10-31 created in round 38 by agent P02 for the elimination clause of S3265.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q03.md`): Correct. Off $U\cup\mathrm{Ov}_5$ a point of $B_{Q,a}$ has $T_{\mathrm{deep}}=Q$ and S4331 separates atoms by $\pi_Q$. S3621 hypotheses rechecked with $a_\#$. Cap: non-Hadamard, $\bar\epsilon=2$, $\dim B_{Q,a}\ge\dim A_Q-1$. |
- 2026-10-31 Created in round 38 for the elimination clause of S3265: reduced top-level flats on locked 4-cells; see attacks/round38-prove/P02-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
