---
id: S3994
aliases: [S3994]
kind: theorem
title: Shifted-cone and weight-at-least-2 rest overlap bounds on a coordinate subcube
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2722, S3992, S3993]
assumes: []
concludes: []
related: [S3182, S2726]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-3, attacks/round35-repair/W2-K-note.md#sec-2]
referees: [attacks/round37-referee/referee-R07.md]
superseded_by:
tags: [dicke, shifted-cone, overlap-decomposition, double-counting, round35]
statement_sha: 313985450a016e93
---

## Statement

In the setting of [[S3993]], let $\mu \ge 2$ and $U \subseteq \mathcal{Q}$. Put $s_1^{\mathcal{Q}}(W) := |W \cap \Lambda_1(\mathcal{Q})|\,\mathbf{1}_{0 \notin W}$, $\mathcal{T}_t^{(1)}(K) := \{T' \in \binom{K}{t} : T' \not\subseteq K^{(0)},\ W_{T'} \cap \Lambda_1(\mathcal{Q}) \ne \emptyset\}$, $\mathcal{A}_\mu(\mathcal{F}, U) := \{T_{\mathcal{F}}(y) : y \in \mathrm{Ov}_\mu(\mathcal{F}) \setminus U\}$, and $\mathcal{A}^{(1)}_\mu(\mathcal{F}, U) := \{T \in \mathcal{A}_\mu(\mathcal{F}, U) : T \cap K^{(1)} \ne \emptyset,\ T \cap K^{(\ge 2)} = \emptyset\}$. For a flat $W$ write $B(W) := s_1^{\mathcal{Q}}(W)\binom{s_0^{\mathcal{Q}}(W)}{k-1}$. Then:

1. **(Regime II)** Every $y \in \mathrm{Ov}_\mu^{\mathrm{shift}}(\mathcal{F})$ has $T_{\mathcal{F}}(y) \in \mathcal{A}^{(1)}_\mu(\mathcal{F}, \emptyset)$, and
$$\big|\mathrm{Ov}_\mu^{\mathrm{shift}}(\mathcal{F}) \setminus U\big| \le \min\!\left(\sum_{l \in K^{(1)}} B(W_l),\ \ \min_{2 \le t \le \mu} \frac{1}{\binom{\mu-1}{t-1}} \sum_{T' \in \mathcal{T}_t^{(1)}(K)} B(W_{T'}),\ \ \sum_{T \in \mathcal{A}^{(1)}_\mu(\mathcal{F}, U)} B(W_T)\right).$$
2. **(Regime III)** With $R_k^{\mathcal{Q}}$ from [[S3992]],
$$\big|\mathrm{Ov}_\mu^{(\ge 2)}(\mathcal{F}) \setminus U\big| \le \min\!\left(\sum_{T' \in \binom{K}{\mu},\ W_{T'} \ne \emptyset} R_k^{\mathcal{Q}}(W_{T'}),\ \ \sum_{T \in \mathcal{A}_\mu(\mathcal{F}, U)} R_k^{\mathcal{Q}}(W_T)\right).$$

## Description

Successor of Regimes II and III of [[S3182]](2). What was wrong with the root: its Regime III minimum had the further term $\frac{1}{\mu}\sum_{l \in K}|\Lambda_k^{(\ge 1)}(W_l)|$, which the route never proves and which is false. By [[S3992]](2) a point of the rest lies in $\Lambda_k^{(\ge 1)}(W_l)$ for at least one $l$, not for $\mu$ of them. Counterexample (R18): $k = 2$, $s_0 = 4$, $\mu = 3$, $W_a = \mathcal{Q}$, $W_b = \{y_4 = 0\}$, $W_c = \{y_1 + y_2 + y_3 = 0\}$. Then $\mathrm{Ov}_3 \cap \Lambda_2 = \{1100, 1010, 0110\}$, all in Regime III, while only $W_c$ has non-free slices; the term equals $1$. That term is dropped here. The remaining terms are as in the root, with $U$ arbitrary and the families $\mathcal{T}_t^{(1)}$, $\mathcal{A}$ written out.

Proof. Regime II: if $y = e_{i_*} + z$ lies in $\Lambda_k^{(1)}(W_{T_{\mathcal{F}}(y)})$, then [[S3992]](3) puts $y$ in $\Lambda_k^{(1)}(W_l)$ for each $l \in T_{\mathcal{F}}(y) \setminus K^{(0)}$, a non-empty subset of $K^{(1)}$. Fix one such $l_*$. For each $t$-subset $T' \ni l_*$ of $T_{\mathcal{F}}(y)$, and there are at least $\binom{\mu-1}{t-1}$ of them, $y \in \Lambda_k^{(1)}(W_{T'})$. Each slice has size $B$ by [[S2722]](1). Regime III: choose non-free coordinates $i_1, i_2$ of $y$ for $W_{T_{\mathcal{F}}(y)}$ and pieces $l_1, l_2$ with $i_j \notin C_0^{\mathcal{Q}}(W_{l_j})$. Every $\mu$-subset $T' \supseteq \{l_1, l_2\}$ of $T_{\mathcal{F}}(y)$ has $y \in \Lambda_k^{(\ge 2)}(W_{T'})$, and $\mu \ge 2$ makes this possible. Then use [[S3992]](4).

Note the shape of Regime II: the $t = 1$ term has no division.

## Evidence

- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 3.1(2), Regimes II and III, and its proof.
- `attacks/round35-repair/W2-K-note.md`, section 2.
- `attacks/round35-repair/referee-R18.md`, counterexample to the first term of Regime III.

## History

- 2026-10-30 created in round 35 by agent W2-K, successor of Regimes II and III of S3182(2), false term dropped.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R07.md`): Correct. Regime II slices and the double counts for $t = 1$, $2 \le t \le \mu$ and $\mathcal{A}^{(1)}_\mu$ check; Regime III follows from the meet law with $l_1, l_2$. |
