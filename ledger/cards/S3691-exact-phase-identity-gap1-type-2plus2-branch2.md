---
id: S3691
aliases: [S3691]
kind: theorem
title: Exact Z[i] phase identity on branch 2 of gap-1 type 2+2 cells at depth e_sh+5
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2860, S3682]
assumes: []
concludes: []
related: [S3348, S3685, S3688, S3692]
proofs: [attacks/round35-repair/succ-05b-note.md]
referees: [attacks/round37-referee/referee-R18.md]
superseded_by:
tags: [gaussian-integers, 4-overlap, phase-identity, sharp-threshold, round35]
lean:
statement_sha: a8c66e1d2ea2ffe4
---

## Statement

In the setting of [[S3682]] with $\delta = 1$ (so $m = 4$ and $e_1 = e_2 = e_3 + 1 = e_4 + 1$), assume $e_1 \ge e_{\mathrm{sh}} + 5$ and
$$
c_{l_1} - c_{l_2},\ c_{l_3} - c_{l_4} \in \varpi^{5 - e_1} R.
$$
Then every $x \in \Omega_T^\circ$ with $\ell_{34}(x) = 1$ satisfies $\tau_{l_2}(x) = \tau_{l_1}(x)$ and
$$
\tau_{l_1}(x) + \tau_{l_2}(x) + \varpi\bigl(\tau_{l_3}(x) + \tau_{l_4}(x)\bigr) = 0 \quad \text{in } \mathbb{Z}[i].
$$

## Description

Successor of part 1 of refuted S3348, which claimed this identity from a congruence modulo $\varpi^3$ on $\tau_{l_j} \in \mu_4$, and for general units by "absorbing" them. What was wrong:

1. The review's reason: the coefficient units of a deep piece are not in $\mu_4$; only their class modulo $\varpi^3$ is.
2. Even in $\mu_4$ the implication is false: $(1, 1, 1, -i)$ gives $2 + \varpi(1 - i) = 4$, a non-zero element of $\varpi^4 R$.
3. The Branch 1 congruence dropped the unit $\omega_{13}$. Restored, it is vacuous modulo $\varpi^3$ in the normalized setting, and nothing uses it, so it has no successor.

The identity here concerns the phases $\tau_{l_j}(x)$, not coefficient units. Proof: [[S3682]] gives $\omega_{12} = 1$ on $\{\ell_{34} = 1\}$; write $\tau_{l_3} + \tau_{l_4} = \varpi v$ with $v \in \mu_4$; the balance of [[S2240]](1) modulo $\varpi^{5 - e_1} R$ reads $-i a_1 \tau_{l_1} + a_3 v \in \varpi^3 R$ with $a_j \equiv 1$, so $v = i \tau_{l_1}$ by [[S2342]](1).

Sharp: at $e_1 = e_{\mathrm{sh}} + 4$ with equal coefficients in each pair and $\tau = (1, 1, 1, -i)$ the deep sum is $-\varpi^{-e_{\mathrm{sh}}}$ and the left side is $4$. By [[S3688]] this is a genuine decomposition. So the reach $H_{\ge e_{\mathrm{sh}}+3}$ of route Thm 4.1(2b) is one too generous. [[S3685]] is the congruence that survives at $e_3 = e_{\mathrm{sh}} + 3$.

Use: on such a cell, with both pairs in single classes on one tree of a rooted shift, the discrepancy of [[S3693]] vanishes.

## Evidence

`attacks/round35-repair/succ-05b-note.md`, section 3. Route `attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md` Thm 4.1(2b) states the identity without the threshold.

## History

- 2026-10-30 created in round 35 by agent succ-05b, as successor of S3348 part 1.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R18.md`): Correct. Rederived from the balance: $\omega_{12}=1$ on $\ell_{34}=1$, $\tau_3+\tau_4=\varpi v$, $v=i\tau_1$ by injectivity modulo $\varpi^3$. The floor $e_1\ge e_{\mathrm{sh}}+5$ is exactly what the proof uses. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
