---
id: S4356
aliases: [S4356]
kind: proposition
title: Gap-one sign lock on Type 2+1+1 cells - parity of the third phase, sign fixed by the parity of the fourth, sharp floor
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2240, S2342, S3688, S3928]
assumes: []
concludes: []
related: [S3345, S3661, S3674, S3321, S3685, S3694]
proofs: [attacks/round38-prove/P04-note.md#s4356]
referees: [attacks/round38-prove/referee-Q08.md]
superseded_by:
tags: [round38, gaussian-integers, coefficient-locking, type-2plus1plus1, sign-lock]
lean:
statement_sha: 88bc6bf8dbce9352
---

## Statement

In the setting of S2240 with phases normalized as in S2342(1), let $Q = \{l_1, l_2, l_3, l_4\} \subseteq H_{\mathrm{deep}}$, $e_l := -v_\varpi(c_l)$, with $e_1 := e_{l_1} = e_{l_2} > e_3 := e_{l_3}$ and $e_4 := e_{l_4} = e_3 - 1$. Let $x \in C_Q^{\mathrm{deep}} \setminus U_{\le T_*}$, put $\zeta := \tau_{l_2}(x)\overline{\tau_{l_1}(x)}$, $\eta := \tau_{l_3}(x)\overline{\tau_{l_1}(x)}$, $\theta := \tau_{l_4}(x)\overline{\tau_{l_3}(x)}$, and let $\eta^* \in \mu_4$ with $\varpi^{e_3}(c_{l_1} + \zeta c_{l_2}) \equiv -\eta^* \pmod{\varpi^3 R}$. Then:

1. $\eta \in \{i\eta^*, -i\eta^*\}$.
2. If $e_4 \ge e_{\mathrm{sh}} + 2$, then $\eta = i\eta^*$ when $\theta \in \{\pm 1\}$ and $\eta = -i\eta^*$ when $\theta \in \{\pm i\}$.
3. Let $e_{\mathrm{sh}} \ge 0$, $T_* \ge k \ge 2$, $n \ge \max(k, T_* + 2)$. There are decompositions in the setting above with one such $Q$ and one value of $\zeta$ on $C_Q^{\mathrm{deep}} \setminus U_{\le T_*}$, on which both values of $\eta$ occur, (a) at depths $(e_4 + 2, e_4 + 2, e_4 + 1, e_4)$ for any given $e_4 \ge e_{\mathrm{sh}} + 1$; and (b) at depths $(e_{\mathrm{sh}} + 3, e_{\mathrm{sh}} + 3, e_{\mathrm{sh}} + 2, e_{\mathrm{sh}} + 1)$ with $\theta = 1$ at every point of that set.

## Description

Successor of S3345, whose first bullet of clause 2 says that a congruence modulo $\varpi^{\delta_{13}+2}$ "uniquely locks the sign" of $\zeta_3$ as a function of the coefficients and of $\zeta_4$ modulo $\varpi$. That congruence fixes the parity of $\zeta_3$ only. The sign lives one level up, modulo $\varpi^{\delta_{13}+3}$, which needs $e_3 \ge e_{\mathrm{sh}} + 3$, and it is a function of $\zeta_4$ modulo $\varpi^2$, not modulo $\varpi$. Clause 2 is that statement. Clause 3(a) refutes the reading with the sign in $\mu_4$, and 3(b) shows the floor is sharp.

Clause 2 extends the parity injectivity of S3321 and S3674 from $e_4 \ge e_{\mathrm{sh}} + 3$ down to $e_4 = e_{\mathrm{sh}} + 2$, and it holds at every gap $e_1 - e_3$.

The other clauses of S3345: clause 1 is S2240(1) scaled by $\varpi^{e_1}\overline{\tau_{l_1}(x)}$, that is S3694. The Type $(2+2)$ bullet is S3685, with $\gamma_{12} = 1 \oplus \rho_{12}$ and $e_3 \ge e_{\mathrm{sh}} + 3$; below that floor it fails, and its displayed congruence holds automatically at every value of $\ell_{13}$. See the note.

Proof: S3928 gives a unit $w = \varpi^{e_3}(c_{l_1} + \zeta c_{l_2})$. S2240(1) reads $\tilde{c}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x) \in \varpi^{-e_{\mathrm{sh}}}R$ with $\tilde{c} = c_{l_3} + \overline{\eta}(c_{l_1} + \zeta c_{l_2})$, so $v_\varpi(\tilde{c}) = -e_4$, and $\varpi^{e_3}\tilde{c} \equiv 1 - \overline{\eta}\eta^*$ gives 1. For $\eta = si\eta^*$, $\varpi^{e_4}\tilde{c} \equiv 1$ or $-i$ modulo $\varpi^2$ for $s = 1$ or $s = -1$, which gives 2. Examples, realized by S3688: (a) $c = \varpi^{-e_4}(\varpi^{-2}, \varpi^{-2}, \varpi^{-1}, 1)$, $\tau = (1, i, i(-1)^{x_1}, -(-i)^{x_1})$, deep sum $0$; (b) $c = \varpi^{-e_{\mathrm{sh}}}(\varpi^{-3}, \varpi^{-3}, \varpi^{-2}, \varpi^{-1})$, $\tau = (1, i, i(-1)^{x_1}, i(-1)^{x_1})$.

## Evidence

`attacks/round38-prove/P04-note.md`, sections S4356 and S3345.

## History

- 2026-10-31 created in round 38 by agent P04, successor of S3345.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q08.md`): Correct. Clauses 1, 2 recomputed from S3928, S2240(1) and $1\pm i$. Both examples of clause 3 recomputed entry by entry and realized by S3688. Extra tests at gaps 1, 2 agree. All cited cards refereed. |
- 2026-10-31 attacks/round38-prove/P04-report.md: successor of S3345: parity locked, sign fixed by the parity of the fourth phase at $e_4 \ge e_{\mathrm{sh}}+2$, floor sharp.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
