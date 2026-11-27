---
id: S3684
aliases: [S3684]
kind: theorem
title: Almost pure leader-pair m-cells are isotropic with codimension at least r_12
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2860, S3680, S3683]
assumes: []
concludes: []
related: [S3341, S3342, S3343, S2861]
proofs: [attacks/round35-repair/succ-05a-note.md#forcing, attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md#thm-13]
referees: [attacks/round36-referee/referee-N77.md]
superseded_by:
tags: [gaussian-integers, symplectic-geometry, isotropic-subspaces, overlap-stratification]
lean:
statement_sha: 36fa934433f7ef0f
---

## Statement

In the setting of [[S3683]], suppose $|A_T \setminus \Omega_T^\circ| < \frac{1}{4}|A_T|$. Then $\ell_{12}|_{A_T}$ is constant, $\operatorname{dir}(A_T)$ is a totally isotropic subspace of $(W_{12}^0, B_{\beta_{12}})$, and
$$\mathrm{codim}_{A_{12}}(A_T) \ge r_{12} + \mathrm{codim}_{W_{12}}(W_{12}^0).$$

## Description

Second half of route Thm 1.3(3), and the isotropy clauses of route Thm 1.1(3) and 1.2(2). The route's hypothesis reads $|A_T \setminus C_T^{\mathrm{deep}}| < \frac{1}{4}|A_T|$; that does not suffice, because points of $C_T^{\mathrm{deep}} \cap U_{\le T_*}$ are outside $\Omega_T^\circ$ and carry no lock, so the hypothesis here is on $\Omega_T^\circ$. (S2861(3) has the same imprecision; it is harmless where $|A_T \cap U_{\le T_*}|$ is small.)

Proof: a nonconstant $\ell_{12}|_{A_T}$ puts half of $A_T$ off $\Omega_T^\circ$ by S3680. Then $\operatorname{dir}(A_T) = U^0$, and $\rho \ge 1$ puts a quarter off $\Omega_T^\circ$ by the proof of S3683. Finally a totally isotropic subspace of a form of rank $2r_{12}$ has codimension at least $r_{12}$.

Fails at $e_1 = e_{\mathrm{sh}} + 2$: S3689.

## Evidence

Note section 3.

## History

- 2026-10-30 created in round 35 by agent succ-05a, as a successor to S3342.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N77.md`): Correct. $A_T \setminus \Omega_T^\circ = A_T \cap (U_{\le T_*} \cup \mathrm{Ov}_{m+1})$, so S3680 and S3683 force $\ell_{12}$ constant and $\rho = 0$; the isotropic dimension bound gives the codimension. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
