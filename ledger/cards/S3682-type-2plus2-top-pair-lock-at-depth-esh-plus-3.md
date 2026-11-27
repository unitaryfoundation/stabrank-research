---
id: S3682
aliases: [S3682]
kind: theorem
title: Type 2+2 top-pair lock at depth e_sh + 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2400, S2860, S3680, S3681, S4122]
assumes: []
concludes: []
related: [S3341, S3340, S3342, S2943]
proofs: [attacks/round35-repair/succ-05a-note.md#type22, attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md#thm-12]
referees: [attacks/round36-referee/referee-N77.md]
superseded_by:
tags: [gaussian-integers, quadric-atoms, 4-overlap, valuation-stratification, parity-lock]
lean:
statement_sha: 1525c52402ff0216
---

## Statement

In the setting of [[S3680]], let $m = 4$ with $e_1 = e_2 > e_3 = e_4$, $\delta := e_1 - e_3 \ge 1$ and $e_1 \ge e_{\mathrm{sh}} + 3$. Let $\ell' := \ell_{34}$ if $\delta = 1$ and $\ell' := 0$ if $\delta \ge 2$. Then every $x \in \Omega_T^\circ$ satisfies
$$\ell_{12}(x) = 0, \qquad \beta_{12}(x) \oplus \ell'(x) = 1.$$

## Description

Successor of refuted S3341. S3341 stated the Type $(2+2)$ lock for $e_3 = e_4 \ge e_{\mathrm{sh}} + 1$. The hypothesis $e_1 \ge e_{\mathrm{sh}} + 3$ of route Thm 1.2 was dropped, and at $\delta = 1$, $e_3 = e_{\mathrm{sh}} + 1$ the lock is false: S3689, and the review's point $\omega = 1, 1, 1$. For $\delta \ge 2$ the hypothesis is automatic since $e_3 \ge e_{\mathrm{sh}} + 1$, so that half of S3341 was true as sealed.

This is S2683(3a), (3b) in pair notation on the pure cell, and the case $(m_1, m_2) \in \{(2, 0), (0, 2), (0, 0)\}$ of S3681, using $\ell_{13} \oplus \ell_{14} = \ell_{34}$.

The sealed $\gamma_{12}$ clauses of S3341 are not carried over. $\gamma_{12}$ has no valid definition (S3340's equation is inconsistent at $\ell_{12} = 0$), the sealed depth is off by one, and the true content is a constant coefficient bit: S3685. The route's outside-layer alternative "or on $A \setminus \Lambda_k$ at $e_{\mathrm{sh}} = 0$" is also dropped: shallow high pieces may be active there, and the examples of S3689 live at such points.

## Evidence

Note section 2. Route Thm 1.2(1). S2683(3a), (3b).

## History

- 2026-10-30 created in round 35 by agent succ-05a, as a successor to S3341.
- 2026-10-30 Round 36: needs S2683 (3a), (3b) on the pure cell, which stand, and S4122 states (3b) there at every gap; attacks/round36-referee/Z5-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N77.md`): Correct. Balance mod $\varpi^3$ redone directly for $\delta = 1, 2, \ge 3$; it agrees with S3680, S3681 at $(m_1, m_2) = (2,0), (0,2), (0,0)$ and $\ell_{13} \oplus \ell_{14} = \ell_{34}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
