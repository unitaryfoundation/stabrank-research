---
id: S3182
aliases: [S3182]
kind: theorem
title: Exact three-regime cone, shifted-cone, and weight-at-least-2 rest overlap decomposition on subcubes
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0047, S1640, S2560, S2561, S2562, S2567, S2720, S2721, S2722, S2725, S2726, S2745, S2884]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346, S2886]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-3]
referees: []
tags: [dicke, free-cone, shifted-cone, overlap-decomposition, non-free-rest, round31]
superseded_by: S3994
statement_sha: 52e4df7a360abf4d
---

## Statement

Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\} \cong \mathbb{F}_2^{s_0}$ ($|S| = s_0 \ge k \ge 2$) and let $\mathcal{F} = \{W_l\}_{l \in K}$ be a finite family of affine flats in $\mathcal{Q}$, partitioned into $K = K^{(0)} \sqcup K^{(1)} \sqcup K^{(\ge 2)}$ ([[S2721]], [[S2724]]). For any flat $W \subseteq \mathcal{Q}$ and $0 \le m \le k$, let $\Lambda_k^{(m)}(W) := \{y \in W \cap \Lambda_k^{s_0} : |y_{S \setminus C_0^{\mathcal{Q}}(W)}| = m\}$, $\Lambda_k^{(\ge 1)}(W) := \bigsqcup_{m=1}^k \Lambda_k^{(m)}(W)$, and $\Lambda_k^{(\ge 2)}(W) := \bigsqcup_{m=2}^k \Lambda_k^{(m)}(W)$ ([[S2722]]). Then:
1. **(Exact Slice Intersection and Union Identities on $W_T = \bigcap_{l \in T} W_l$):** For every non-empty subset $T \subseteq K$ ($T = T^{(0)} \sqcup T^{(\ne 0)}$):
   $$\Lambda_k^{(0)}(W_T) = \bigcap_{l \in T} \Lambda_k^{(0)}(W_l), \qquad \Lambda_k^{(\ge 1)}(W_T) = (W_T \cap \Lambda_k^{s_0}) \cap \bigcup_{l \in T} \Lambda_k^{(\ge 1)}(W_l),$$
   and when $T^{(\ne 0)} \ne \emptyset$, $\Lambda_k^{(1)}(W_T) \subseteq (\bigcap_{l \in T^{(0)}} \Lambda_k^{(0)}(W_l)) \cap (\bigcap_{l \in T^{(\ne 0)}} \Lambda_k^{(1)}(W_l))$ (with equality when $|T^{(\ne 0)}| = 1$, and $\Lambda_k^{(1)}(W_T) = \emptyset$ when $T \cap K^{(\ge 2)} \ne \emptyset$). Consequently, with $\mathcal{U}_{\mathrm{cone}}^{(1)}(\mathcal{F}) := \bigcup_{l \in K^{(0)}} \Lambda_k^{(0)}(W_l)$ and $\mathcal{U}_{\mathrm{shift}}^{(1)}(\mathcal{F}) := \bigcup_{l \in K^{(1)}} \Lambda_k^{(1)}(W_l)$,
   $$(W_T \cap \Lambda_k^{s_0}) \setminus \Big(\mathcal{U}_{\mathrm{cone}}^{(1)}(\mathcal{F}) \cup \mathcal{U}_{\mathrm{shift}}^{(1)}(\mathcal{F})\Big) \subseteq \Lambda_k^{(\ge 2)}(W_T),$$
   where $|\Lambda_k^{(\ge 2)}(W_T)| \le R_k^{\mathcal{Q}}(W_T) := \min\!\big(\frac{s_{\max}^{\mathcal{Q}}(W_T)}{2}(\binom{s_0}{k-1} - \binom{s_0^{\mathcal{Q}}(W_T)}{k-1}),\; (1 + c_k s_{\max}^{\mathcal{Q}}(W_T))(\binom{\dim W_T}{\le k-1} - \binom{s_0^{\mathcal{Q}}(W_T)}{k-1})\big)$ ($c_k = \frac{k-1}{2} + \frac{1}{k}$).
2. **(Decoupled Three-Regime $\mu$-Overlap Partition Eliminating $\binom{M}{3}$ From Free and Shifted Cones):** For any integer $\mu \ge 2$ (in particular $\mu = 3$), partition $\mathrm{Ov}_\mu(\mathcal{F}) \cap \Lambda_k^{s_0} = \mathrm{Ov}_\mu^{\mathrm{cone}}(\mathcal{F}) \sqcup \mathrm{Ov}_\mu^{\mathrm{shift}}(\mathcal{F}) \sqcup \mathrm{Ov}_\mu^{(\ge 2)}(\mathcal{F})$ according to whether $y \in \Lambda_k^{(0)}(W_{T_{\mathcal{F}}(y)})$, $y \in \Lambda_k^{(1)}(W_{T_{\mathcal{F}}(y)})$, or $y \in \Lambda_k^{(\ge 2)}(W_{T_{\mathcal{F}}(y)})$ ($T_{\mathcal{F}}(y) = \{l \in K : y \in W_l\}$). Then:
   - **(Regime I — Pure Free-Cone $\mu$-Overlap):**
     $$\big|\mathrm{Ov}_\mu^{\mathrm{cone}}(\mathcal{F}) \setminus U_{\le T_*}(\mathcal{Q})\big| \le \min\!\left(\min_{1 \le t \le \mu} \frac{1}{\binom{\mu}{t}} \sum_{T' \in \binom{K^{(0)}}{t}} \binom{s_0^{\mathcal{Q}}(W_{T'})}{k},\;\; \sum_{T \in \mathcal{A}_{\mathrm{act}}^{\ge \mu, (0)}(\mathcal{F})} \binom{s_0^{\mathcal{Q}}(W_T)}{k}\right);$$
   - **(Regime II — Weight-1 Shifted-Cone Overlap):**
     $$\big|\mathrm{Ov}_\mu^{\mathrm{shift}}(\mathcal{F}) \setminus U_{\le T_*}(\mathcal{Q})\big| \le \min\!\left(\sum_{l \in K^{(1)}} s_1^{\mathcal{Q}}(W_l)\binom{s_0^{\mathcal{Q}}(W_l)}{k-1},\;\; \min_{2 \le t \le \mu} \frac{1}{\binom{\mu-1}{t-1}} \sum_{T' \in \mathcal{T}_t^{(1)}(K)} s_1^{\mathcal{Q}}(W_{T'})\binom{s_0^{\mathcal{Q}}(W_{T'})}{k-1},\;\; \sum_{T \in \mathcal{A}_{\mathrm{act}}^{\ge \mu, (1)}(\mathcal{F})} s_1^{\mathcal{Q}}(W_T)\binom{s_0^{\mathcal{Q}}(W_T)}{k-1}\right);$$
   - **(Regime III — Pure Weight-$\ge 2$ Non-Free Rest):**
     $$\big|\mathrm{Ov}_\mu^{(\ge 2)}(\mathcal{F}) \setminus U_{\le T_*}(\mathcal{Q})\big| \le \min\!\left(\frac{1}{\mu}\sum_{l \in K} \big|\Lambda_k^{(\ge 1)}(W_l)\big|,\;\; \sum_{T' \in \binom{K}{\mu}} R_k^{\mathcal{Q}}(W_{T'}),\;\; \sum_{T \in \mathcal{A}_{\mathrm{act}}^{\ge \mu}(\mathcal{F})} R_k^{\mathcal{Q}}(W_T)\right).$$

## Description

Establishes the exact set-theoretic meet/union identities $\Lambda_k^{(0)}(W_T) = \bigcap_{l \in T} \Lambda_k^{(0)}(W_l)$ and $\Lambda_k^{(\ge 1)}(W_T) = (W_T \cap \Lambda_k^{s_0}) \cap \bigcup_{l \in T} \Lambda_k^{(\ge 1)}(W_l)$: a point $y \in \mathrm{Ov}_\mu(\mathcal{F}) \cap \Lambda_k^{s_0}$ belongs to the free-cone slice of its active cell $W_{T_{\mathcal{F}}(y)}$ iff it belongs to $\Lambda_k^{(0)}(W_l)$ for *all* $l \in T_{\mathcal{F}}(y)$. This bounds the pure free-cone $\mu$-overlap at $t = 1$ with only $|K^{(0)}| \le M$ summands (eliminating the $\binom{M}{3}$ factor in front of $\binom{s_0}{k}$) while stripping both $\binom{s_0}{k}$ and $s_1\binom{s_0}{k-1}$ completely out of Regime III.

## Evidence

Proved in `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md` Section 3 (Theorem 3.1) and verified across 2,400 triples and 2,509 active $\mathrm{Ov}_3$ points in `scripts/r31_45_subcube_self_reduction_check.py`.

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R18.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 3 by Agent 45.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R18.md`): Wrong. Regime III first term $\frac1\mu\sum_l|\Lambda_k^{(\ge1)}(W_l)|$ is false and unproved: $k=2$, $s_0=4$, $\mu=3$ example gives $3\le1$. Clause (1), Regimes I, II and other terms hold. |
- 2026-10-30 attacks/round35-repair/W2-K-report.md: the Regime III first term is false (R18 example) and dropped; everything else is kept, with $U$ arbitrary, in S3992, S3993, S3994.
