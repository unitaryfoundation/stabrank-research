---
id: S3687
aliases: [S3687]
kind: theorem
title: Forcing into U or Ov_5 on Type 4 cells of positive quartet rank
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2400, S4122]
assumes: []
concludes: []
related: [S3344, S2860, S2943]
proofs: [attacks/round35-repair/succ-05a-note.md#type4, attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md#thm-22]
referees: [attacks/round37-referee/referee-R17.md]
superseded_by:
tags: [gaussian-integers, symplectic-geometry, quadric-atoms, 4-overlap, 5-overlap]
lean:
statement_sha: 76de8727201e6792
---

## Statement

In the setting of [[S2683]](2), let $T \subseteq H_{\mathrm{deep}}$ be a $4$-tuple with $A_T \ne \emptyset$ and all depths equal to $e \ge e_{\mathrm{sh}} + 3$. On $A_T$ put $\Lambda_T := \bigoplus_{j=1}^4 \tilde{\lambda}_{l_j}$ and $Q_T := \bigoplus_{j=1}^4 \tilde{q}_{l_j}$. Let $W_T^0 := \ker(\Lambda_T^{\mathrm{lin}}) \le \operatorname{dir}(A_T)$, and let $2r_T$ be the rank of the polar form of $Q_T$ on $W_T^0$. Then
$$\bigl|A_T \cap \bigl(U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})\bigr)\bigr| \ge \frac{1}{2}\bigl(1 - 2^{-r_T}\bigr)|A_T|.$$

## Description

Successor of refuted S3344(2), which stated the obstruction through the false Branch A lock and with the depth $e_* \ge e_{\mathrm{sh}} + 2$. The correct invariant is the quartet form $Q_T$ of route Thm 2.2(1). On a fibre where $\ell_{12} = \ell_{34} = 0$ one has $Q_T = \beta_{12} \oplus \beta_{34}$, so the sealed $\omega_{12} + \omega_{34}$ agrees with the polar form of $Q_T$ there.

Proof: S2683(2) gives $\Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq \{\Lambda_T = 0, Q_T = 0\}$. A point of $A_T \setminus \Omega_T^\circ$ lies in $U_{\le T_*}$ or has at least five active deep pieces. If $\Lambda_T|_{A_T}$ is not identically $0$, at least half of $A_T$ is off $\{\Lambda_T = 0\}$. Otherwise Dickson bounds $\{Q_T = 1\}$.

Route Thm 2.2(1) has the extra factor $\frac{5}{8}$ when $\Lambda_T|_{A_T}$ is nonconstant; no card uses it.

## Evidence

Note section 4. Route Thm 2.2(1).

## History

- 2026-10-30 created in round 35 by agent succ-05a, as a successor to S3344.
- 2026-10-30 Round 36: needs S2683 (2), which stands; re-pointed to S4122; attacks/round36-referee/Z5-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R17.md`): Correct. $A_T\setminus\Omega_T^\circ\subseteq U\cup\mathrm{Ov}_5$; $\Omega_T^\circ\subseteq\{\Lambda_T=0,Q_T=0\}$; three cases on $\Lambda_T|_{A_T}$, Dickson when $\Lambda_T\equiv0$. Every case gives the bound, $r_T=0$ trivially.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
