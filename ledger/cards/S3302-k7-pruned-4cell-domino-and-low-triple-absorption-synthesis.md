---
id: S3302
kind: theorem
status: refuted
referees: []
title: "Fixed-k=7 Pruned 4-Cell Stratification: Shifted Cutoff e_cut=2, Zero-Crosstalk High-Hull 4-Cells, Domino Collapse, and Low-Triple Absorption (Round 31 Argon, Agent 48)"
tags:
  - dicke-states
  - fixed-k7
  - shifted-cutoff
  - domino-collapse
  - triple-absorption
  - wave4-synthesis
uses:
  - S2941
  - S2947
  - S2952
  - S2955
  - S3089
  - S3090
  - S3093
  - S3101
  - S3102
  - S3162
related:
  - S0023
  - S0622
  - S3103
proofs: [attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md]
superseded_by: S3640
statement_sha: d240abbcc9a459da
---

## Statement

At $k = 7$ with codimension threshold $c_* = 7 \log_2 n$ and lifted pairwise difference cutoff $e_{\mathrm{cut}} = 2$ (`S3093`, where $\lfloor(7 + 2 - 2)/2\rfloor \cdot 2 = 6 < 7$):

1. **Shifted-Cutoff 2–3 Forest Collapse at $e_{\mathrm{cut}} = 2$:** All pairs with $e_{\mathrm{diff}} \le 2$ (including all pairs in $H_{\le 2}$), all mixed 3-cells meeting $H_{\le 2}$, all tree-pivoted or horizontally fused pure-$H_{\ge 3}$ 3-cells in $F_{\le 2}$, and all pure-$H_{\ge 3}$ 3-cells with $\dim F_*(T, b) > T_*^{(2)} = O(\log n)$ are annihilated by $L_7$ at zero high-hull crosstalk.
2. **Zero-Crosstalk High-Dimension 4-Cell Elimination (`S2941`, `S2955`):** Every 4-cell parity hull with $\dim F_*(T_4, a_4) > T_*^{(4)} = \Theta(\log n)$ is annihilated by $L_7$ on $\mathrm{Ov}_4(H_{\ge 1}) \setminus \mathrm{Ov}_5(H_{\ge 1})$ at zero piece cost and zero crosstalk.
3. **Domino Collapse (`S2952`, `S3089`):** All Type $(2+2)$ 4-cells with pair-defect $\delta \ge 2$ ($\Delta \equiv 0$) or $\delta = 1$ (pair collapse), all Type $(2+1+1)$ 4-cells with $\delta_{13} \ge 2, e_{\mathrm{diff}}(l_1, l_2) \ne e_3$, and all edge-paired Type $(4)$ 4-cells in $F_{\le 2}$ collapse out of the 4-body remainder.
4. **Low-Triple Absorption of Realized Low 4-Cells (`S2947`, `S3162`):** Every $\Lambda_7^n$-realized 4-cell $T_4 \in \mathcal{N}_4^{\mathrm{real}}(H_{\ge 1})$ whose prefix triple $T_3$ satisfies $\dim A_{123} \le d_3^* = \Theta(\log n)$ is absorbed into the $\le \binom{M}{3}$ low triples $A_{123}$, contributing at most $\binom{M}{3} D_7(d_3^*) = O(M^3 \log^7 n) = o(\binom{n}{7})$ for all $M = o(n^{7/3}/\log n)$.

### Reference

`attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md`, Section 4, Theorem 4.1.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): (4) $O(M^3\log^7n)=o\binom n7$ fails at $M=n^{7/3}/\log n$; $H_{\le2}$ defined by codimension where S3093/S3102 use valuation

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-0203-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: clause 4 display false at $M=n^{7/3}/\log n$; clauses 1, 3 rest on Wrong cards; S3640 implies clause 2, S3641 is clause 4, S3651 remains of clause 3.
