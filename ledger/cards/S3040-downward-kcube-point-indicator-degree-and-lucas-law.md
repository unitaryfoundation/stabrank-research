---
id: S3040
aliases: [S3040]
kind: lemma
title: "Downward k-subcube point-indicator degree law, Lucas free-cone subcube degree, and lower-shell Reed-Muller puncture bound"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-38
uses: [S0001, S0047, S2142, S2420, S2421, S2560, S2562, S2568, S2620, S2621, S2740, S2741, S2742, S2745]
related: [S0023, S0045, S0351, S0622, S2149, S3041, S3042, S3044, S3045]
proofs: [attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md]
tags: [dicke, downward-subcube, point-indicator-degree, lucas-theorem, reed-muller, free-cone, round31]
superseded_by: S3896
statement_sha: a5d97e97a4bdf3bf
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($k \ge 3$) with $c_l \in \mathbb{C}^\times$, fix $T_* \ge 0$, and let $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = [M] \setminus L$, and $U_{\le T_*} = \bigcup_{l \in L} A_l$. Let $T \subseteq H$ ($|T| = m \ge 1$) satisfy $0 \in A_T = \bigcap_{l \in T} A_l$, let $\mathcal{Q}_0(A_T) = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \cong \mathbb{F}_2^{s_0(A_T)}$ be its free-cone subcube ($s_0 = s_0(A_T) = |C_0(A_T)|$), and let $P_T^{\ne 0}(y) := \mathbf{1}_{g_T^H(y) \ne 0} : A_T \to \mathbb{F}_2$ ($\deg_{\mathbb{F}_2}(P_T^{\ne 0}) \le D_T^{\mathrm{rel}} := 2(\rho_T - 1) + r_{\lambda,\mathrm{rel}}(T) \le 3(m - 1)$ by [[S2620]]). Then:

1. **(Exact Point-Indicator Degree $k$ on Downward $k$-Subcubes $Q_S$):** For every $k$-subset $S \in \binom{C_0(A_T)}{k}$, the downward coordinate $k$-subcube $Q_S := \{y \in \mathbb{F}_2^n : \mathrm{supp}(y) \subseteq S\} \cong \mathbb{F}_2^k \subseteq \mathcal{Q}_0(A_T)$ satisfies $Q_S \cap \Lambda_k = \{\mathbf{1}_S\}$, so $\mathbf{1}_{\Lambda_k}|_{Q_S}(y) = \delta_{\mathbf{1}_S}(y) = \prod_{i \in S} y_i$ has exact $\mathbb{F}_2$-polynomial degree $k$. Consequently, if $Q_S \subseteq C_T^H \setminus U_{\le T_*}$, then $P_T^{\ne 0}|_{Q_S}(y) = \prod_{i \in S} y_i$ has exact degree $k$, which is impossible whenever $\deg_{\mathbb{F}_2}(P_T^{\ne 0}|_{Q_S}) < k$ (in particular, whenever $D_T^{\mathrm{rel}} < k$, or $3(|T|-1) < k$, or $|T| \in \{1, 2, 3\}$ for any $k \ge 3$ by [[S2741]]).

2. **(Lower-Shell Reed–Muller Puncture Lower Bound on $Q_S \setminus \{\mathbf{1}_S\}$):** For every active free-cone point $x = \mathbf{1}_S \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k^{\mathrm{cone}}(A_T)$ ($S \in \binom{C_0(A_T)}{k}$):
   - if $|T| \in \{1, 2, 3\}$, then by [[S2742]](1) at least one degree-$\le 2$ cut-out polynomial $P_{T,j} : \mathcal{Q}_0(A_T) \to \mathbb{F}_2$ satisfies $P_{T,j}(\mathbf{1}_S) = 1$, forcing
     $$\Big|\big(Q_S \setminus \{\mathbf{1}_S\}\big) \cap \big(U_{\le T_*} \cup U_T^H\big)\Big| \ge \big|\{y \in Q_S \setminus \{\mathbf{1}_S\} : g_T^H(y) \ne 0\}\big| \ge \begin{cases} 2^k - 1 & \text{if } |T| = 1, \\ 2^{k - 2} - 1 & \text{if } |T| \in \{2, 3\}, \end{cases}$$
     which is at least $1$ at $k = 3$, at least $7$ at $k = 5$, and at least $31$ at $k = 7$;
   - for general $|T| = m \ge 1$ with $D_T^{\mathrm{rel}} < k$, at least $2^{k - D_T^{\mathrm{rel}}} - 1 \ge 2^{k - 3(m-1)} - 1 \ge 1$ lower-weight vertices of $Q_S \setminus \{\mathbf{1}_S\}$ are punctured by $U_{\le T_*} \cup U_T^H$.

3. **(Lucas Degree Law on $r$-Dimensional Free-Cone Subcubes $Q_J$):** For any $r$-subset $J \subseteq C_0(A_T)$ ($r \ge k$), on $Q_J := \{y \in \mathbb{F}_2^n : \mathrm{supp}(y) \subseteq J\} \cong \mathbb{F}_2^r \subseteq \mathcal{Q}_0(A_T)$ the restriction $\mathbf{1}_{\Lambda_k}|_{Q_J}(y) = \mathbf{1}_{|y|=k}(y)$ has exact $\mathbb{F}_2$-polynomial degree
   $$\deg_{\mathbb{F}_2}\!\big(\mathbf{1}_{\Lambda_k}|_{Q_J}\big) = \max\!\left\{w \in \{k, \dots, r\} : \binom{w}{k} \equiv 1 \pmod 2\right\} \ge \max\!\left(k,\; 2^{\lfloor \log_2 r \rfloor} - 1,\; r - k\right).$$
   In particular, no coordinate subcube $Q_J \subseteq \mathcal{Q}_0(A_T)$ of dimension $r \ge D_T^{\mathrm{rel}} + k + 1$ can be contained in $C_T^H \setminus U_{\le T_*}$.

## Description

Establishes that on any downward coordinate $k$-subcube $Q_S \cong \mathbb{F}_2^k$ inside $\mathcal{Q}_0(A_T)$, the Dicke layer indicator restricts to the point indicator $\prod_{i \in S} y_i$ of exact $\mathbb{F}_2$-degree $k$. Combining this with [[S2742]](1) (degree-$\le 2$ cut-out polynomials for $|T| \in \{1, 2, 3\}$) and [[S2620]] ($\deg P_T^{\ne 0} \le 3(|T|-1)$) forces every active free-cone point $\mathbf{1}_S \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k^{\mathrm{cone}}(A_T)$ to have at least $2^{k-2} - 1$ (for $|T| \le 3$) or $2^{k - 3(|T|-1)} - 1$ (for general $|T|$) externally punctured lower-weight sub-vertices in $Q_S \setminus \{\mathbf{1}_S\}$, and rules out unpunctured $r$-dimensional coordinate subcubes $Q_J \subseteq C_T^H \setminus U_{\le T_*}$ as soon as $r \ge 3(|T|-1) + k + 1$.

## Evidence

Proved in `attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md` Section 1 (Lemma 1.1) and verified in `scripts/r31_38_free_cone_global_elimination_check.py`.

## History

- 2026-10-22 created and proved in Round 31 Wave 3 by Agent 38.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R13.md`): Overclaimed. Clause 2: chain $2^{k-D}-1\ge2^{k-3(m-1)}-1\ge1$ false for $D<k\le3(m-1)$ (e.g. $m=2$, $k=3$, $D=2$). Only $2^{k-D}-1\ge1$ proved. Lucas bound true; route proof wrong, repaired. |
- 2026-10-30 attacks/round35-repair/W2-F-report.md: Overclaimed; chain $2^{k-D}-1\ge2^{k-3(m-1)}-1\ge1$ has a false last link, S3896 deletes the middle term; clauses are S3895, S3896, S3897; route's Lucas proof is wrong.
