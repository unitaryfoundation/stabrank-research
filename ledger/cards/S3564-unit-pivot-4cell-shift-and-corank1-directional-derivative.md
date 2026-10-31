---
id: S3564
aliases: [S3564]
kind: lemma
title: "Exact 4-term unit-pivot shift on Type 2+1+1 4-cells and directional-derivative annihilation of corank-1 relations"
status: deprecated
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S0425, S2162, S2342, S2343, S2462, S2465, S2901, S2902, S2904, S3085, S3086, S3790, S3791, S3750, S3923, S3928, S3664, S3667, S4117]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S3565, S0001, S0041, S0100, S0164, S4365, S4366]
proofs: [attacks/round32-krypton/16-computational-round32-k7-ov4-and-m8-audit.md]
referees: []
tags: [dicke, unit-pivot-shift, 4-cells, 2plus1plus1, single-flat, corank-1, directional-derivative, m7, m8, round32, krypton]
superseded_by: S4366
statement_sha: aeabe0dfc7358049
---

## Statement

1. **(Exact 4-Term Unit-Pivot Shift Identity on Type $(2+1+1)$ 4-Cells with Zero Valuation Loss, extending [[S3085]]–[[S3086]] and [[S3089]]):**
   Fix an integer cutoff $e_{\mathrm{cut}} \ge 0$ and let $Q = \{l_1, l_2, l_3, l_4\}$ be a deep Type $(2+1+1)$ 4-cell ($e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{cut}} + 3$, gaps $\delta_{13} = e_1 - e_3 \ge 1$ and $\delta_{34} = e_3 - e_4 \ge 1$) locked on branch $b = (b_1, \zeta_{34})$ on $\Omega_{Q,b}^\circ$ with phase relations $\tau_{l_2}(x) = \zeta_{b_1}\tau_{l_1}(x)$, $\tau_{l_3}(x) = \eta_{b_1}\tau_{l_1}(x)$, and $\tau_{l_4}(x) = \zeta_{34}\tau_{l_3}(x)$ ($\zeta_{b_1}, \eta_{b_1}, \zeta_{34} \in \mu_4 \subset R^\times$) and 4-cell residual
   $$\tilde{c}_{l_4}^{(b)}(Q) := c_{l_4} + \overline{\zeta_{34}}\Bigl(c_{l_3} + \overline{\eta_{b_1}}\bigl(c_{l_1} + \zeta_{b_1} c_{l_2}\bigr)\Bigr) \in \varpi^{-e_{\mathrm{cut}}} R.$$
   Then for any shift tuple $(d_{l_1}, d_{l_2}, d_{l_3}, d_{l_4}) \in K^4$, the net shift discrepancy $\Delta_{Q,b}(x) := \sum_{j=1}^4 d_{l_j}\tau_{l_j}(x)$ on $\Omega_{Q,b}^\circ$ satisfies
   $$\Delta_{Q,b}(x) = \left[\overline{\zeta_{34}}\Bigl(d_{l_3} + \overline{\eta_{b_1}}\bigl(d_{l_1} + \zeta_{b_1} d_{l_2}\bigr)\Bigr) + d_{l_4}\right] \tau_{l_4}(x) \qquad \forall x \in \Omega_{Q,b}^\circ.$$
   Setting the 4-term unit-pivot shift rule
   $$d_{l_4} := -\overline{\zeta_{34}}\Bigl(d_{l_3} + \overline{\eta_{b_1}}\bigl(d_{l_1} + \zeta_{b_1} d_{l_2}\bigr)\Bigr)$$
   (and $d_u := \zeta_{l_4, u} d_{l_4}$ for $u \in \mathcal{K}(l_4)$) yields $\Delta_{Q,b}(x) \equiv 0$ on $\Omega_{Q,b}^\circ$ and
   $$c'_{l_4} = c_{l_4} + d_{l_4} = \tilde{c}_{l_4}^{(b)}(Q) - \overline{\zeta_{34}}\Bigl(c'_{l_3} + \overline{\eta_{b_1}}\bigl(c'_{l_1} + \zeta_{b_1} c'_{l_2}\bigr)\Bigr) \in \varpi^{-e_{\mathrm{cut}}} R$$
   whenever $c'_{l_3} + \overline{\eta_{b_1}}(c'_{l_1} + \zeta_{b_1} c'_{l_2}) \in \varpi^{-e_{\mathrm{cut}}} R$, preserving $\tilde{c}_u = \varpi^{e_{\mathrm{cut}}} c'_u \in R$ with zero $\varpi$-adic valuation loss across all $(\delta_{13}, \delta_{34}) \ge (1, 1)$ (and symmetrically under pivoting on any $p \in Q$).

2. **(Directional-Derivative Splitting and Weight Reduction on Corank-1 $\{\pm 1\}$-Quadratic Phase Systems at $M = 7, 8$, extending [[S2904]]):**
   Let $\sigma_l(x) = (-1)^{q_l(x)}$ ($1 \le l \le M$, $M \in \{7, 8\}$) be a corank-1 $\{\pm 1\}$-quadratic phase family on $K \cong \mathbb{F}_2^d$ with primitive integer nullvector $w_0 \in \mathbb{Z}^M$ satisfying $\sum_{l=1}^M (w_0)_l \sigma_l(x) = 0$ on $K$. For any direction $v \in K$ and $x \in K$, let $D_v q_l(x) := q_l(x+v) \oplus q_l(x) \in \{0, 1\}$ and $I_b(x; v) := \{l \in \operatorname{supp}(w_0) : D_v q_l(x) = b\}$ ($b \in \{0, 1\}$). Then for all $x, v \in K$:
   $$\sum_{l \in I_1(x; v)} (w_0)_l \sigma_l(x) = 0, \qquad \sum_{l \in I_0(x; v)} (w_0)_l \sigma_l(x) = 0, \qquad \sum_{l=1}^M (w_0)_l D_v q_l(x) \equiv 0 \pmod 2,$$
   and for every realized corank-1 relation of weight $\operatorname{wt}(w_0) \in \{6, 7, 8\}$ at $M \in \{7, 8\}$, there exists $v \in K \setminus \{0\}$ (after normalizing at $l_* \in \operatorname{supp}(w_0)$) such that the active derivative support satisfies $1 \le |I_1(x; v)| \le \operatorname{wt}(w_0) - 2$.

## Description

Extends the unit-pivot shift collapse [[S3085]]–[[S3086]] from 3-cells to Type $(2+1+1)$ 4-cells via the exact 4-term unit-pivot rule $d_{l_4} = -\overline{\zeta_{34}}(d_{l_3} + \overline{\eta_{b_1}}(d_{l_1} + \zeta_{b_1} d_{l_2}))$ with zero valuation loss, and establishes the directional-derivative splitting identity $\Delta_v(\sum_l (w_0)_l \sigma_l)(x) = \sum_{l \in I_1(x;v)} (w_0)_l \sigma_l(x) = 0$ and $\mathbb{F}_2$-bilinear derivative syzygy on corank-1 $\{\pm 1\}$-quadratic phase systems at $M = 7, 8$.

## Evidence

Proved in `attacks/round32-krypton/16-computational-round32-k7-ov4-and-m8-audit.md`, Section 3.1 (Lemma 3.1), and verified numerically in [[S3565]].

## History

- 2026-10-26 created in round 32 by agent 16.
- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 16, Agent 16): verdict Gap: weight-drop bullet: $\ker(B_{l_2}-B_{l_*})\setminus\{0\}$ can be empty; quantifier unspecified
- 2026-10-30 attacks/round35-repair/W2-A-report.md: S2464 to S3790, S3791; it inherits the S2465 gap at $M=6$, $\rho_{\max}\le4$.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3081 to S3750, S3923, S3089 to S3928, S3664, S3667.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: route 16 never cites S3224; clause 2 lives on $K$ alone, so no clause of S2900 is invoked; stays stated.
- 2026-10-30 attacks/round36-referee/Z1-report.md: route 16 never names it; the card stays stated.
- 2026-10-30 attacks/round36-referee/Z4-report.md: S2643 is deprecated for clause 3 only; S4117 holds it, with threshold $a_N$.
- 2026-10-31 Route 16 never cites S2221; edge dropped, card stays stated; attacks/round36-referee/Y8-report.md.
- 2026-10-31 Clause 2 leaves $x$ unquantified: for all $x$ some $v$ is true, some $v$ for all $x$ is false at $M=8$; clause 1 is S4365; see attacks/round38-prove/P05-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q10.md` confirmed the rejection of the sealed text.
