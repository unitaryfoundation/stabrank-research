---
id: S2708
aliases: [S2708]
kind: theorem
status: deprecated
priority: high
title: "Conditional cubic Dicke rank lower bound at k = 3 via four-family three-way intersection control"
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
author: round31-argon-21
uses: [S0001, S0047, S0052, S2343, S2345, S2346, S2422, S2700, S2704, S2705]
related: [S0023, S0351, S0622, S2149]
proofs: [attacks/round31-argon/21-column-class-meet-3way-k3.md]
tags: [dicke, third-layer, conditional-reduction, three-way-intersection, cubic-lower-bound]
superseded_by: S3834
statement_sha: c6ddf38469d5af23
---

## Statement

Let $k = 3$, $e_{\mathrm{sh}} = 0$, and $T_* = a_2 - 1 + 8 = O(\log n)$. Suppose that for an optimal stabilizer decomposition of $\mathbf{1}_{\Lambda_3}$ of rank $M = \chi(D^n_3)$, there exist a dimension threshold $T_3 \ge T_*$ and a family of triples $\mathcal{T}_{\mathrm{cov}} \subseteq \binom{H_{\mathrm{deep}}}{3}$ covering $(\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}) \setminus \bigcup_{T \in \mathcal{T}_{\mathrm{lo}}(T_3)} A_T$ on $\Lambda_3$ (with outside-layer 3-cells of dimension $> d_{\mathrm{cut}}(3) = O(\log n)$ vanishing by [[S2422]]) such that for some constant $\delta \in (0, 1]$:
$$\big|\mathcal{F}_{\mathrm{lo}}^{\max}(T_3)\big| D_3(T_3) + \sum_{\substack{T \in \mathcal{T}_{\mathrm{cov}} \\ 0 \in A_T}} \Big[\binom{s_0(A_T)}{3} + s_0(A_T) P(A_T) + N_3^{\mathrm{odd}}(A_T)\Big] + \sum_{\substack{T \in \mathcal{T}_{\mathrm{cov}} \\ 0 \notin A_T}} \Big[\binom{s_0(A_T)}{2} s_b(A_T) + s_0(A_T) P_b(A_T) + |\mathcal{F}_{3,3}(A_T)|\Big] \le (1 - \delta)\binom{n}{3}.$$
Then the exact stabilizer rank of the third Dicke state $D^n_3$ satisfies
$$\chi(D^n_3) \ge |L| \ge \frac{\delta \binom{n}{3}}{D_3(a_2 + 7)} = \Omega_\delta\!\left(\frac{n^3}{\log^3 n}\right).$$

## Description

Proved in Theorem 5.3 of `attacks/round31-argon/21-column-class-meet-3way-k3.md`. Substitutes the exact 4-family 3-way intersection coverage bound of [[S2700]] and [[S2705]] into the spanning-tree pair-web exchange inequality [[S2343]] / [[S2346]] at $k = 3$.

## Evidence

- Proof: `attacks/round31-argon/21-column-class-meet-3way-k3.md` (§5, Theorem 5.3).

## History

- 2026-10-22: Created and proved by Agent 21 in Round 31 Wave 2.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R05.md`): Gap. S2705(1) needs $E_{\mathrm{hi}}$ to cover off-layer points of $\mathrm{Ov}_3$; the hypothesis covers only $\Lambda_3$ and charges $|A_T \cap \Lambda_3|$. S2422 does not give the claimed off-layer vani
- 2026-10-30 attacks/round35-repair/W2-C-report.md: Gap (R05); S3834 keeps the cover on $\Lambda_3$ and adds $h_{E_{\mathrm{off}}}(3)$ to the hypothesis, a real loss in strength.
