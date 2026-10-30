---
id: S3091
title: "Pruned Shell-Stratified Quintic Dicke Reduction at k = 5"
kind: theorem
status: refuted
priority: high
tags: [dicke-state, stabilizer-rank, k5, quintic-dicke-reduction, shell-stratified-slicing, component-collapse]
uses: [S0001, S0041, S0164, S2142, S2260, S2422, S2643, S2669, S2670, S3085, S3086, S3087, S3089, S3090, S3921, S3922, S3750, S3923]
related: [S0023, S0351, S0622, S2149]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Specialize the master pruned shifted-cutoff 2-3 forest layer-slicing theorem to k = 5 at e_cut = 0, strictly sharpening S2670."}
superseded_by: S3932
statement_sha: 4b7821d0b99687cd
---

## Statement

Let $n \ge 5$ and $k = 5$, and set $e_{\mathrm{cut}} = 0$ ($e_{\mathrm{sh}} = 1$). For any exact Pauli-frame-aligned stabilizer decomposition $\ket{D_5^n} = \sum_{l \in L} c_l\tau_l(x)\ket{x}$ over $R = \mathbb{Z}[1/2, i]$, define the shell-1 hull parameter
$$T_*(0) = \max_{l \in L} \dim_{\mathbb{F}_2} \operatorname{span}_{\mathbb{F}_2}\!\left\{ v_{l'} - v_l : l' \in L \text{ with } A_l \cap A_{l'} \ne \varnothing \text{ and } e_{\mathrm{diff}}(l, l') \le 1 \right\}$$
and the quartic polynomial growth function
$$D_5(d) = \sum_{j=0}^{4} \binom{d}{j} = 1 + d + \binom{d}{2} + \binom{d}{3} + \binom{d}{4}.$$
Then:

1. **Exact Quintic Degree Extinction Away From $\mathcal{E}_2^{\mathrm{pruned}}$:** On $\mathbb{F}_2^n \setminus (\mathcal{E}_2^{\mathrm{pruned}} \cup \bigcup_{F \in \mathcal{T}_{3,\mathrm{high}}} F)$, the shifted-and-collapsed truncated binary polynomial $P_{T, 2}(x)$ has algebraic degree $\deg_{\mathbb{F}_2}(P_{T, 2}) \le 4 < 5$, and its restriction to each piece support $A_l$ lies in a subspace of dimension at most $T_*(0)$ and therefore spans a Layer-5 subspace of dimension at most $D_5(T_*(0))$.
2. **Pruned Quintic Layer-Slicing Inequality:**
   $$\binom{n}{5} \le |L| \cdot D_5\big(T_*(0)\big) + \sum_{F \in \mathcal{T}_{3,\mathrm{high}}} D_5(\dim F) + h_{\mathcal{E}_2^{\mathrm{pruned}}}(5),$$
   where $\mathcal{E}_2^{\mathrm{pruned}}$ excludes:
   - All pure 2-cells with $e_{\mathrm{diff}}(l_1, l_2) \ge 3$ (`S2643`);
   - All tree-pivoted and horizontally fused 3-cell branch slices with $e_1 = e_2 > e_3 \ge 3$ across all four branches $b \in \{1, 2, 3, 4\}$ (`S3085`, `S3086`);
   - All high-hull residual 3-cells ($\dim F > T_*(0)$, moved into $\mathcal{T}_{3,\mathrm{high}}$ with zero crosstalk via single rank-1 pieces whenever $e_3 \ge 3$, `S3087`);
   - All component-linked Type $(2+2)$ ($\delta \ge 2$), Type $(2+1+1)$ ($\delta_{13} \ge 2, e_{\mathrm{diff}}(l_1, l_2) \ne e_3$), and component-paired Type $(4)$ 4-cells (`S3089`).
3. **Conditional Superlinear Target at $k = 5$:** Whenever $T_*(0) = o(n)$ and $\sum_{F \in \mathcal{T}_{3,\mathrm{high}}} D_5(\dim F) + h_{\mathcal{E}_2^{\mathrm{pruned}}}(5) \le (1 - \Omega(1))\binom{n}{5}$, the stabilizer rank of $\ket{D_5^n}$ satisfies
   $$|L| \ge \frac{\Omega(n^5)}{D_5(T_*(0))} = \omega(n).$$

## Proof Sketch

Apply Theorem `S3090` with $k = 5$ and $e_{\mathrm{cut}} = 0$. By Theorem `S3080`(2), $\deg_{\mathbb{F}_2}(P_{T, 2}) \le 0 + 4 = 4 = k - 1$, so every collapsed piece contributes at most $D_5(T_*(0))$ to the Layer-5 subspace dimension (`S2670`).

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Theorem S3091).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R15.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R15.md`): Wrong. CE-A at $k=5$ refutes clause 2. Clause 1 (each piece spans at most $D_5(T_*(0))$) is nowhere in the route, whose Theorem 11.2 uses the threshold $a_2+12$. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W2-H-report.md: Wrong by CE-A at $k=5$; clause 1 unsourced; S3932 gives the conditional bound $\Omega_\delta(n^5)$, no settling claim carried.
