---
id: S3681
aliases: [S3681]
kind: theorem
title: Shifted-quadric lock on leader-pair m-cells at depth e_sh + 3 for every m_1
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2400, S2860, S3680]
assumes: []
concludes: []
related: [S3340, S3341, S3342, S2680, S2683, S2861]
proofs: [attacks/round35-repair/succ-05a-note.md#lock, attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md#thm-13]
referees: [attacks/round36-referee/referee-N28.md]
superseded_by:
tags: [gaussian-integers, quadric-atoms, overlap-stratification, valuation-stratification, parity-lock]
lean:
statement_sha: 3b18bf7c5b4e24ae
---

## Statement

In the setting of [[S3680]], assume moreover $e_1 \ge e_{\mathrm{sh}} + 3$, and put $J_1 := \{j \ge 3 : e_j = e_1 - 1\}$, $m_1 := |J_1|$, $m_2 := |\{j \ge 3 : e_j = e_1 - 2\}|$. With $\ell_{1j}, \beta_{12}$ as in [[S2860]], every $x \in \Omega_T^\circ$ satisfies
$$\beta_{12}(x) \oplus \bigoplus_{j \in J_1} \ell_{1j}(x) = (1 + m_1 + m_2) \bmod 2.$$

## Description

Successor of refuted S3342, main clause. Three changes.

1. Depth floor $e_1 \ge e_{\mathrm{sh}} + 3$, which the route states (Thm 1.3) and the card dropped. The floor is sharp: S3689, and the review's point $e_1 = e_{\mathrm{sh}} + 2$, phases $(1, i, i)$.
2. Every $m_1 \ge 0$. The route stops at $m_1$ even or $m_1 = 1$; the odd case works the same way (divide by $\varpi$, use that $1 + m_1$ is even). The sealed sentence on $m_1 \ge 3$ is replaced by this.
3. The clause "single quadratic slice of $A_{12}$ of relative density 1/4" is dropped. It has no proof, and $\Omega_T^\circ \subseteq A_T$ may be far smaller than $A_{12}$. What is true is the statement inside $A_T$: S3683.

Proof: reduce the balance of S2240(1) modulo $\varpi^3$; the remainders $\varpi^3 r_l$ and all pieces of depth $\le e_1 - 3$ drop out; split on the parity of $m_1$ using S3680.

At $m = 4$ this gives S3340 parts 1, 2 (first sentence) and 3 as sealed, and S3682 for Type $(2+2)$; table in the note, section 1. The Type $(2+1+1)$ hypothesis $e_4 \ge e_{\mathrm{sh}} + 1$ forces $e_1 \ge e_{\mathrm{sh}} + 3$, so those parts of S3340 need no change of range.

## Evidence

Note section 1 (all $m_1$). Route Thm 1.3(2) (even $m_1$ and $m_1 = 1$).

## History

- 2026-10-30 created in round 35 by agent succ-05a, as a successor to S3342.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N28.md`): Correct. The balance mod $\varpi^3$, split on the parity of $m_1$ by S3680, was rederived in both cases, including odd $m_1\ge3$. The floor $+3$ is sealed and used. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
