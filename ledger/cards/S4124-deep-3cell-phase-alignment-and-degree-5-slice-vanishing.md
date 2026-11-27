---
id: S4124
aliases: [S4124]
kind: theorem
title: Phase alignment on flats inside deep 3-cells and degree-5 Reed-Muller slice vanishing
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S2240, S2342, S4171]
assumes: []
concludes: []
related: [S2800, S2108, S2401, S2420, S2421]
proofs: [attacks/round31-argon/26-point-anchored-hyperplane-ov3.md, attacks/round36-referee/referee-N07.md, attacks/round36-referee/Z5-note.md#s4124]
referees: [attacks/round37-referee/referee-R32.md]
superseded_by:
tags: [k-general, carry, 2-adic, affine-slices, reed-muller, ov3, successor, round36]
lean:
statement_sha: 86334667690e401a
---

## Statement

In the setting of [[S2240]], with every $l \in H_{\mathrm{deep}}$ $\varpi^3$-normalized via [[S2342]](1), so that $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ and $\tau_l = i^{\tilde{\lambda}_l}(-1)^{\tilde{q}_l}$ on $A_l$ with $\tilde{\lambda}_l : A_l \to \{0, 1\}$ affine and $\tilde{q}_l : A_l \to \mathbb{F}_2$ quadratic, let $T = \{l_1, l_2, l_3\} \subseteq H_{\mathrm{deep}}$ have depths $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$, put $\delta := e_1 - e_3$, and let $W \subseteq C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ be an affine flat of dimension $d_0 \ge 1$. Put $b := \mathbf{1}_{\delta = 1}$, $L_3 := \tilde{\lambda}_{l_3} \oplus \tilde{\lambda}_{l_1}$ and $W_a := \{x \in W : L_3(x) = a\}$. Then:

1. **(Phase Alignment):** $\tilde{\lambda}_{l_1} \oplus \tilde{\lambda}_{l_2} \equiv b$ on all of $W$, and on $W$
   $$\frac{\tau_{l_2}}{\tau_{l_1}} = i^b(-1)^{\hat{q}_{12}}, \qquad \frac{\tau_{l_3}}{\tau_{l_1}} = i^{L_3}(-1)^{\hat{q}_{13}}, \qquad \hat{q}_{12} := \tilde{q}_{l_2} + \tilde{q}_{l_1} + b\tilde{\lambda}_{l_1}, \quad \hat{q}_{13} := \tilde{q}_{l_3} + \tilde{q}_{l_1} + L_3\tilde{\lambda}_{l_1},$$
   with $\hat{q}_{12}, \hat{q}_{13}$ of $\mathbb{F}_2$-degree at most $2$. Each non-empty $W_a$ is an affine flat of dimension at least $d_0 - 1$, and on it the ratios $\tau_{l_r}/\tau_{l_1}$ are real up to constants in $\mu_4$.
2. **(Degree 5 on Full High Cells):** Suppose moreover $W \subseteq C_T^H \setminus U_{\le T_*}$, and put $g_T^H := \sum_{r=1}^3 c_{l_r}\tau_{l_r}$. Then $g_T^H = \mathbf{1}_{\Lambda_k}$ on $W$, and the indicator $P_T^{\ne 0}$ of $\{x \in W : g_T^H(x) \ne 0\} = W \cap \Lambda_k$ is a Boolean function of $(\hat{q}_{12}, L_3, \hat{q}_{13})$, so $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) \le 5$ for every $\delta \ge 1$.
3. **(Slice Vanishing):** In the setting of (2), if $2^{d_0 - 5} > D_k(d_0)$, with $D_k$ as in [[S0041]], then $W \cap \Lambda_k = \emptyset$ and $g_T^H \equiv 0$ on $W$. This holds for all $d_0 \ge 14$ at $k = 3$ and all $d_0 \ge 20$ at $k = 5$.

## Description

Successor of S2800, stating what stands, in the route's setting.

What was wrong in S2800 (`attacks/round36-referee/referee-N07.md`):

1. The setting. The card took $f|_{\Lambda_k} = \delta_{0^n}$ in a tower form that no card defines. Example E4: the deep chain for $\delta_{0^n}$, $k = 3$, $n = 18$, has a gap-1 3-cell flat with $f \equiv 0$ that meets $\Lambda_k \setminus \{0^n\}$. Route 26 Theorem 1.1 has target $\mathbf{1}_{\Lambda_k}$ and $\varpi$-adic depth, and that is the setting here.
2. Sealed $D_k$ summed $j \le k - 1$, against S0041, S2420. Here it is S0041's. So the numeric ranges change: $d_0 \ge 14$ and $d_0 \ge 20$, not $12$ and $18$. The route's $d_0 \ge 19$ at $k = 5$ is also off: $D_5(19) = 16664 > 2^{14}$.
3. The depth bound $a_{\max}(V_{W_a}) \le e_{\mathrm{sh}} + 2$ with $e_{\mathrm{sh}} = \max(0, T_* - e_3)$, the single-parity claim from S2403, and display (3), with $2^{-\delta}$ and $(-1)^{L_3}$, are not carried over. None is proved as sealed.
4. Degree. The sealed bound was $6$ at $\delta = 1$ and $5$ at $\delta \ge 2$. The bound $5$ holds at every $\delta$.

Clause 1 needs only S2240(1) and $e_1 \ge e_{\mathrm{sh}} + 2$, and holds at all points of $W$, not only on $\Lambda_k$, because the target here is an exact decomposition. The proof does not use S2401, whose clause 4(b) is refuted, or S2420, whose clause 2 is refuted; the layer-section bound is S0065 Lemma 2.1.

## Evidence

- `attacks/round36-referee/Z5-note.md`, section S4124.
- `attacks/round31-argon/26-point-anchored-hyperplane-ov3.md` section 1, Theorem 1.1(2)-(3).
- `attacks/round36-referee/referee-N07.md`, "Clauses that stand" and example E4.

## History

- 2026-10-30 created in round 36 by agent Z5, successor of S2800.
- 2026-10-30 Created in round 36 as successor of S2800, in the route setting with target the layer indicator; attacks/round36-referee/Z5-report.md.
- 2026-10-30 The layer-section bound is Lemma 2.1, S4171(1); attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R32.md`): Correct. Mod $\varpi^2$ reduction gives $b$, the identity $i^{\lambda'-\lambda}=i^s(-1)^{s\lambda}$ the ratios, degrees $2+1+2$ give $5$, S4171(1) the slice bound. Numerics $D_3(14)=470$, $D_5(20)=21700$ checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
