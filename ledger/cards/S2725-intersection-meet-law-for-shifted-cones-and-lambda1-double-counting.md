---
id: S2725
aliases: [S2725]
kind: proposition
status: refereed
priority: high
tags: [Dicke, affine-flats, intersection-flat, meet-law, shifted-cone, double-counting]
uses: [S2140, S2560, S2720, S2721]
related: [S2567, S2722, S2724, S2726, S2728]
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-22
title: "Shifted-cone meet law under flat intersections and exact Lambda_1 incidence double-counting identities"
proofs: [attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md]
referees: [attacks/round35-repair/referee-R06.md]
statement_sha: 5696e3e465a16930
---

## Statement

Let $\mathcal{F} = \{A_l\}_{l \in K}$ be a finite family of affine flats in $\mathbb{F}_2^n$, partitioned into $K = K^{(0)} \sqcup K^{(\ne 0)}$ ($K^{(\ne 0)} = K^{(1)} \sqcup K^{(\ge 2)}$). For any subset $T \subseteq K$ with non-empty intersection $A_T = \bigcap_{l \in T} A_l$, write $T = T^{(0)} \sqcup T^{(\ne 0)}$ where $T^{(0)} = T \cap K^{(0)}$ and $T^{(\ne 0)} = T \cap K^{(\ne 0)}$. Then:
1. **(Exact Shifted-Cone Meet Law):** If $T^{(\ne 0)} = \emptyset$, then $0 \in A_T$ and $A_T \cap \Lambda_1 = C_0(A_T) = \bigcap_{l \in T} C_0(A_l)$. If $T^{(\ne 0)} \ne \emptyset$, then $0 \notin A_T$ and the weight-1 anchor set $S_1(A_T) = A_T \cap \Lambda_1$ satisfies
   $$S_1(A_T) = \left(\bigcap_{l \in T^{(0)}} C_0(A_l)\right) \cap \left(\bigcap_{l \in T^{(\ne 0)}} S_1(A_l)\right),$$
   (where $\bigcap_{l \in \emptyset} C_0(A_l) := [n]$). In particular, $s_1(A_T) = |S_1(A_T)| \le \min_{l \in T^{(\ne 0)}} s_1(A_l) \le \min_{l \in T^{(\ne 0)}} s_{\max}(A_l)$, and $w_{\min}(A_T) \ge 2$ ($S_1(A_T) = \emptyset$) whenever $T^{(\ne 0)} \cap K^{(\ge 2)} \ne \emptyset$ or the sets $\{C_0(A_l)\}_{l \in T^{(0)}}, \{S_1(A_l)\}_{l \in T^{(\ne 0)}}$ have empty intersection.
2. **(Exact $\Lambda_1$-Incidence Double-Counting Identities):** For every integer $t \ge 1$, partitioning $\binom{K}{t} = \binom{K^{(0)}}{t} \sqcup \mathcal{T}_t^{(\ne 0)}$ (where $\mathcal{T}_t^{(\ne 0)} = \{T \in \binom{K}{t} : T \cap K^{(\ne 0)} \ne \emptyset\} = \mathcal{T}_t^{(1)} \sqcup \mathcal{T}_t^{(\ge 2)}$), we have:
   $$\sum_{T \in \binom{K^{(0)}}{t}} s_0(A_T) = \sum_{i=1}^n \binom{|\{l \in K^{(0)} : i \in C_0(A_l)\}|}{t},$$
   $$\sum_{T \in \mathcal{T}_t^{(\ne 0)}} s_1(A_T) = \sum_{T \in \mathcal{T}_t^{(1)}} s_1(A_T) = \sum_{i=1}^n \left(\binom{\deg_{\mathcal{F}}(e_i)}{t} - \binom{\deg_{\mathcal{F}^{(0)}}(e_i)}{t}\right),$$
   where $\deg_{\mathcal{F}}(e_i) = |\{l \in K^{(0)} : i \in C_0(A_l)\}| + |\{l \in K^{(1)} : i \in S_1(A_l)\}|$. Furthermore, on pure origin-avoiding $t$-tuples $T \in \binom{K^{(\ne 0)}}{t}$:
   $$\sum_{T \in \binom{K^{(\ne 0)}}{t}} s_1(A_T) = \sum_{i=1}^n \binom{|\{l \in K^{(1)} : i \in S_1(A_l)\}|}{t} \le \binom{\max_{i \in [n]} |\{l \in K^{(1)} : i \in S_1(A_l)\}|}{t - 1} \sum_{l \in K^{(1)}} s_1(A_l).$$

## Description

Extends the free-cone intersection meet law $C_0(A_T) = \bigcap_{l \in T} C_0(A_l)$ of [[S2560]](2) to origin-avoiding intersections $A_T$ ($T^{(\ne 0)} \ne \emptyset$), showing that $S_1(A_T) = A_T \cap \Lambda_1$ is the intersection of $C_0(A_l)$ over $l \in T^{(0)}$ with $S_1(A_l)$ over $l \in T^{(\ne 0)}$, and derives the exact double-counting identities for $\sum s_0(A_T)$ and $\sum s_1(A_T)$ across the $n$ points of $\Lambda_1$.

## Evidence

Proved in `attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md` (Section 5, Proposition 5.2) and verified on $188$ triples and exact family sums in `scripts/r31_22_origin_dichotomy_check.py`.

## History

- 2026-10-22 created and proved in round 31 wave 2 by Agent 22.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R06.md`): Minor. Meet law and identities are correct double counts; the final inequality is asserted without argument, repaired by $\binom{a_i}{t} \le \frac{a_i}{t}\binom{a}{t-1}$. |
