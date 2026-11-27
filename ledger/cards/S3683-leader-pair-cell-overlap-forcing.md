---
id: S3683
aliases: [S3683]
kind: theorem
title: Forcing into U or Ov_(m+1) on leader-pair m-cells of positive restricted rank
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2400, S2860, S3680, S3681]
assumes: []
concludes: []
related: [S3340, S3341, S3342, S3343, S2861]
proofs: [attacks/round35-repair/succ-05a-note.md#forcing, attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md#thm-13]
referees: [attacks/round36-referee/referee-N28.md]
superseded_by:
tags: [gaussian-integers, symplectic-geometry, quadric-atoms, overlap-stratification, 5-overlap]
lean:
statement_sha: 510a5b027e8d1feb
---

## Statement

In the setting of [[S3681]], with $W_{12}^0$ and $B_{\beta_{12}}$ as in [[S2860]], let $U^0 := \operatorname{dir}(A_T) \cap W_{12}^0$ and $2\rho := \operatorname{rank}_{\mathbb{F}_2}(B_{\beta_{12}}|_{U^0 \times U^0})$. Then
$$\bigl|A_T \cap \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr)\bigr| \ge \frac{1}{2}\bigl(1 - 2^{-\rho}\bigr)|A_T|.$$

## Description

Replaces the unproved "density 1/4" clause of refuted S3342 by what is true, inside $A_T$ and not inside $A_{12}$. By S2860(2), $\rho \ge r_{12} - c$ with $c := \mathrm{codim}_{A_{12}}(A_T)$, so $c < r_{12}$ gives the route's form, at least $\frac{1}{2}(1 - 2^{-(r_{12} - c)})|A_T| \ge \frac{1}{4}|A_T|$. This is route Thm 1.3(3) for every $m_1$, and it gives route Thm 1.1(2) and 1.2(2) at $m = 4$. Fails at $e_1 = e_{\mathrm{sh}} + 2$: S3689.

Proof: a point of $A_T \setminus \Omega_T^\circ$ lies in $U_{\le T_*}$ or has $|T_{\mathrm{deep}}(x)| \ge m + 1$. S3680 and S3681 confine $\Omega_T^\circ$ to one fibre of $\ell_{12}$ and one level set of $\beta_{12} \oplus \ell'$ with $\ell'$ affine. If $\ell_{12}|_{A_T}$ is not the required constant, half of $A_T$ is off the fibre. Otherwise $f = \beta_{12} \oplus \ell'$ has polar rank $2\rho$ on $A_T$, and Dickson bounds the opposite level set.

Intended user: the successor of S3343(1) (agent succ-05b), S3352(2), and any cascade step at depth $\ge e_{\mathrm{sh}} + 3$.

## Evidence

Note section 3. Route Thm 1.3(3).

## History

- 2026-10-30 created in round 35 by agent succ-05a, as a successor to S3342.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N28.md`): Correct. $A_T\setminus\Omega_T^\circ$ is exactly the sealed set. Either $\ell_{12}$ puts half of $A_T$ off the locked fibre, or $F=A_T$ and Dickson bounds the opposite level set at rank $2\rho$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
