---
id: S2782
aliases: [S2782]
kind: theorem
title: Point-anchored hybrid Sinha-Lovitz and Reed-Muller punctured-cell obstruction theorem
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0041, S0100, S2303, S2780, S2781, S3805, S3806, S4090, S4103, S4262]
assumes: []
concludes: []
related: [S0023, S0045, S0338, S0351, S0622, S1125, S2149, S2422, S2486, S2783, S2784]
proofs: [attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N10.md]
superseded_by:
tags: [sinha-lovitz, reed-muller, punctured-flat, kraft-slicing, Dicke, outside-layer, round31]
statement_sha: 977444ce80879696
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 1$), fix $T_* \ge k$, and set $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = [M] \setminus L$, and $U_{\le T_*} = \bigcup_{l \in L} A_l$. For any non-empty $T \subseteq H$, define the hybrid uncertainty exponent
$$b^*(T) := \begin{cases} 0 & \text{if } |T| = 1, \\ 2 & \text{if } |T| = 2, \\ \min\big(2(\rho_T - 1) + \tilde{r}_\lambda(T),\; 12\sqrt{\rho_T\log_2(2\rho_T)}\big) \le \min\big(3(|T|-1),\; 12\sqrt{|T|\log_2(2|T|)}\big) & \text{if } |T| \ge 3, \end{cases}$$
and integer thresholds $d_{\mathrm{SL-RM}}(T, k) := \min\{d_0 \in \mathbb{N} : 2^{d_0 - b^*(T)} > D_k(d_0)\}$ and $d^+_{\mathrm{SL-RM}}(T, k) := \min\{d_0 \in \mathbb{N} : 2^{d_0 - b^*(T) - 1} > D_k(d_0)\}$. Suppose $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ and fix any anchor point $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$. Partition $\{l \in H \setminus T : B_l := A_T \cap A_l \ne \emptyset\} = S_{\mathrm{low}} \sqcup S_{\mathrm{high}}$, and let $F := \bigcap_{l \in S_{\mathrm{low}}} H_l(x_0) \subseteq A_T$ ($x_0 \in F \cap \Lambda_k$, $r_{\mathrm{low}} := \mathrm{codim}_{A_T}(F) \le |S_{\mathrm{low}}|$, $d' := \dim F = \dim A_T - r_{\mathrm{low}}$) be a point-anchored hyperplane slice (`S2483`) avoiding $\bigcup_{l \in S_{\mathrm{low}}} B_l$. Then:
1. **(Impossibility of Unpunctured Point-Anchored $d_0$-Subflats for $d_0 \ge d_{\mathrm{SL-RM}}(T, k)$):** No affine subflat $W \subseteq C_T^H \setminus U_{\le T_*}$ of dimension $d_0 \ge d_{\mathrm{SL-RM}}(T, k)$ can satisfy $W \cap \Lambda_k \ne \emptyset$. Consequently, if $d' > d_{\mathrm{SL-RM}}(T, k)$, then by `S2780` the remaining punctures $S_{\mathrm{high}} \cup L$ on $F$ must satisfy
   $$\sum_{l \in S_{\mathrm{high}} \cup L : B_l \cap F \ne \emptyset} 2^{-\mathrm{codim}_F(B_l \cap F)} \ge \frac{\big|F \cap \big(\bigcup_{l \in S_{\mathrm{high}}} B_l \cup U_{\le T_*}\big)\big|}{|F|} > 2^{-d_{\mathrm{SL-RM}}(T, k)}.$$
2. **(Sharpened Direct-$F$ Support Lower Bound):** Whenever $d' = \dim F \ge d^+_{\mathrm{SL-RM}}(T, k)$,
   $$\sum_{l \in S_{\mathrm{high}} \cup L : B_l \cap F \ne \emptyset} 2^{-\mathrm{codim}_F(B_l \cap F)} \ge \frac{\big|F \cap \big(\bigcup_{l \in S_{\mathrm{high}}} B_l \cup U_{\le T_*}\big)\big|}{|F|} \ge 2^{-b^*(T)} - \frac{D_k(d')}{2^{d'}} > 2^{-b^*(T) - 1}.$$
3. **(Forced Low-Codimension Cut Rank $r_{\mathrm{low}}(T, c_*) \ge k_0 + 1$):** For any integer $k_0 \ge 0$ and $c_* := \lceil b^*(T) \rceil + k_0 + \lceil\log_2(2|H \setminus T| + 1)\rceil + 1$ with $S_{\mathrm{low}}(T, c_*) = \{l \in H \setminus T : 1 \le \mathrm{codim}_{A_T}(B_l) \le c_*\}$, if
   $$\dim A_T \ge \max\Big(T_* + \lceil b^*(T) \rceil + k_0 + \lceil \log_2(2|L| + 1) \rceil + 2,\; k_0 + d^+_{\mathrm{SL-RM}}(T, k)\Big),$$
   then every point-anchored slice $F = \bigcap_{l \in S_{\mathrm{low}}(T, c_*)} H_l(x_0) \subseteq A_T$ satisfies $|S_{\mathrm{low}}(T, c_*)| \ge r_{\mathrm{low}}(T, c_*) = \mathrm{codim}_{A_T}(F) \ge k_0 + 1$.

## Description

Unifies the Local Single-Flat Sinha–Lovitz Uncertainty Bound (`S2545`), Relative-Phase Reed–Muller Degree Bound (`S2781`), Point-Anchored Hyperplane Elimination (`S2483`), and Point-Anchored Grassmannian Slicing (`S2780`). Anchoring at $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ guarantees $x_0 \in F \cap \Lambda_k$ ($g_T^H(x_0) = 1 \ne 0$) while wiping out 100% of $S_{\mathrm{low}}$, forcing the remaining high-codimension punctures $S_{\mathrm{high}} \cup L$ to cover at least a fraction $2^{-b^*(T)} - D_k(\dim F) 2^{-\dim F} > 2^{-b^*(T)-1}$ of $F$.

## Evidence

- Proved in `attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md` Section 3 (Theorem 3.2).
- Thresholds and slice existence verified in `scripts/r31_25_local_sl_kraft_slicing_verify.py`.

## History

- 2026-10-22: Created in Round 31 Wave 2 (Branch `argon`) by Agent 25.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: route 25 Thm 3.2(3), anchored at $x_0$, bound $\ge c_l-r_{\mathrm{low}}$ on meeting punctures.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N10.md`): Minor. Two omitted steps repaired: the threshold set is upward closed ($D_k(d+1)\le2D_k(d)$), and the exponent descends to subflats. Table values checked by hand. |
- 2026-10-30 attacks/round36-referee/Z2-report.md: uses S2420(1) on $W$ and $F$, which stands, so re-pointed to S4090; S2421 not invoked (attacks/round36-referee/referee-N10.md).
- 2026-10-30 Uses the support bound on a flat, now S4103(3)(a). See attacks/round36-referee/Z3-report.md.
- 2026-10-30 attacks/round36-referee/Z7-report.md: not invoked directly (attacks/round36-referee/referee-N10.md); S2781 carries the degree.
- 2026-10-31 The route's table names the atom bound for $b^*(2)=2$, now S4262(1); see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
