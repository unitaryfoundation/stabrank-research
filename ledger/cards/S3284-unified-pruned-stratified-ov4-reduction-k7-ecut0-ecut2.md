---
id: S3284
kind: theorem
status: refuted
referees: []
title: Unified Pruned Stratified 4-Overlap Reduction at k = 7 Combining e_cut in {0, 2} 2-3 Forest Collapse and Domino Pruning
tags:
  - dicke-state
  - stabilizer-rank
  - overlap-4
  - overlap-5
  - shifted-cutoff
  - domino-pairing
  - k7
uses:
  - S2140
  - S2943
  - S2947
  - S2952
  - S3088
  - S3089
  - S3090
  - S3093
  - S3100
  - S3101
  - S3102
  - S3280
  - S3281
  - S3282
proofs: [attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md]
superseded_by: S3640
statement_sha: 211e23d81b8d134f
---

# S3284: Unified Pruned Stratified 4-Overlap Reduction at $k = 7$ Combining $e_{\mathrm{cut}} \in \{0, 2\}$ 2–3 Forest Collapse and Domino Pruning

## Statement

Let $k = 7$, fix $e_{\mathrm{cut}} \in \{0, 2\}$, and set $T_*^{(4)} := a_N + 25 + e_{\mathrm{cut}} = O(\log n)$, $T_*^{\mathrm{sub}} := T_*^{(4)} + 3 = O(\log n)$, and $d_3^* := T_*^{\mathrm{sub}} + 2\Delta d = O(\log n)$. For any hyperplane family $H$ of size $M$ in $\mathbb{R}^n$ with $2\sum_{l \in H} c_l i^{\lambda_l(x)} = 1$ on $\Lambda_7 \setminus \operatorname{ supp }(R)$:

1. **Unconditional Polylogarithmic Upgrade of `S3093` at $e_{\mathrm{cut}} = 2$**:
   Because $v_3(7) = 0$ (`S3100`), the abstract threshold $T_*(2)$ in `S3093` is unconditionally bounded by $T_*^{(2)}(2) = a_N + 24 \le 7\lceil \log_2 n \rceil + 24 = O(\log n)$ for all 2-cells and 3-cells (which collapse deterministically into a $2$–$3$ forest of 2-adic depth $\le 2$ by `S3088` and `S3090`) and by $T_*^{(4)}(2) = a_N + 27 = O(\log n)$ for all 4-cells, with $D_7(d_3^*) = \Theta((\log n)^3)$ (`S2140`).

2. **Exact Pruning of $\operatorname{Ov}_4(H_{\mathrm{deep}}) \setminus \operatorname{Ov}_5(H_{\mathrm{deep}})$ to $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})$**:
   At total weight-7 closure cost $\le (M + \binom{M}{2} + \binom{M}{2}(M-2) + 2\binom{M}{3}) D_7(d_3^*) = O(M^3 (\log n)^3)$, all cells of overlap $\mu \le 3$ and all 4-cell slices on $\operatorname{Ov}_4(H_{\mathrm{deep}}) \setminus \operatorname{Ov}_5(H_{\mathrm{deep}})$ are eliminated **except** those surviving into the **Pruned Non-Hub Stratified 4-Overlap / 5-Overlap Remainder** $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})$, where a 4-cell slice $\Omega_{Q, a}^\circ$ survives only if all four conditions hold simultaneously:
   - (i) **Ambient-Low**: $\dim A_{Q, a} \le T_*^{(4)}$ (so $\dim A_{1234} \le T_*^{\mathrm{sub}}$ by `S3280` and `S3281(1)`);
   - (ii) **High Intermediate Pairs & Triples**: $\dim A_{ij} > d_2^*$ for all $\{i,j\} \subset Q$ and $\dim A_{ijk} > d_3^*$ for all $\{i,j,k\} \subset Q$ (`S2947(2)`, `S3281(3)`), so $Q \setminus \{i,j,k\} \subset L_{T_*^{\mathrm{sub}}}(A_{ijk})$;
   - (iii) **Non-Hub-Regular Intermediate Pairs**: $A_{ij} \notin \mathcal{P}_{\mathrm{hub}}$ for all $6$ pairs $\{i,j\} \subset Q$ (`S3282(1)`);
   - (iv) **Coupled Non-Domino Shell Partition**: $Q$ is neither an uncoupled Type $(2+1+1)$ quadruple with $e_{\mathrm{diff}}(l_1, l_2) \ne e_3$ (`S2943(3)`, `S3089(2)`) nor a domino-paired Type $(2+2)$ or Type $(4)$ quadruple (`S2952`, `S3089(1),(3)`); moreover, at $e_{\mathrm{cut}} = 2$, Type $(1+1+1+1)$ is completely vacuous (`S3089(4)`).

3. **Master Pruned Rank Inequality**:
   $$\binom{n}{7} \le \operatorname{rk}(R) + O\bigl(M^3 (\log n)^3\bigr) + \bigl|\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})\bigr|.$$

## Proof Sketch

Unifies `S3101`–`S3102` ($e_{\mathrm{cut}}=0$), `S3088`–`S3093` ($e_{\mathrm{cut}}=2$), `S2943(3)`, `S2952`, `S3280`, `S3281`, and `S3282`. See Theorem 5.1 of `attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md`.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): $T_*(2)$ misread as a closure threshold; $D_7(d)=\Theta(d^3)$ "by S2140" false; coexistence of four mechanisms never checked

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-0203-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: budget is $M^3(\log n)^7$ by S0041; clause 1, hub and $e_{\mathrm{cut}}=2$ conditions dropped; domino survives only as S3651.
