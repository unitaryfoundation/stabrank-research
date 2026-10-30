---
id: S2722
aliases: [S2722]
kind: theorem
status: refereed
priority: high
tags: [dicke, affine-flats, layer-bound, origin-dichotomy, free-subcube, swap-class]
uses: [S0047, S0740, S1640, S2140, S2560, S2561, S2562, S2604, S2720, S2721]
related: [S0023, S0351, S0622, S2149, S2567, S2723, S2726, S2728]
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-22
title: "Non-free coordinate degree-drop layer bound and refined S2562 origin-dichotomy inequality"
proofs: [attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md]
referees: [attacks/round35-repair/referee-R06.md]
statement_sha: 97ab888aeff525f1
---

## Statement

Let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be a $d$-dimensional affine flat with invariants $s_0(A) = |C_0(A)|$, $s_{\max}(A) = \max_{v \ne 0} |C_v(A)|$, $s_1(A) = |A \cap \Lambda_1|\,\mathbf{1}_{0 \notin A} \in [0, s_{\max}(A)]$, and $w_{\min}(A) = \min_{x \in A} |x_{[n] \setminus C_0(A)}|$. Let $k \ge 2$, and for $0 \le m \le k$ let $\Lambda_k^{(m)}(A) := \{x \in A \cap \Lambda_k : |x_{[n] \setminus C_0(A)}| = m\}$. Then:
1. **(Exact Slice Identity and Non-Free Coordinate Bound):** We have $|\Lambda_k^{(0)}(A)| = \binom{s_0(A)}{k}\mathbf{1}_{0 \in A}$, $|\Lambda_k^{(1)}(A)| = s_1(A)\binom{s_0(A)}{k-1}\mathbf{1}_{0 \notin A}$, and for every $1 \le m \le k$:
   $$\big|\Lambda_k^{(m)}(A)\big| = \binom{s_0(A)}{k - m} \big|A_{\mathrm{rest}} \cap \Lambda_m\big| \le \frac{s_{\max}(A)}{m} \binom{s_0(A)}{k - m} \binom{n - s_0(A)}{m - 1}.$$
2. **(Ambient Non-Free Coordinate Layer Bound):** Summing over $m$ yields for every affine flat $A \subseteq \mathbb{F}_2^n$:
   $$\begin{aligned}
   |A \cap \Lambda_k| &\le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + s_1(A)\binom{s_0(A)}{k-1}\mathbf{1}_{0 \notin A} + \frac{s_{\max}(A)}{2}\left(\binom{n}{k-1} - \binom{s_0(A)}{k-1}\right) \\
   &\le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + s_{\max}(A)\binom{n}{k-1}.
   \end{aligned}$$
   Moreover, if $0 \notin A$ and $w_{\min}(A) \ge 2$ ($A \cap (\Lambda_0 \cup \Lambda_1) = \emptyset$), then $\Lambda_k^{(m)}(A) = \emptyset$ for all $m < w_{\min}(A)$ and
   $$|A \cap \Lambda_k| \le \frac{s_{\max}(A)}{w_{\min}(A)}\left(\binom{n}{k-1} - \sum_{m=1}^{w_{\min}(A)-1} \binom{s_0(A)}{k-m}\binom{n - s_0(A)}{m-1}\right).$$
3. **(Refined Dimension-Sensitive `S2562` Inequality):** With $\binom{d}{\le k-1} = \sum_{w=0}^{k-1} \binom{d}{w}$, every $d$-flat $A \subseteq \mathbb{F}_2^n$ satisfies
   $$|A \cap \Lambda_k| \le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + s_1(A)\binom{s_0(A)}{k-1}\mathbf{1}_{0 \notin A} + \left(1 + \left(\frac{k-1}{2} + \frac{1}{k}\right) s_{\max}(A)\right)\left(\binom{d}{\le k-1} - \binom{s_0(A)}{k-1}\right).$$

## Description

Improves both [[S2604]](3) (replacing $\max(s_0(A), s_{\max}(A))\binom{n}{k-1}/k$ by $\binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + s_{\max}(A)\binom{n}{k-1}$) and [[S2562]] (replacing the $m = 1$ summand by the exact quantity $s_1(A)\binom{s_0(A)}{k-1}\mathbf{1}_{0 \notin A}$ and subtracting $\binom{s_0(A)}{k-1}$ from $\binom{d}{\le k-1}$). In particular, every origin-avoiding flat ($0 \notin A$) loses the degree-$k$ term $\binom{s_0(A)}{k}$ and satisfies $|A \cap \Lambda_k| \le s_{\max}(A)\binom{n}{k-1} = O_k(s_{\max}(A) n^{k-1})$ regardless of how large $\dim A$ and $s_0(A)$ are.

## Evidence

Proved in `attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md` (Section 3, Theorem 3.1) and verified for $k \in \{2, 3, 4, 5\}$ across $1{,}556$ flats in `scripts/r31_22_origin_dichotomy_check.py`.

## History

- 2026-10-22 created and proved in round 31 wave 2 by Agent 22.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R06.md`): Minor. Clause 3 invokes S1640(b) at layers $m > d - s_0$, outside its hypothesis $d \ge k$; there $|A_{\mathrm{rest}}| = 2^{d-s_0}$ already bounds the layer. |
