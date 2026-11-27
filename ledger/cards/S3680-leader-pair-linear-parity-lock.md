---
id: S3680
aliases: [S3680]
kind: theorem
title: Linear parity lock on leader-pair m-cells at depth e_sh + 2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2400, S2860]
assumes: []
concludes: []
related: [S3340, S3341, S3342, S2683, S2943]
proofs: [attacks/round35-repair/succ-05a-note.md#lock]
referees: [attacks/round36-referee/referee-N28.md]
superseded_by:
tags: [gaussian-integers, quadric-atoms, overlap-stratification, valuation-stratification, parity-lock]
lean:
statement_sha: d0a0d2035c6c011f
---

## Statement

In the setting of [[S2240]], with phases normalized as in [[S2342]](1), let $m \ge 3$ and $T = \{l_1, \dots, l_m\} \subseteq H_{\mathrm{deep}}$ with $A_T = \bigcap_j A_{l_j} \ne \emptyset$, with depths $e_j := -v_\varpi(c_{l_j})$ satisfying $e_1 = e_2 > e_3 \ge \dots \ge e_m$ and $e_1 \ge e_{\mathrm{sh}} + 2$. Put $m_1 := |\{j \ge 3 : e_j = e_1 - 1\}|$ and $\Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$. With $\ell_{12}$ as in [[S2860]], every $x \in \Omega_T^\circ$ satisfies
$$\ell_{12}(x) = m_1 \bmod 2.$$

## Description

The linear half of refuted S3342. That card asserted one system for $\ell_{12}$ and $\beta_{12}$ with no depth floor; the linear equation holds with $e_1 \ge e_{\mathrm{sh}} + 2$ and for every $m_1 \ge 0$, while the quadratic equation needs $+3$ (S3681) and fails at $+2$ (S3689). Proof: reduce the balance of S2240(1) modulo $\varpi^2$, using $\omega \equiv 1 \pmod\varpi$ and $1 + \omega_{12} \equiv \ell_{12}\varpi \pmod{\varpi^2}$.

It gives the $\ell_{12}$ clause of S3341, the $\ell_{12}$ clause of S3340(1)-(3), and the first bullet of S3349(2) (adding a piece at depth $e_1 - 1$ flips the fibre of $\ell_{12}$).

## Evidence

Note section 1. Route Thm 1.3(1) (`attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md#thm-13`) proves the same reduction.

## History

- 2026-10-30 created in round 35 by agent succ-05a, as a successor to S3342.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N28.md`): Correct. The S2240(1) balance reduced mod $\varpi^2$, using $e_1\ge e_{\mathrm{sh}}+2$, gives $(\ell_{12}+m_1)\varpi\equiv0$. Every term and the facts F1-F3 were rechecked on all four values of $\mu_4$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
