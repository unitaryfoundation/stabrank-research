---
id: S3145
aliases: [S3145]
kind: theorem
title: "Sharpened hull-compressed Ov_3(H_deep) slicing at k in {3, 5, 7} and universal two-family reduction of S2708 at k = 3"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S0052, S2343, S2345, S2346, S2401, S2700, S2704, S2705, S2708, S2801, S2802, S2820, S2821, S2826, S3142, S3143, S3144, S3751, S3752]
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
tags: [dicke, third-layer, fifth-layer, seventh-layer, component-collapse, ov3, layer-hull]
superseded_by: S3963
statement_sha: 9e5e0072b4a6827f
---

## Statement

In the setting of `S2346`, `S2802`, and `S2826` with fixed $k \in \{3, 5, 7\}$, $e_{\mathrm{sh}} = 0$, $T_* = a_2 - 1 + \lceil 5k/2 \rceil = O(k \log n)$, $L = \{l \in [M] : \dim A_l \le T_*\}$, and $H_{\mathrm{deep}} = \{l \in [M] \setminus L : v_\varpi(c_l) \le -1\}$:

1. **(Zero-Crosstalk 3-Cell Pruning and Sharpened Hull Degree-Drop Slicing on $\mathrm{Ov}_3(H_{\mathrm{deep}})$):** By `S2802(2)`–`(3)`, every realized deep 3-cell $T \in \binom{H_{\mathrm{deep}}}{3}$ ($e_1 = e_2 > e_3$) has parity sub-hulls $F_*(T, a) = \mathrm{aff}(\Omega_{T,a}^\circ)$ ($a \in \{0, 1\}$) of dimension $d_*(T, a) \le T_*$ and full cell hull $F_*(T) = \mathrm{aff}(\Omega_T^\circ)$ of dimension $d_*(T) \le T_* + 1$, with
   $$|\Omega_T^\circ| \le |F_*(T) \cap \Lambda_k| \le \min\!\left(D_{k - r_1^*}\!\big(d_*(T)\big),\;\; D_{k - r_1^* - 1}\!\big(d_*(T)\big) + \frac{s_{\max}(F_*(T)) - 1}{k - r_1^*}\binom{d_*(T)}{k - r_1^* - 1}\right) \le D_k(T_* + 1).$$
   Moreover, for any hull-dimension cutoff $D_* \ge T_*$ on $\binom{H_{\mathrm{deep}}}{3} = \mathcal{T}_{\mathrm{lo}}(D_*) \sqcup \mathcal{T}_{\mathrm{hi}}(D_*)$, the `S2826(1)` slicing bound is sharpened to
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \sum_{T \in \mathcal{T}_{\mathrm{lo}}(D_*)} \min\!\left(D_{k - r_1}\!\big(d^{(k)}(A_T)\big),\;\; D_{k - r_1 - 1}\!\big(d^{(k)}(A_T)\big) + \frac{s_{\max}^{(k)}(A_T) - 1}{k - r_1}\binom{d^{(k)}(A_T)}{k - r_1 - 1},\;\; \frac{s_{\max}^{(k)}(A_T)}{k - r_1}\binom{|V_{\mathrm{var}}(A_T^{(k)})|}{k - r_1 - 1}\right) + h_{E_{\mathrm{hi}}(D_*)}(k).$$

2. **(Universal Free-Cone-Free Quadratic Collapse of the Four-Family Sum in `S2705` and `S2708` at $k = 3$):** At $k = 3$, for every triple $T \in \binom{H_{\mathrm{deep}}}{3}$ with $A_T \cap \Lambda_3 \ne \emptyset$, passing from $A_T$ to its 3-layer hull $A_T^{(3)} = \mathrm{aff}(A_T \cap \Lambda_3)$ forces $0 \notin A_T^{(3)}$ and $s_0(A_T^{(3)}) = 0$ identically (`S2820`), so the four-family $0 \in A_T$ vs. $0 \notin A_T$ bound in `S2705(2)` and `S2708` collapses unconditionally to
   $$|A_T \cap \Lambda_3| = |A_T^{(3)} \cap \Lambda_3| \le \min\!\left(D_2\!\big(d^{(3)}(A_T)\big) + \frac{s_{\max}^{(3)}(A_T) - 1}{3}\binom{d^{(3)}(A_T)}{2},\;\; \frac{s_{\max}^{(3)}(A_T)}{3}\binom{|V_{\mathrm{var}}(A_T^{(3)})|}{2}\right).$$
   Consequently, in `S2708`, if $\big|\mathcal{F}_{\mathrm{lo}}^{\max}(T_3)\big| D_3(T_3) + \sum_{T \in \mathcal{T}_{\mathrm{cov}}} \min\!\big(D_2(d^{(3)}(A_T)) + \frac{s_{\max}^{(3)}(A_T)-1}{3}\binom{d^{(3)}(A_T)}{2},\; \frac{s_{\max}^{(3)}(A_T)}{3}\binom{|V_{\mathrm{var}}(A_T^{(3)})|}{2}\big) \le (1 - \delta)\binom{n}{3}$ for some $\delta \in (0, 1]$, then $\chi(D^n_3) \ge \frac{\delta \binom{n}{3}}{D_3(a_2 + 7)} = \Omega_\delta(n^3 / \log^3 n)$.

## Description

Synthesizes `S2346`, `S2802`, `S2826`, `S2705`, and `S2708` with the hull degree-drop bounds (`S3140`–`S3144`), eliminating all pure 3-cells of parity-hull dimension $> T_*$, sharpening the `S2826(1)` coefficient from $(\frac{k-1}{2} + \frac{1}{k})s_{\max}^{(k)}$ to $\frac{s_{\max}^{(k)}-1}{k-r_1}$, and collapsing the 4-family sum of `S2708` at $k = 3$ to a single free-cone-free quadratic bound in $d^{(3)}(A_T)$.

## Evidence

Proved in `attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md` (§5, Theorem 5.2).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R17.md`, under this card.

## History

- 2026-10-22 created in Round 31 Wave 3 by Agent 43.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R17.md`): Wrong. (2): second term of the min needs $r_1=0$. Two points differing by a swap give $2\le2/3$; one point gives $1\le0$. "Consequently" inherits this. (1) holds for $r_1^*<k$. |
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: same replacement as S3142 where the card uses only those clauses; it is Wrong on its own account.
- 2026-10-30 attacks/round35-repair/W2-I-report.md: the minimum fails for $r_1 > 0$; true parts are S3959, S3963; slicing and "Consequently" have a real gap (off-layer points), no user, no successor.
