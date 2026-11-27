---
id: S2706
aliases: [S2706]
kind: theorem
status: refuted
priority: high
title: "Free-cone and even-swap subcube outside-layer Kraft sum rules on high-deep flats and intersections"
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
author: round31-argon-21
uses: [S0001, S2141, S2240, S2242, S2560, S2566, S2568]
related: [S0045, S0351, S2149, S2704, S2705]
proofs: [attacks/round31-argon/21-column-class-meet-3way-k3.md]
tags: [Dicke, outside-layer-protrusion, kraft-inequality, free-subcube, parity-subcube]
superseded_by: S3822
statement_sha: 8b77cf6e56f4028d
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($k \ge 2$), fix $e_{\mathrm{sh}} \ge 0$ and $T_* \ge 2k$, and let $L = \{l \in [M] : \dim A_l \le T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H_{\mathrm{deep}} = \{l \in [M] : \dim A_l > T_*,\ v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}$. Let $T \subseteq H_{\mathrm{deep}}$ be a non-empty subset with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$.

1. **(Free-Cone Subcube Outside-Layer Kraft Rule):** Suppose $0 \in A_T$ and $s_0(A_T) = |\bigcap_{l \in T} C_0(A_l)| \ge T_* + \lceil \log_2(8\max(1, |L|)) \rceil$, and let $Q_0(A_T) := \mathbb{F}_2^{C_0(A_T)} \times \{0\} \subseteq A_T$.
   - For $T = \{l\}$ ($l \in H_{\mathrm{deep}}$):
     $$\sum_{l' \in H_{\mathrm{deep}} \setminus \{l\}} 2^{-\mathrm{codim}_{Q_0(A_l)}(Q_0(A_l) \cap A_{l'})} \ge 1 - \frac{\binom{s_0(A_l)}{k} + |L| 2^{T_*}}{2^{s_0(A_l)}} \ge \frac{1}{2}.$$
   - For $T = \{l_1, l_2\}$ with $\min(-v_\varpi(c_{l_1}), -v_\varpi(c_{l_2})) \ge e_{\mathrm{sh}} + 3$ and $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$: either $\bar{\tau}_{l_1}\tau_{l_2}|_{Q_0(A_{12})} \equiv \zeta_{12}$ is constant on $Q_0(A_{12})$, or
     $$\sum_{l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}} 2^{-\mathrm{codim}_{Q_0(A_{12})}(Q_0(A_{12}) \cap A_{l_3})} \ge \frac{1}{4} - \frac{\binom{s_0(A_{12})}{k} + |L| 2^{T_*}}{2^{s_0(A_{12})}} \ge \frac{1}{16}.$$

2. **(Even-Swap Parity Subcube Outside-Layer Kraft Rule):** Suppose $x_0 \in A_T \cap \Lambda_k$ and $C_v(A_T)$ is a non-zero column class of $A_T$ of size $s_v := |C_v(A_T)| \ge T_* + \lceil \log_2(8\max(1, |L|)) \rceil + 1$, and let $Q_{v, \mathrm{even}}(x_0) := x_0 + \mathrm{Even}(C_v(A_T)) \subseteq A_T$ of dimension $s_v - 1$.
   - For $T = \{l\}$ ($l \in H_{\mathrm{deep}}$):
     $$\sum_{l' \in H_{\mathrm{deep}} \setminus \{l\}} 2^{-\mathrm{codim}_{Q_{v, \mathrm{even}}(x_0)}(Q_{v, \mathrm{even}}(x_0) \cap A_{l'})} \ge 1 - \frac{\binom{s_v}{k} + |L| 2^{T_*}}{2^{s_v - 1}} \ge \frac{1}{2}.$$
   - For $T = \{l_1, l_2\}$ with $\min(-v_\varpi(c_{l_1}), -v_\varpi(c_{l_2})) \ge e_{\mathrm{sh}} + 3$ and $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$: either $\bar{\tau}_{l_1}\tau_{l_2}|_{Q_{v, \mathrm{even}}(x_0)} \equiv \zeta_{12}$ is constant on $Q_{v, \mathrm{even}}(x_0)$, or
     $$\sum_{l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}} 2^{-\mathrm{codim}_{Q_{v, \mathrm{even}}(x_0)}(Q_{v, \mathrm{even}}(x_0) \cap A_{l_3})} \ge \frac{1}{4} - \frac{\binom{s_v}{k} + |L| 2^{T_*}}{2^{s_v - 1}} \ge \frac{1}{16}.$$

## Description

Proved in Theorem 5.1 of `attacks/round31-argon/21-column-class-meet-3way-k3.md`. Combines the free-cone and even-swap subcube protrusion proposition [[S2568]] with global 1-cell emptiness [[S2240]] and 2-cell single-atom confinement [[S2242]] directly on the coordinate subcube $Q_0(A_T)$ and the parity subcube $Q_{v, \mathrm{even}}(x_0)$.

## Evidence

- Proof: `attacks/round31-argon/21-column-class-meet-3way-k3.md` (§5, Theorem 5.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R05.md`, under this card.

## History

- 2026-10-22: Created and proved by Agent 21 in Round 31 Wave 2.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R05.md`): Wrong. Route's $\binom{s_0}{k} \le 2^{s_0}/16$ is false at $s_0 = 2k+3$, and both final "$\ge 1/16$" steps fail. Explicit decomposition: $k = 3$, $n = 9$, $T_* = 6$, $|L| = 1$, $s_0 = 9$, middle term $-5/128
- 2026-10-30 attacks/round35-repair/W2-C-report.md: Wrong (R05); chain to $\frac1{16}$ false, second bullets of clauses 1, 2 fail; successors S3821, S3822 hold the sum bound with no layer term.
