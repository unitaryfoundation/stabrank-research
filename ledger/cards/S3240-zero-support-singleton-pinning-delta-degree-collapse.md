---
id: S3240
aliases: [S3240]
kind: lemma
title: "Zero-support singleton pinning and point-indicator Kronecker delta degree collapse on unpunctured subflats"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S2142, S2620, S2621, S2760, S2761]
assumes: []
concludes: []
related: [S0351, S0622, S2149, S2762, S2763, S3241]
proofs: [attacks/round31-argon/48-computational-wave3-chained-pipeline.md]
referees: [attacks/round35-repair/referee-R20.md]
tags: [zero-support-subflat, singleton-pinning, kronecker-delta, polynomial-degree, reed-muller, round31, wave3]
statement_sha: ee2953910c1540a3
---

## Statement

In the setting of [[S2761]] and [[S2621]], let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$ ($n > k \ge 2$), fix a dimension threshold $T_* \ge k$, and let $C_T^H \setminus U_{\le T_*}$ be an active cell of $H = \{l \in [M] : \dim A_l > T_*\}$ inside $A_T = \bigcap_{l \in T} A_l = x_0 + V_T$ ($m = |T| \ge 1$) anchored at $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ with $S_0 := \operatorname{supp}(x_0) \in \binom{[n]}{k}$. Let $E_{\ker}^{(0)}(x_0) := x_0 + V_T^{(0)}(x_0)$ where $V_T^{(0)}(x_0) = V_T \cap \ker(\pi_{S_0})$ ($\dim E_{\ker}^{(0)}(x_0) \ge \dim A_T - k$). Then:

1. **(Zero-Support Singleton Pinning and Deeper Flat Emptiness):**
   $$E_{\ker}^{(0)}(x_0) \cap \Lambda_k = \{x_0\}, \qquad \bigl(E_{\ker}^{(0)}(x_0) \setminus \{x_0\}\bigr) \subseteq \bigsqcup_{j=1}^{n-k} \Lambda_{k+j},$$
   and for every external flat $A_{l'}$ ($l' \in [M] \setminus T$) with $x_0 \notin A_{l'}$ (including every $l' \in H \setminus T$ and every $l' \in L$), the deeper intersection subflat is disjoint from $\Lambda_k$:
   $$\bigl(E_{\ker}^{(0)}(x_0) \cap A_{l'}\bigr) \cap \Lambda_k = \emptyset.$$

2. **(Point-Indicator Kronecker Delta Identity on Unpunctured Zero-Support Subflats):**
   Let $W = x_0 + U \subseteq E_{\ker}^{(0)}(x_0)$ be any affine subflat of dimension $d_0 := \dim U \ge 0$ containing $x_0$ that is unpunctured on $C_T^H \setminus U_{\le T_*}$, i.e., $W \subseteq E_{\ker}^{(0)}(x_0) \cap (C_T^H \setminus U_{\le T_*})$. Then on $W$, the non-vanishing indicator $P_T^{\ne 0}(x) := \mathbf{1}_{g_T^H(x) \ne 0}$ of the cell sum $g_T^H(x) = \sum_{l \in T} c_l s_l(x)$ restricts to the singleton point indicator (Kronecker delta) at $x_0$:
   $$P_T^{\ne 0}\big|_W(x) = \mathbf{1}_{W \cap \Lambda_k}(x) = \delta_{x_0}(x) = \prod_{j=1}^{d_0} \bigl(1 + y_j\bigr) \qquad \forall x = x_0 + \sum_{j=1}^{d_0} y_j u_j \in W,$$
   which has exact $\mathbb{F}_2$-algebraic normal form degree
   $$\deg_{\mathbb{F}_2}\Bigl(P_T^{\ne 0}\big|_W\Bigr) = \deg_{\mathbb{F}_2}\bigl(\delta_{x_0}\big|_W\bigr) = d_0 = \dim W.$$

3. **(Unconditional Polynomial-Degree Cap $d_0 \le 3(|T|-1)$ Without Weight Thresholds):**
   Combining Part 2 with the unconditional relative-phase polynomial degree bound $\deg_{\mathbb{F}_2}(P_T^{\ne 0}|_W) \le 2(\rho_T(W) - 1) + r_{\lambda,\mathrm{rel}}(T, W) \le 3(|T| - 1)$ of [[S2620]](1) forces
   $$d_0 = \dim W \le 2\bigl(\rho_T(W) - 1\bigr) + r_{\lambda,\mathrm{rel}}(T, W) \le 3(|T| - 1)$$
   directly from polynomial degree over $\mathbb{F}_2$, without any $2^{d_0 - 3(|T|-1)} > D_k(d_0)$ Reed-Muller weight threshold.

## Description

Combines the zero-support singleton pinning law $E_{\ker}^{(0)}(x_0) \cap \Lambda_k = \{x_0\}$ of [[S2761]](2) with the outside-layer zero-vanishing theorem [[S2621]](1) and the relative-phase degree bound [[S2620]](1). Because $W \cap \Lambda_k = \{x_0\}$ on any unpunctured $d_0$-dimensional subflat $W = x_0 + U \subseteq E_{\ker}^{(0)}(x_0) \cap (C_T^H \setminus U_{\le T_*})$, the cell non-vanishing indicator $P_T^{\ne 0}|_W$ is the exact point-indicator Kronecker delta $\delta_{x_0}$ of ANF degree $d_0$, forcing $d_0 \le 2(\rho_T(W)-1) + r_{\lambda,\mathrm{rel}}(T, W) \le 3(|T|-1)$ purely by degree comparison.

## Evidence

Proved in `attacks/round31-argon/48-computational-wave3-chained-pipeline.md`, Section 1.1 (Lemma 1.1), and verified numerically in [[S3241]].

## History

- 2026-10-22 created in round 31 wave 3 by agent 48.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R20.md`): Correct. All three clauses follow from the definition, `S2621(1)` and `S2620(1)`, all in `uses`. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: no invocation of S2483 in the proofs.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: all clauses follow from S2761, S2621(1), S2620(1) (R20); S2622 is named only in the experiment heading of route 48.
- 2026-10-30 attacks/round36-referee/Z2-report.md: all clauses follow from S2761, S2621(1), S2620(1) (attacks/round37-referee/referee-R20.md); S2420, S2421 not invoked; edges dropped.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
