---
id: S3102
aliases: [S3102]
kind: theorem
title: "Shifted-cutoff and shell-stratified zero-crosstalk 3-cell elimination at k = 7"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0047, S0052, S0065, S0425, S2240, S2241, S2343, S2344, S2400, S2401, S2640, S2642, S2643, S2660, S2663, S2664, S2665, S2668, S2669, S2800, S2801, S2805, S3100, S3101]
assumes: []
concludes: []
related: [S0622, S0023]
proofs: [attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md]
tags: [dicke-layer, k-7, shifted-cutoff, shell-stratified, zero-crosstalk, carry-degree]
superseded_by: S3907
statement_sha: 37b708c691628b06
---

## Statement

Let $k = 7$ and $n \ge 14$. For any exact stabilizer decomposition $\mathbf{1}_{\Lambda_7} = \sum_{l \in I} c_l \phi_l$ of rank $M = |I|$ (after whole-sum scale reduction into $R[\varpi^{-1}]$) and any dimension threshold $T$, set $L = \{l \in I : \dim A_l \le T\}$, $H = I \setminus L$, and $H_{\ge s} = \{l \in H : -v_\varpi(c_l) \ge s\}$.

1. **Shell-Stratified Zero-Crosstalk Slicing at Depth $2$ (`S2669` + `S2802`):**
   Set $T_* = \lceil \log_2 \binom{n}{7} \rceil + 17$. Under Top-Shell Valuation Induction (`S2669`) combined with Zero-Crosstalk 3-Cell Residual Pruning (`S2802`), all high-dimension 3-cells ($\dim F_*(T, a) > T_*$) in $\mathcal{E}_2 \setminus \mathrm{Ov}_4(H_{\ge 1})$ are eliminated at zero piece cost, every active low-dimension 3-cell requires an equal-valuation leader pair $l_1, l_2 \in H_{\ge 3}$ ($-v_\varpi(c_{l_1}) = -v_\varpi(c_{l_2}) \ge 3$) and a third piece $l_3 \in H_{\ge 1}$, and the remaining 4-overlap obstruction is restricted to the **shell-stratified 4-overlap locus**
   $$\mathcal{E}_4^{\mathrm{strat}}(H) := \big(\mathrm{Ov}_2(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})\big) \setminus U_{\le T_*},$$
   giving the unconditional inequality
   $$\binom{n}{7} \le \left(|L| + 2\binom{|H_{\ge 3}|}{2}|H_{\ge 1}|\right) D_7(T_*) + h_{\mathcal{E}_4^{\mathrm{strat}}(H)}(7).$$

2. **Shifted-Cutoff Zero-Crosstalk Slicing at $e_{\mathrm{cut}} = 2$ (`S2643` + `S2668` + `S2802`):**
   Set $T_*^{(2)} = \lceil \log_2 \binom{n}{7} \rceil + 24$. Under Shifted-Cutoff Component Collapse (`S2643` at $e_{\mathrm{cut}} = 2$), all pieces in $H_{\le 2}$ are untouched, the replaced high web $\widetilde{G}_H^{(2)}$ has coefficients in $\varpi^{-4} R$ (whose modulo-$\varpi$ carry polynomial has $\mathbb{F}_2$-degree $\le 4 + 2 = 6 < 7$ by `S2668`), every mixed 3-cell involving at least one piece of $H_{\le 2}$ has exact discrepancy zero ($\Delta_T^{(2)} \equiv 0$), and zero-crosstalk pruning (`S2802`) eliminates all high-dimension pure-$H_{\ge 3}$ 3-cells at zero piece cost, yielding
   $$\binom{n}{7} \le \left(|L| + 2\binom{|H_{\ge 3}|}{3}\right) D_7\!\big(T_*^{(2)}\big) + h_{\mathcal{E}_4^{\mathrm{cut}}(H)}(7),$$
   where
   $$\mathcal{E}_4^{\mathrm{cut}}(H) := \big(\mathrm{Ov}_3(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})\big) \setminus U_{\le T_*^{(2)}} \subseteq \mathcal{E}_4^{\mathrm{strat}}(H).$$

## Description

Combines `S2669` (Top-Shell Valuation Induction) and `S2643` (Shifted-Cutoff Component Collapse at $e_{\mathrm{cut}} = 2$) with `S2802` (Zero-Crosstalk 3-Cell Pruning) at $k = 7$. Highlights why $k = 7$ is the exact threshold at which the depth-4 carry polynomial of `S2643` ($e_{\mathrm{cut}} = 2$) has $\mathbb{F}_2$-degree $\le 6 < k$, and restricts the residual 4-overlap obstruction to points lying simultaneously in $\mathrm{Ov}_4(H_{\ge 1})$ and $\mathrm{Ov}_2(H_{\ge 3})$ (or $\mathrm{Ov}_3(H_{\ge 3})$ under `S2643`).

## Evidence

Proved in `attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md` (Section 4, Theorem 4.1).

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R16.md`): Overclaimed. "Any threshold $T$" is false (2-point flats, $T=0$); proved only at $T=T_*$, $T_*^{(2)}$ with Hilbert $h$, by repair via route 26 Thm 3.1. Route's $\Delta_T$ step and S2668 citation fail. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: Overclaimed; Any $T$ false, route's step fails, repaired at $T\ge24$, $T\ge31$ with Hilbert $h$ above the layer; successors S3907, S3908; carry-degree clause dropped.
- 2026-10-30 attacks/round35-repair/W2-L-report.md: route 41 line 241 has the phase lock via S2241, S2401, so S2641 leaves `uses`.
