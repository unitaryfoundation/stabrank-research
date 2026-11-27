---
id: S3186
aliases: [S3186]
kind: theorem
title: Inductive self-reduction and bidirectional subcube-swap cascade
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S2422, S2620, S2622, S2720, S2722, S2745, S2763, S2882, S2886, S3180, S3181, S3182, S3183, S3184, S3185]
assumes: []
concludes: []
related: [S0023, S0045, S2149]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-7]
referees: []
tags: [Dicke, round31, subcube-self-reduction, bidirectional-cascade, induction]
superseded_by: S4004
statement_sha: a4ea950952f8c510
---

## Statement

Fix $k \in \{3, 5, 7\}$ and any integer $R \ge 1$. Consider an $M$-term stabilizer decomposition $\sum_{l=1}^M c_l |\psi_l\rangle = |D^n_k\rangle$ and any multi-epoch subcube trajectory $\mathcal{Q}_0 \supsetneq \mathcal{Q}_1 \supsetneq \dots \supsetneq \mathcal{Q}_r$ ($\mathcal{Q}_j \cong \mathbb{F}_2^{n_j}$) constructed via `S3184` with free-cone threshold $s_* \in [k, n_r]$.

At step $r$, suppose every proper origin-containing subflat $W_l = A_l \cap \mathcal{Q}_r \subsetneq \mathcal{Q}_r$ ($l \in F_{\mathrm{prop}}^{H_r}(\mathcal{Q}_r)$) has already had its free-cone size exhausted below the cascade threshold:
$$
s_0^{\mathcal{Q}_r}(W_l) < s_*.
$$
Then for every $l \in F_{\mathrm{prop}}^{H_r}(\mathcal{Q}_r)$ of relative codimension $c_l = \mathrm{codim}_{\mathcal{Q}_r}(W_l) \ge 1$, the following two complementary self-reduction branches hold simultaneously:

1. **Branch A — High-Codimension / Non-Free Layer Contraction ($c_l > c_0$ or direct degree-$\le 6$ slicing):**
   - On the weight-$\ge 2$ non-free overlap regime $\mathrm{Ov}_3^{(\ge 2)}(F_{\mathrm{prop}}^{H_r}(\mathcal{Q}_r))$, every triple $T \in \binom{F_{\mathrm{prop}}^{H_r}(\mathcal{Q}_r)}{3}$ has relative-phase degree $d_{\mathrm{rel}} \le 6$ (`S2620`), so `S2422` vanishes identically on every cell of $W_T = W_{l_1} \cap W_{l_2} \cap W_{l_3}$ of dimension $d \ge 6$.
   - On the low-dimensional cells ($d \le 5$), the total weight-$k$ overlap volume across all $\binom{|F_{\mathrm{prop}}^{H_r}|}{3} \le \binom{M}{3}$ triples is at most $\binom{M}{3} \binom{5}{k}$ (which is $0$ for $k \in \{5, 7\}$ and at most $10\binom{M}{3}$ for $k = 3$).
   - For any individual subflat $W_l$ of relative codimension $c_l$, the non-free weight-$k$ layer count (`S2722`) satisfies
     $$
     |\Lambda_k^{(\ge 1)}(W_l)| \le n_r \binom{s_0^{\mathcal{Q}_r}(W_l)}{k-1} + \binom{n_r - s_0^{\mathcal{Q}_r}(W_l)}{2} \binom{n_r}{k-2},
     $$
     and on the shifted-cone regime $\mathrm{Ov}_3^{(1)}(F_{\mathrm{prop}}^{H_r}(\mathcal{Q}_r))$ (Regime II of `S3182`), every point $y \in \mathrm{Ov}_3^{(1)}$ lies in $\Lambda_k^{(1)}(W_l) \cup \Lambda_k^{(0)}(W_l)$ for all $l \in T(y)$ and in $\Lambda_k^{(1)}(W_{l_*})$ for at least one $l_* \in T(y)$ with $|\Lambda_k^{(1)}(W_{l_*})| = s_1^{\mathcal{Q}_r}(W_{l_*}) \binom{s_0^{\mathcal{Q}_r}(W_{l_*})}{k-1} \le n_r \binom{s_* - 1}{k-1}$.

2. **Branch B — Low-Codimension Swap-Cluster Subcube Pruning ($1 \le c_l \le c_0$):**
   - By `S3180`(5), every piece $l \in F_{\mathrm{prop}}^{H_r}(\mathcal{Q}_r)$ with $1 \le c_l \le c_0$ and $s_0^{\mathcal{Q}_r}(W_l) < s_*$ possesses a non-zero column class $C_l \subseteq C_0^{(r)}$ of size
     $$
     s_{\max}^{\mathcal{Q}_r}(W_l) = |C_l| \ge \left\lceil \frac{n_r - s_* + 1}{2^{c_l} - 1} \right\rceil \ge \left\lceil \frac{n_r - s_* + 1}{2^{c_0} - 1} \right\rceil,
     $$
     on which $\mathrm{Even}(C_l) \subseteq \mathrm{dir}(W_l)$ acts by coordinate-pair swaps.
   - Applying the commuting swap-pair pruning of `S3183`(3) along disjoint pairs $\{u_m, v_m\} \subseteq C_l$ (with $x_{u_m} = x_{v_m} = 0$) or the odd-$k$ $(k+1)$-qubit even-swap contraction of `S3185` on $J \subseteq C_l$ reduces the ambient Dicke state to $|D^{n_r - 2t}_k\rangle$ (or $|D^{n_r - (k+1)}_k\rangle - |0\rangle$) while strictly eliminating or reducing the swap-supported pieces without increasing $M$ or the relative-phase degree bound $3(|T|-1)$.

## Proof Sketch

Full proof in `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md` (`#sec-7`, Theorem 7.1). Branch A follows by combining `S3182` (the exact three-regime overlap partition $\mathrm{Ov}_3 = \mathrm{Ov}_3^{\mathrm{cone}} \sqcup \mathrm{Ov}_3^{(1)} \sqcup \mathrm{Ov}_3^{(\ge 2)}$), `S2620` ($d_{\mathrm{rel}} \le 6$ on triples), `S2422` (identically zero on cells of dimension $d \ge 6$), and `S2722` (non-free coordinate layer bound). Branch B follows directly from `S3180`(5) applied to $s_0^{\mathcal{Q}_r}(W_l) \le s_* - 1$, together with the swap-pair subcube pruning of `S3183`(3) and the odd-$k$ $(k+1)$-qubit even-swap contraction of `S3185`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R19.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R19.md`): Wrong. Route Thm 7.1 is a different theorem. $\binom{5}{5} = 1 \ne 0$; the bound $n_r\binom{s_*-1}{k-1}$ fails for origin-avoiding $l_*$ ($k=3$, $n_r=6$: $10 > 6$); S3180(5), S3183(3) do not exist. |
- 2026-10-30 attacks/round35-repair/W2-K-report.md: carded route Thm 7.1, a different text; sealed branches are false and cite S3180(5), S3183(3), which do not exist; successors S4004, S4005.
