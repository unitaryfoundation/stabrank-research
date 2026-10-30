---
id: S2826
aliases: [S2826]
kind: theorem
title: "Hull-compressed component-collapsed deep-pair elimination and swap-multiplicity dichotomy for Ov_3(H_deep) at k = 3 and k = 5"
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0052, S2343, S2345, S2346, S2543, S2544, S2567, S2820, S2821, S2823, S2824, S2825]
related: [S0023, S0045, S0351, S0622, S2149, S4066]
proofs: [attacks/round31-argon/27-layer-hull-compression-k2-k3.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, third-layer, fifth-layer, component-collapse, layer-hull, 3-overlap]
superseded_by: S4066
statement_sha: 4a39486b74885f48
---

## Statement

In the setting of `S2346` with $k \ge 3$ fixed (in particular $k = 3$ and $k = 5$), $e_{\mathrm{sh}} = 0$, $T_* = a_2 - 1 + \lceil 5k/2 \rceil = O(k \log n)$, $L = \{l \in [M] : \dim A_l \le T_*\}$, and $H_{\mathrm{deep}} = \{l \in [M] \setminus L : v_\varpi(c_l) \le -1\}$, let $D_* \ge T_*$ be any hull-dimension cutoff. Partition $\binom{H_{\mathrm{deep}}}{3}$ into the hull-low triples $\mathcal{T}_{\mathrm{lo}}(D_*) := \{T \in \binom{H_{\mathrm{deep}}}{3} : d^{(k)}(A_T) \le D_*\}$ and the hull-high triples $\mathcal{T}_{\mathrm{hi}}(D_*) := \{T \in \binom{H_{\mathrm{deep}}}{3} : d^{(k)}(A_T) > D_*\}$. Then:

1. **(Hull-Compressed Component-Collapsed Slicing Inequality):** Unconditionally,
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \sum_{T \in \mathcal{T}_{\mathrm{lo}}(D_*)} \min\!\left(D_{k - r_1(A_T^{(k)})}\!\big(d^{(k)}(A_T)\big),\; \big(1 + c_k s_{\max}^{(k)}(A_T)\big) D_{k-1}\!\big(d^{(k)}(A_T)\big)\right) + h_{E_{\mathrm{hi}}(D_*)}(k),$$
   where $c_k = \frac{k-1}{2} + \frac{1}{k}$ ($c_3 = \frac{4}{3}$, $c_5 = \frac{11}{5}$) and $E_{\mathrm{hi}}(D_*) := \bigcup_{T \in \mathcal{T}_{\mathrm{hi}}(D_*)} (A_T \cap \Lambda_k) \setminus U_{\le T_*}$.

2. **(Structural Forcing on Hull-High 3-Overlaps $T \in \mathcal{T}_{\mathrm{hi}}(D_*)$):** For every $T \in \mathcal{T}_{\mathrm{hi}}(D_*)$ ($d^{(k)}(A_T) > D_* \ge k + 1$):
   - $0 \notin A_T^{(k)}$ (for odd $k \in \{3, 5\}$) and $C_0(A_T^{(k)}) = \emptyset$ (`S2820`), so the free-cone term $\binom{s_0(A_T)}{k}\mathbf{1}_{0 \in A_T}$ of `S2567` is compressed into a single hull swap class of size $\le s_{\max}^{(k)}(A_T) \le \min\big(\max(s_0(A_T), s_{\max}(A_T)),\; k(d^{(k)}(A_T)+1)\big)$;
   - $A_T^{(k)}$ contains $\binom{d^{(k)}(A_T)}{k+1}$ codimension-$(k+1)$ pivot-pinned outside-layer subflats $F_{I_+}(A_T^{(k)}) \subseteq \Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \subseteq A_T^{(k)} \setminus \Lambda_k$ of dimension $d^{(k)}(A_T) - (k + 1) > D_* - k - 1$ (`S2824`);
   - if $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ and $d^{(k)}(A_T) > T_* + k + 1 + 9 + \lceil \log_2 M \rceil$, `S2825`(1) forces a fourth high piece $l_4 \in H \setminus T$ to intersect $F_{I_+}(A_T^{(k)}) \subseteq A_T^{(k)} \setminus \Lambda_k$ with $\mathrm{codim}_{F_{I_+}(A_T^{(k)})}(F_{I_+}(A_T^{(k)}) \cap A_{l_4}) \le \lceil \log_2 M \rceil + 10$.

## Description

Combines the component-collapsed deep-pair elimination theorem (`S2343` / `S2345` / `S2346`) with layer-hull compression (`S2820`–`S2825`) on $\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ for fixed $k \ge 3$.

## Evidence

Proved in `attacks/round31-argon/27-layer-hull-compression-k2-k3.md` (§5, Theorem 5.2).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X4.md`, under this card.

## History

- 2026-10-22 created in Round 31 Wave 2 by Agent 27.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X4.md`): Wrong. (1) reads $\binom nk\le0$ on the S2345 example: the proof replaces the Hilbert function of $\mathrm{Ov}_3$ by layer counts. (2) stands, with $I_+$ existential in its last bullet. |
- 2026-10-30 attacks/round35-repair/W3-D-report.md: clause 1 false (X4 Example E); S4066 is the display plus the off-layer term $h_{Y_{\mathrm{off}}}(k)$. Clause 2 stands, is S2820, S2821, S2824, S2825, and has no live user.
