---
id: S3093
title: "Pruned Shifted-Cutoff Septic Dicke Reduction at k = 7 via Cutoff e_cut = 2"
kind: theorem
status: refuted
priority: high
tags: [dicke-state, stabilizer-rank, k7, septic-dicke-reduction, shifted-cutoff, shell-stratified-slicing]
uses: [S0001, S0041, S0164, S2142, S2260, S2422, S2643, S2669, S3085, S3086, S3087, S3089, S3090, S3921, S3922, S3750, S3923]
related: [S0023, S0351, S0622, S2149]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Prove the first explicit shifted-cutoff shell-stratified layer-slicing reduction for k = 7 by choosing e_cut = 2 so deg_{F_2}(P_{T, 4}) <= 6 < 7."}
superseded_by: S3934
statement_sha: ccc653be3fd3220a
---

## Statement

Let $n \ge 7$ and $k = 7$, and set the shifted cutoff exponent to $e_{\mathrm{cut}} = 2$ ($e_{\mathrm{sh}} = 3$, modulus $\varpi^{e_{\mathrm{cut}}+2} = \varpi^4 = -4$). For any exact Pauli-frame-aligned stabilizer decomposition $\ket{D_7^n} = \sum_{l \in L} c_l\tau_l(x)\ket{x}$ over $R = \mathbb{Z}[1/2, i]$, define the shell-3 hull parameter
$$T_*(2) := \max_{l \in L} \dim_{\mathbb{F}_2} \operatorname{span}_{\mathbb{F}_2}\!\left\{ v_{l'} - v_l : l' \in L \text{ with } A_l \cap A_{l'} \ne \varnothing \text{ and } e_{\mathrm{diff}}(l, l') \le 3 \right\}$$
and the degree-6 polynomial growth function
$$D_7(d) := \sum_{j=0}^{6} \binom{d}{j}.$$
Then:

1. **Septic Carry-Degree Extinction at $e_{\mathrm{cut}} = 2$:** Under the 2–3 Forest Component Collapse at cutoff $e_{\mathrm{cut}} = 2$ ($\tilde{c}_l = \varpi^2 c'_l \in R$), the binary polynomial $P_{T, 4}(x) \in \mathbb{F}_2[x_1, \dots, x_n]$ representing bit $b_2$ of $4\mathbf{1}_{\Lambda_7}(x) \pmod{\varpi^4 R}$ away from $\mathcal{E}_4^{\mathrm{pruned}}$ has algebraic degree
   $$\deg_{\mathbb{F}_2}(P_{T, 4}) \le \max_{0 \le j \le 2} 2^{2-j}(j+4) = \max(16 \text{ on } \deg 0\text{--}1,\; 6) = 6 < 7 = k.$$
   Specifically, for shifted pair excesses $e_{\mathrm{diff}} - 2 \le 1$ ($e_{\mathrm{diff}} \le 3$):
   - Shifted excess $1$ ($e_{\mathrm{diff}} = 3$, integer weight $2^0 = 1$, bit $b_2$ carry weight $2^2 = 4$): degree at most $4 \cdot 1 + 2 = 6$;
   - Shifted excess $0$ ($e_{\mathrm{diff}} = 2$, integer weight $2^1 = 2$, bit $b_1$ carry weight $2^1 = 2$): degree at most $2 \cdot 1 + 2 = 4 \le 6$;
   - Shifted excess $-1$ ($e_{\mathrm{diff}} = 1$, integer weight $2^2 = 4$, bit $b_0$ carry weight $2^0 = 1$): degree at most $1 \cdot 1 + 2 = 3 \le 6$;
   - Self-norm terms $\kappa_l(x) = 4|c'_l|^2 \mathbf{1}_{A_l}(x)$ are constant on $A_l$.
2. **Pruned Septic Layer-Slicing Inequality:**
   $$\binom{n}{7} \le |L| \cdot D_7\big(T_*(2)\big) + \sum_{F \in \mathcal{T}_{3,\mathrm{high}}(2)} D_7(\dim F) + h_{\mathcal{E}_4^{\mathrm{pruned}}}(7),$$
   where $\mathcal{E}_4^{\mathrm{pruned}}$ is the pruned shell-4 defect locus (with all pure 2-cells at $e_{\mathrm{diff}} \ge 5$, all tree-pivoted and horizontally fused 3-cell branch slices at $e_3 \ge 5$, all high-hull 3-cells at $e_3 \ge 3$ moved to $\mathcal{T}_{3,\mathrm{high}}(2)$ with zero crosstalk, and all component-linked Type $(2+2)$, Type $(2+1+1)$, and Type $(4)$ 4-cells eliminated).
3. **Conditional Superlinear Target at $k = 7$:** Whenever $T_*(2) = o(n)$ and $\sum_{F \in \mathcal{T}_{3,\mathrm{high}}(2)} D_7(\dim F) + h_{\mathcal{E}_4^{\mathrm{pruned}}}(7) \le (1 - \Omega(1))\binom{n}{7}$,
   $$|L| \ge \frac{\Omega(n^7)}{D_7(T_*(2))} = \omega(n).$$

## Proof Sketch

Apply Theorem `S3080` and Theorem `S3090` with $k = 7$ and $e_{\mathrm{cut}} = 2$. At $e_{\mathrm{cut}} = 2$, each pair cross-term with $e_{\mathrm{diff}}(l_1, l_2) \le 3$ has $\varpi$-adic valuation $4 + 2 - e_{\mathrm{diff}} = 6 - e_{\mathrm{diff}} \ge 3$, so its real part is an integer multiple of $2^{\lceil(3 - (e_{\mathrm{diff}}-2))/2\rceil}$. By Lucas' theorem (`S2142`), extracting bit $b_2$ (the $2^2 = 4$ binary place) from the sum of phase-polynomial terms of degree at most $2$ on each flat $A_l \cap A_{l'}$ yields an $\mathbb{F}_2$-polynomial of degree at most $2^2 \cdot 1 + 2 = 6 < 7$ restricted to the low-shell hull of dimension at most $T_*(2)$ inside $A_l$. Consequently each piece $A_l$ contributes at most $D_7(T_*(2))$ to the Layer-7 subspace dimension (`S2260`).

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Theorem S3093).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R15.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R15.md`): Wrong. CE-A at $k=7$ refutes clause 2. Clause 1's display is false: the max is 16, not 6; $4\cdot\mathbf 1\equiv0$ mod $\varpi^4$; S2668(2) stops at depth 2. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W2-H-report.md: Wrong by CE-A at $k=7$; carry degree false; $H_{\ge3}$ pairs with $a_\#+24$; S3934 is a conditional $n^{7/3}$ bound.
