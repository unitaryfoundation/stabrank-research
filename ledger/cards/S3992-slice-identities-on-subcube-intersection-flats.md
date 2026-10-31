---
id: S3992
aliases: [S3992]
kind: theorem
title: Free-cone and non-free slice identities on intersection flats of a coordinate subcube
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2560, S2721, S2722, S2725]
assumes: []
concludes: []
related: [S3182, S3562, S2726]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-3]
referees: [attacks/round36-referee/referee-N46.md]
superseded_by:
tags: [dicke, free-cone, shifted-cone, overlap-decomposition, round35]
statement_sha: 283a21a7cde50ca7
---

## Statement

Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}$ with $|S| = s_0 \ge k \ge 2$, and let $\mathcal{F} = \{W_l\}_{l \in K}$ be a finite family of affine flats in $\mathcal{Q}$. Invariants carry the superscript $\mathcal{Q}$ and are those of [[S2560]], [[S2721]], [[S2722]] for a flat in $\mathbb{F}_2^S$. Put $K^{(0)} := \{l : 0 \in W_l\}$, $K^{(1)} := \{l : 0 \notin W_l,\ w_{\min}^{\mathcal{Q}}(W_l) = 1\}$, $K^{(\ge 2)} := \{l : 0 \notin W_l,\ w_{\min}^{\mathcal{Q}}(W_l) \ge 2\}$. For a flat $W \subseteq \mathcal{Q}$ and $0 \le m \le k$ let $\Lambda_k^{(m)}(W) := \{y \in W \cap \Lambda_k^{s_0} : |y_{S \setminus C_0^{\mathcal{Q}}(W)}| = m\}$, and $\Lambda_k^{(\ge j)}(W) := \bigsqcup_{m \ge j} \Lambda_k^{(m)}(W)$.

For $\emptyset \ne T \subseteq K$ with $W_T := \bigcap_{l \in T} W_l \ne \emptyset$, write $T^{(0)} := T \cap K^{(0)}$, $T^{(\ne 0)} := T \setminus K^{(0)}$. An intersection over an empty index set means $W_T \cap \Lambda_k^{s_0}$. Then:

1. $\Lambda_k^{(0)}(W_T) = \bigcap_{l \in T} \Lambda_k^{(0)}(W_l)$.
2. $\Lambda_k^{(\ge 1)}(W_T) = (W_T \cap \Lambda_k^{s_0}) \cap \bigcup_{l \in T} \Lambda_k^{(\ge 1)}(W_l)$.
3. If $T^{(\ne 0)} = \emptyset$ then $\Lambda_k^{(1)}(W_T) = \emptyset$. If $T^{(\ne 0)} \ne \emptyset$ then
$$\Lambda_k^{(1)}(W_T) \subseteq \Big(\bigcap_{l \in T^{(0)}} \Lambda_k^{(0)}(W_l)\Big) \cap \Big(\bigcap_{l \in T^{(\ne 0)}} \Lambda_k^{(1)}(W_l)\Big),$$
with equality when $|T^{(\ne 0)}| = 1$, and $\Lambda_k^{(1)}(W_T) = \emptyset$ when $T \cap K^{(\ge 2)} \ne \emptyset$.
4. With $\mathcal{U}_{\mathrm{cone}} := \bigcup_{l \in K^{(0)}} \Lambda_k^{(0)}(W_l)$ and $\mathcal{U}_{\mathrm{shift}} := \bigcup_{l \in K^{(1)}} \Lambda_k^{(1)}(W_l)$,
$$(W_T \cap \Lambda_k^{s_0}) \setminus (\mathcal{U}_{\mathrm{cone}} \cup \mathcal{U}_{\mathrm{shift}}) \subseteq \Lambda_k^{(\ge 2)}(W_T),$$
and $|\Lambda_k^{(\ge 2)}(W_T)| \le R_k^{\mathcal{Q}}(W_T)$, where $c_k := \frac{k-1}{2} + \frac{1}{k}$ and
$$R_k^{\mathcal{Q}}(W) := \min\!\left(\frac{s_{\max}^{\mathcal{Q}}(W)}{2}\Big(\binom{s_0}{k-1} - \binom{s_0^{\mathcal{Q}}(W)}{k-1}\Big),\ \big(1 + c_k s_{\max}^{\mathcal{Q}}(W)\big)\Big(\binom{\dim W}{\le k-1} - \binom{s_0^{\mathcal{Q}}(W)}{k-1}\Big)\right).$$

## Description

Clause (1) of the refuted [[S3182]], with its proof unchanged: referee R18 checked every part. A point of $W_T \cap \Lambda_k^{s_0}$ lies in the free cone of $W_T$ exactly when it lies in the free cone of every $W_l$, because $C_0^{\mathcal{Q}}(W_T) = \bigcap_l C_0^{\mathcal{Q}}(W_l)$ on a non-empty intersection ([[S2560]](2)). For a weight-one shifted point $y = e_{i_*} + z$ the anchor $e_{i_*}$ lies in every $W_l$ ([[S2725]](1)).

The false clause of the root is the first term of its Regime III bound, not anything here; see [[S3994]]. The hypothesis $W_T \ne \emptyset$ is stated explicitly, which the root left implicit.

## Evidence

- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 3.1(1) and its proof.
- `attacks/round35-repair/referee-R18.md`, notes on S3182.

## History

- 2026-10-30 created in round 35 by agent W2-K, successor of S3182(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N46.md`): Correct. All four clauses rechecked from $e_i\in\mathrm{dir}$ characterisation of $C_0$. Both terms of $R_k^{\mathcal Q}$ are S2722(2), (3) minus exact slices $m=0,1$. |
