---
id: S3689
aliases: [S3689]
kind: proposition
title: Quadric locks and forcing fail at depth e_sh + 2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2400, S2860, S3688]
assumes: []
concludes: []
related: [S3341, S3342, S3349, S3350, S3352, S3353, S3355, S3681, S3683]
proofs: [attacks/round35-repair/succ-05a-note.md#sharp]
referees: [attacks/round37-referee/referee-R17.md]
superseded_by:
tags: [gaussian-integers, quadric-atoms, overlap-stratification, counterexample-construction]
lean:
statement_sha: 86a1c0938208be30
---

## Statement

Let $e_{\mathrm{sh}} \ge 0$, $T_* \ge k \ge 2$, $r \ge 1$ and $n \ge \max(k,\, 2r + 2,\, r + T_* + 4)$. For each $m \in \{3, 4\}$ there is a decomposition of $\mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$, in the setting of [[S2240]] with phases normalized as in [[S2342]](1), and an $m$-tuple $T \subseteq H_{\mathrm{deep}}$ with depths $e_1 = e_2 = e_{\mathrm{sh}} + 2$ and $e_j = e_{\mathrm{sh}} + 1$ for $j \ge 3$, such that $\mathrm{codim}_{A_{12}}(A_T) \le 1$, $\ell_{12}|_{A_T}$ is constant, $\beta_{12}$ has symplectic rank $2r$ on $\operatorname{dir}(A_T) \cap W_{12}^0$, $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}}) = \emptyset$, and $C_T^{\mathrm{deep}} \setminus U_{\le T_*} = A_T \setminus \Lambda_k$.

## Description

So at $e_1 = e_{\mathrm{sh}} + 2$ the pure cell fills $A_T$ up to $\binom{n}{k}$ points, both values of $\beta_{12}$ occur on it, and nothing is forced. Hence the floor $e_1 \ge e_{\mathrm{sh}} + 3$ of S3681, S3683, S3684 and of S3682 at $\delta = 1$ cannot be lowered, and the cards that state these locks or this forcing at $e_1 \ge e_{\mathrm{sh}} + 2$ or $e_3 \ge e_{\mathrm{sh}} + 1$ are false, not just unproved: S3341, S3342, S3349(1), S3350(1), S3352(2), S3353 (Regime I), S3355 (preamble). The linear lock S3680 survives.

Construction, with $x = (y, z, w)$, $q := y \cdot z$, $E := e_{\mathrm{sh}}$, using S3688 with blocks given by $y$, $(w_1, w_2)$ and the value of $q$.

- $m = 4$ (Type $(2+2)$, gap 1): all flats $\mathbb{F}_2^n$, $\tau = (1, (-1)^q, 1, -1)$, $c = \varpi^{-E}(\varpi^{-2}, \varpi^{-2}, \varpi^{-1}, \varpi^{-1})$. Deep sum $f = -i\varpi^{-E}\mathbf{1}_{q = 0}$. Here $\ell_{12} \equiv \ell_{34} \equiv 0$, and $\beta_{12} = q$ takes both values, so $\beta_{12} \oplus \ell_{34} = 1$ fails on $\{q = 0\}$.
- $m = 3$: $A_{l_1} = A_{l_2} = \mathbb{F}_2^n$, $A_{l_3} = \{w_1 = 1\}$, $\tau = (1, i^{w_1}(-1)^q, 1)$, $c = \varpi^{-E}(\varpi^{-2}, \varpi^{-2}, \varpi^{-1})$. Then $f$ is $-i\varpi^{-E}\mathbf{1}_{q=0}$ off $A_{l_3}$, and on $A_{l_3}$ it is $\varpi^{-E}(1 - i)$ if $q = 0$, $-i\varpi^{-E}$ if $q = 1$. Here $\ell_{12} \equiv 1$, $\ell_{13} \equiv 0$ on $A_T$, and $\beta_{12} \oplus \ell_{13} = 0$ fails on $\{q = 1\}$.

The note (E3) gives the $m = 3$ variant with $\mathrm{codim}_{A_{12}}(A_T) = 2$, needed for S3352(2), by splitting $l_3$ into two pieces.

## Evidence

Note section 5 (E1, E2, E3).

## History

- 2026-10-30 created in round 35 by agent succ-05a.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R17.md`): Correct. Both constructions recomputed: $f\in\varpi^{-E}R$, piecewise constant on flats of dimension $>T_*$, S3688 applies, and each sealed clause checks at both $m$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
