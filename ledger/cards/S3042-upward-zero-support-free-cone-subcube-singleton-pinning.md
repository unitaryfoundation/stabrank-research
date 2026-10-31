---
id: S3042
aliases: [S3042]
kind: theorem
title: "Upward zero-support free-cone subcube singleton pinning, automatic superset-cone disjointness, and degree-2 free-cone pruning"
status: refereed
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-38
uses: [S0001, S0047, S2142, S2240, S2303, S2560, S2620, S2621, S2727, S2761, S2824, S2882, S4103, S4130]
related: [S0023, S0045, S0351, S0622, S2149, S3040, S3041, S3044, S3045, S4134]
proofs: [attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md]
tags: [dicke, upward-free-cone-subcube, singleton-pinning, degree-2-polynomial, downward-induction, round31]
referees: [attacks/round35-repair/referee-R13.md]
statement_sha: af302953ef76cda6
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($k \ge 1$), fix $T_* \ge 0$, and let $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = [M] \setminus L$, and $U_{\le T_*} = \bigcup_{l \in L} A_l$. Let $T \subseteq H$ be any non-empty subset with an active in-layer point $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap A_T \cap \Lambda_k$, let $r_0(x_0) := |\mathrm{supp}(x_0) \cap C_0(A_T)| \in [0, k]$, and define the **upward zero-support free-cone coordinate subcube**
$$Q_{\mathrm{fc}}^{(0)}(x_0) := x_0 + \Big(\mathbb{F}_2^{C_0(A_T) \setminus \mathrm{supp}(x_0)} \times \{0\}_{[n] \setminus (C_0(A_T) \setminus \mathrm{supp}(x_0))}\Big) \subseteq A_T$$
of dimension $d_{\mathrm{fc}}^{(0)}(x_0) := |C_0(A_T) \setminus \mathrm{supp}(x_0)| = s_0(A_T) - r_0(x_0) \ge s_0(A_T) - k$. Then:

1. **(Exact Singleton Layer Pinning, Deeper-Cell $\Lambda_k$-Emptiness, and Automatic Superset-Cone Disjointness):**
   - Every $y = x_0 + u \in Q_{\mathrm{fc}}^{(0)}(x_0)$ has $|y| = k + |u|$, so
     $$Q_{\mathrm{fc}}^{(0)}(x_0) \cap \Lambda_{\le k} = \{x_0\} \qquad \text{and} \qquad Q_{\mathrm{fc}}^{(0)}(x_0) \setminus \{x_0\} \subseteq \Lambda_{k+1} \sqcup \Lambda_{k+2} \sqcup \dots \subseteq A_T \setminus \Lambda_k.$$
   - For every external high piece $l' \in H \setminus T$ and every proper superset $T' \supsetneq T$ in $H$:
     $$\big(Q_{\mathrm{fc}}^{(0)}(x_0) \cap A_{T'}\big) \cap \Lambda_k = \emptyset, \qquad \mathrm{codim}_{Q_{\mathrm{fc}}^{(0)}(x_0)}\!\big(Q_{\mathrm{fc}}^{(0)}(x_0) \cap A_{l'}\big) \ge 1,$$
     and $g_{T'}^H(y) = 0$ identically for all $y \in (Q_{\mathrm{fc}}^{(0)}(x_0) \cap C_{T'}^H) \setminus U_{\le T_*}$.
   - If any $l' \in H \setminus T$ satisfies $C_0(A_T) \setminus \mathrm{supp}(x_0) \subseteq C_0(A_{l'})$ (in particular, if $C_0(A_T) \subseteq C_0(A_{l'})$), then $Q_{\mathrm{fc}}^{(0)}(x_0) \cap A_{l'} = \emptyset$ (and $\mathcal{Q}_0(A_T) \cap A_{l'} = \emptyset$ when $x_0 \in \mathcal{Q}_0(A_T)$ and $C_0(A_T) \subseteq C_0(A_{l'})$).

2. **(Degree-$\le 2$ / Hybrid Reed–Muller Support Bound on $Q_{\mathrm{fc}}^{(0)}(x_0)$ and Codimension-1 $100\%$-Outside-Layer Subcube):** Define
   $$D_{\mathrm{fc}}(T) := \begin{cases} 0 & \text{if } |T| = 1, \\ 2 & \text{if } |T| \in \{2, 3\}, \\ \min\!\big(2(\rho_T - 1) + r_{\lambda,\mathrm{rel}}(T),\; \lceil 12\sqrt{|T|\log_2(2|T|)} \rceil\big) \le 3(|T| - 1) & \text{if } |T| \ge 4. \end{cases}$$
   Then
   $$\Big|\big(Q_{\mathrm{fc}}^{(0)}(x_0) \setminus \{x_0\}\big) \cap \big(U_{\le T_*} \cup U_T^H\big)\Big| \ge \big|\{y \in Q_{\mathrm{fc}}^{(0)}(x_0) \setminus \{x_0\} : g_T^H(y) \ne 0\}\big| \ge 2^{d_{\mathrm{fc}}^{(0)}(x_0) - D_{\mathrm{fc}}(T)} - 1.$$
   Moreover, whenever $d_{\mathrm{fc}}^{(0)}(x_0) \ge D_{\mathrm{fc}}(T) + 1$ (for $|T| \in \{1, 2, 3\}$, or $d_{\mathrm{fc}}^{(0)}(x_0) \ge 3(|T|-1) + 1$ for general $|T|$), there exists $i_* \in C_0(A_T) \setminus \mathrm{supp}(x_0)$ such that the codimension-1 shifted subcube $Q_{\mathrm{fc}}^{+}(x_0, i_*) := (x_0 + e_{i_*}) + (\mathbb{F}_2^{C_0(A_T) \setminus (\mathrm{supp}(x_0) \cup \{i_*\})} \times \{0\}) \subseteq A_T \setminus \Lambda_k$ is $100\%$ disjoint from $\Lambda_k$ and satisfies $|\{y \in Q_{\mathrm{fc}}^{+}(x_0, i_*) : g_T^H(y) \ne 0\}| \ge 2^{d_{\mathrm{fc}}^{(0)}(x_0) - 1 - D_{\mathrm{fc}}(T)}$.

3. **(Downward-Induction Free-Cone Dimension Cap Without Exponential Side Conditions):** For any $\mu_0 \ge 1$, define $d_{\mathrm{cut}}^{\mathrm{fc}}(\mu_0 + 1) := T_*$ and $d_{\mathrm{cut}}^{\mathrm{fc}}(m) := d_{\mathrm{cut}}^{\mathrm{fc}}(m + 1) + D_{\mathrm{fc}}(m) + \lceil \log_2 M \rceil + 1$ ($1 \le m \le \mu_0$), where $D_{\mathrm{fc}}(1) = 0$, $D_{\mathrm{fc}}(2) = D_{\mathrm{fc}}(3) = 2$, and $D_{\mathrm{fc}}(m) = \min(3(m-1), \lceil 12\sqrt{m\log_2(2m)}\rceil)$ for $m \ge 4$. If $T \subseteq H$ ($1 \le |T| \le \mu_0$) has an active point $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap A_T \cap \Lambda_k$ and every proper flat-closed superset $T' \supsetneq T$ in $H$ meeting $(Q_{\mathrm{fc}}^{(0)}(x_0) \setminus \{x_0\}) \setminus U_{\le T_*}$ satisfies $\dim(Q_{\mathrm{fc}}^{(0)}(x_0) \cap A_{T'}) \le d_{\mathrm{cut}}^{\mathrm{fc}}(|T| + 1)$, then
   $$d_{\mathrm{fc}}^{(0)}(x_0) \le d_{\mathrm{cut}}^{\mathrm{fc}}(|T|) \qquad \text{and} \qquad s_0(A_T) \le d_{\mathrm{cut}}^{\mathrm{fc}}(|T|) + r_0(x_0) \le d_{\mathrm{cut}}^{\mathrm{fc}}(|T|) + k.$$

## Description

Simultaneously upgrades [[S2727]] (Agent 22), [[S2742]](1) (Agent 23), and [[S2761]]/[[S2763]] (Agent 24) on the pure upward free-cone coordinate subcube $Q_{\mathrm{fc}}^{(0)}(x_0) \subseteq E_{\ker}^{(0)}(x_0) \subseteq A_T$: (i) replaces the $\binom{s_0(A_T)}{k}$ and $\binom{s_0(A_T)}{k-1}$ terms of [[S2727]] by $1$ (since $Q_{\mathrm{fc}}^{(0)}(x_0) \cap \Lambda_k = \{x_0\}$); (ii) discharges the no-superset-cone condition $C_0(A_T) \not\subseteq C_0(A_{l'})$ automatically (since $x_0 \in C_T^H \implies Q_{\mathrm{fc}}^{(0)}(x_0) \cap A_{l'} = \emptyset$ whenever $C_0(A_T) \subseteq C_0(A_{l'})$); and (iii) lowers the Reed-Muller degree loss from $3|T|$ to $D_{\mathrm{fc}}(T) \in \{0, 2\}$ for $|T| \in \{1, 2, 3\}$.

## Evidence

Proved in `attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md` Section 3 (Theorem 3.1).

## History

- 2026-10-22 created and proved in Round 31 Wave 3 by Agent 38.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R13.md`): Minor. Clauses 1, 3 correct. "Moreover" for $|T|\ge4$ has no proof in the route; top-monomial plus RM and S2545(3) on $Q^+$ repairs it in three lines. |
- 2026-10-30 attacks/round35-repair/W3-A-report.md: route 38 Theorem 3.1 proves its induction directly from S2621(1) and clause 2; S2622 appears only in the route summary.
- 2026-10-30 attacks/round36-referee/Z2-report.md: route 38 Theorem 3.1 cites none of S2420, S2421, S2422; the singleton pin replaces $D_k$; edges dropped.
- 2026-10-30 R13's repair of the Moreover clause uses the support bound on $Q^+$, now S4103(3)(a). See attacks/round36-referee/Z3-report.md.
- 2026-10-30 attacks/round36-referee/Z4-report.md: route 38 never cites S2568; the containment of the upward subcube is S2560(1), already in uses.
- 2026-10-30 Route 38 Theorem 3.1 uses the cut-out of S2742(1), now S4130(1), origin not needed on $A_T$; S2763 is never invoked; attacks/round36-referee/Z6-report.md.
