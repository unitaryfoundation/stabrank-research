---
id: S3281
kind: theorem
status: deprecated
referees: []
title: Subflat Low-Dimension Promotion and Classification of Ambient-Low 4-Cells on High Pairs and High Triples
tags:
  - dicke-state
  - stabilizer-rank
  - overlap-4
  - subflat-promotion
  - k7
uses:
  - S2140
  - S2943
  - S2947
  - S3002
  - S3280
proofs: [attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md]
superseded_by: S3641
statement_sha: 683c33ffbd72c9f6
---

# S3281: Subflat Low-Dimension Promotion and Classification of Ambient-Low 4-Cells on High Pairs and High Triples

## Statement

Let $T_*^{\mathrm{sub}} := T_*^{(4)} + 3 = O(\log n)$ (and $T_*^{\mathrm{sub, cpl}} := T_*^{(4)} + 2$ on active coupled fibres where `S2943(2)` gives $r_Q \le 2$). Let $\Omega_{Q, a}^\circ \subseteq C_Q^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}}$ ($Q = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$) be any surviving **ambient-low** 4-cell slice ($\dim A_{Q, a} \le T_*^{(4)}$) after applying `S3280`. Then:

1. **Ambient 4-Intersection Dimension Bound**:
   The ambient 4-intersection flat $A_{1234} = \bigcap_{r=1}^4 A_{l_r}$ has dimension
   $$\dim A_{1234} = \dim A_{Q, a} + r_Q \le T_*^{(4)} + 3 = T_*^{\mathrm{sub}} \qquad (\text{and } \le T_*^{(4)} + 2 \text{ on coupled fibres}).$$

2. **Direct Subflat-Low Promotion on Every High-Dimension Triple Flat $A_{123}$**:
   For any ordering $Q = \{l_1, l_2, l_3, l_4\}$ such that $A_{123} := A_{l_1} \cap A_{l_2} \cap A_{l_3}$ satisfies $\dim A_{123} > T_*^{\mathrm{sub}}$, we have $l_1, l_2, l_3 \in F_{\mathrm{full}}^{\mathrm{deep}}(A_{123})$ while $l_4 \in H_{\mathrm{deep}} \setminus F_{\mathrm{full}}^{\mathrm{deep}}(A_{123})$ satisfies $\dim(A_{l_4} \cap A_{123}) = \dim A_{1234} \le T_*^{\mathrm{sub}}$. Thus $l_4 \in L_{T_*^{\mathrm{sub}}}(A_{123})$ is promoted into the subflat-low sector of $A_{123}$, and
   $$\Omega_{Q, a}^\circ \subseteq C_Q^{\mathrm{deep}} \subseteq U_{\le T_*^{\mathrm{sub}}}(A_{123}) := \bigcup_{l \in L_{T_*^{\mathrm{sub}}}(A_{123})} (A_l \cap A_{123} \cap \Lambda_k).$$

3. **Two-Way Classification on Every High-Dimension Pair Flat $A_{12}$**:
   For any triple-flat cutoff $d_3^* \ge T_*^{\mathrm{sub}}$ ($d_3^* = O(\log n)$) and any high-dimension pair flat $A_{12} = A_{l_1} \cap A_{l_2}$ ($\dim A_{12} > d_2^* \ge d_3^*$):
   - **Case A (Low-Triple Absorption, `S2947(2)`)**: If $\min(\dim A_{123}, \dim A_{124}) \le d_3^*$, then $\Omega_{Q, a}^\circ$ is absorbed into the global low-dimension triple union $\bigcup_{\dim A_{ijk} \le d_3^*} (A_{ijk} \cap \Lambda_k)$ at total weight-$k$ cost $\le \binom{M}{3} D_k(d_3^*) = O(M^3 (\log n)^{\lfloor k/2 \rfloor})$.
   - **Case B (High-Triple Subflat-Low Promotion)**: If $\min(\dim A_{123}, \dim A_{124}) > d_3^*$, then $\Omega_{Q, a}^\circ \subseteq U_{\le T_*^{\mathrm{sub}}}(A_{123}) \cap U_{\le T_*^{\mathrm{sub}}}(A_{124})$ is simultaneously promoted into the subflat-low sector on both high-dimension triple flats $A_{123}$ and $A_{124}$.

## Proof Sketch

Extends `S3002` from 3-cells on high pairs to 4-cells on high triples and high pairs using $\operatorname{codim}_{A_{1234}}(A_{Q, a}) = r_Q \le 3$. See Theorem 2.1 of `attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): verdict Gap: dimension bookkeeping fine; "+2" rests on a misreading of S2943(2); cost uses the false $D_k$
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: (1),(2) are two lines of dimension count, the coupled-fibre bound misreads S2943(2), (3) cost false; remark in S3641.
