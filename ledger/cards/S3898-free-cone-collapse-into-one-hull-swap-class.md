---
id: S3898
aliases: [S3898]
kind: lemma
title: Affine hull of the free-cone layer is the parity subflat and the free cone is one hull swap class
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2560, S2820, S2821]
assumes: []
concludes: []
related: [S3044, S3045]
proofs: [attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md]
referees: [attacks/round36-referee/referee-N47.md]
superseded_by:
tags: [round35, Dicke, layer-hull, hull-swap-class, free-cone]
lean:
statement_sha: 97d544301eb8f6d3
---

## Statement

Let $A_T = \bigcap_{l \in T} A_l \subseteq \mathbb{F}_2^n$ be a flat with $0 \in A_T$, let $k \ge 2$ and $s_0(A_T) = |C_0(A_T)| \ge k + 1$ ([[S2560]]), let $\mathcal{Q}_0(A_T) = \mathbb{F}_2^{C_0(A_T)} \times \{0\}$, and let $A_T^{(k)}$, $d^{(k)}(A_T)$, $d_{\mathrm{pair}}^{(k)}(A_T)$, $r_1$, $s_{\max}^{(k)}(A_T)$ be as in [[S2820]], [[S2821]]. Then
$$\mathrm{aff}\big(\mathcal{Q}_0(A_T) \cap \Lambda_k\big) = \mathcal{Q}_0^{\mathrm{par}}(A_T) := \big\{y \in \mathcal{Q}_0(A_T) : |y| \equiv k \pmod 2\big\} \subseteq A_T^{(k)},$$
with direction $\mathrm{Even}(C_0(A_T)) \times \{0\} \subseteq \mathrm{dir}(A_T^{(k)})$ and $s_0(A_T) - 1 \le d_{\mathrm{pair}}^{(k)}(A_T) \le d^{(k)}(A_T)$. Moreover $C_0(A_T)$ is exactly one hull swap class of $A_T^{(k)}$, so
$$s_0(A_T) \le s_{\max}^{(k)}(A_T) \le \min\!\Big(\max\big(s_0(A_T),\, s_{\max}(A_T)\big),\;\; (k - r_1)\big(d^{(k)}(A_T) + 1\big)\Big).$$

## Description

Successor of clause (1) of S3044, which is correct (R13). S3044 is refuted through clause (3).

Proof: for $S \in \binom{C_0(A_T)}{k}$, $i \in S$, $j \in C_0(A_T) \setminus S$, swapping gives $e_i + e_j$ in the direction of the hull; the bipartite graph between $S$ and its complement in $C_0(A_T)$ is connected, so these span $\mathrm{Even}(C_0(A_T))$. A class containing some $i \in C_0(A_T)$ stays in $C_0(A_T)$, since $e_i + e_j \in \mathrm{dir}(A_T)$ and $e_i \in \mathrm{dir}(A_T)$ give $e_j \in \mathrm{dir}(A_T)$. The bounds on $s_{\max}^{(k)}$ are S2821(1).

## Evidence

- `attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md`, Theorem 5.1(1).
- `attacks/round35-repair/referee-R13.md`, S3044 note.
- The hull dimension $s_0 - 1$ is tested at $(k, s_0) = (3,6), (5,7), (7,8)$ in `scripts/r31_38_free_cone_global_elimination_check.py` (S3045, clause 4).

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3044(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N47.md`): Correct. Swaps span $\mathrm{Even}(C_0)$; class stays in $C_0$ because $e_i\in\mathrm{dir}(A_T)$; bounds are S2821(1). |
