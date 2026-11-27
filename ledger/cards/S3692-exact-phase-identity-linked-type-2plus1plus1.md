---
id: S3692
aliases: [S3692]
kind: theorem
title: Exact Z[i] phase identity on coefficient-linked type 2+1+1 cells
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2860, S3680, S3681]
assumes: []
concludes: []
related: [S3347, S3348, S3688, S3691]
proofs: [attacks/round35-repair/succ-05b-note.md, attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md#thm-33]
referees: [attacks/round37-referee/referee-R18.md]
superseded_by:
tags: [gaussian-integers, 4-overlap, phase-identity, sharp-threshold, round35]
lean:
statement_sha: d0f23b912f21bb49
---

## Statement

In the setting of [[S3681]] with $m = 4$, let $e_1 = e_2 > e_3 > e_4$ with $e_4 \ge e_{\mathrm{sh}} + 3$, put $\delta_{13} := e_1 - e_3$ and $\delta_{34} := e_3 - e_4$, and assume $\delta_{13} \in \{1, 2\}$ and
$$
c_{l_1} - c_{l_2},\ c_{l_3} - \varpi^{\delta_{13}} c_{l_1} \in \varpi^{3 - e_4} R.
$$
If $\Omega_T^\circ \ne \emptyset$, then $\delta_{34} \in \{1, 2\}$, and every $x \in \Omega_T^\circ$ satisfies
$$
\tau_{l_1}(x) + \tau_{l_2}(x) + \varpi^{\delta_{13}} \tau_{l_3}(x) + \varpi^{\delta_{13} + \delta_{34}} \tau_{l_4}(x) = 0 \quad \text{in } \mathbb{Z}[i].
$$

## Description

Successor of part 2 of refuted S3348, and the identity of route Thm 3.3(2), which the sealed S3347 does not contain. S3348 part 2 derived the identity from a congruence modulo $\varpi^{e_1 - e_{\mathrm{sh}}}$ under $e_1 - e_{\mathrm{sh}} \ge \delta_{13} + \delta_{34} + 2$ with no hypothesis linking the coefficients. That threshold is one short: $(1, i, i, 1)$ with $\delta_{13} = \delta_{34} = 1$ gives $4i$, a non-zero element of $\varpi^4 R$. Here the threshold is $e_4 \ge e_{\mathrm{sh}} + 3$, i.e. $e_1 - e_{\mathrm{sh}} \ge \delta_{13} + \delta_{34} + 3$, and the coefficient links are explicit.

Proof: [[S3680]], [[S3681]] give $\tau_{l_1} + \tau_{l_2} = \varpi^{\delta_{13}} u$ with $u \in \mu_4$. The balance of [[S2240]](1) and the two links give $\varpi^{\delta_{13}} c_{l_1}(u + \tau_{l_3}) + c_{l_4} \tau_{l_4} \in \varpi^{3 - e_4} R$. Valuations force $v_\varpi(u + \tau_{l_3}) = \delta_{34} \in \{1, 2\}$; write $u + \tau_{l_3} = \varpi^{\delta_{34}} u'$ with $u' \in \mu_4$. Then $\tau_{l_4} = -u'$ by [[S2342]](1), and the sum telescopes to $0$.

Sharp: $e_{\mathrm{sh}} = 0$, $c = (\varpi^{-4}, \varpi^{-4}, \varpi^{-3}, \varpi^{-2})$, $\tau = (1, i, i, 1)$ has deep sum $-i \in R$, both links exact, $e_4 = e_{\mathrm{sh}} + 2$, and left side $4i$. By [[S3688]] this is a genuine decomposition.

The link $c_{l_3} - \varpi^{\delta_{13}} c_{l_1} \in \varpi^{-e_{\mathrm{sh}}} R$ holds whenever $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ and the pure 3-cell $\Omega_{\{l_1, l_2, l_3\}}^\circ$ is non-empty with $e_3 \ge e_{\mathrm{sh}} + 3$ (note, section 5, gap (b)).

## Evidence

`attacks/round35-repair/succ-05b-note.md`, section 4.

## History

- 2026-10-30 created in round 35 by agent succ-05b, as successor of S3348 part 2.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R18.md`): Correct. Note section 4 proves both clauses: $v(u+\tau_3)=\delta_{34}$ gives $\delta_{34}\in\{1,2\}$, then $\tau_4=-u'$ and the sum telescopes. Lemma 1's two rows rechecked directly. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
