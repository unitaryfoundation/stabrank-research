---
id: S2702
aliases: [S2702]
kind: theorem
status: refereed
priority: high
title: "Universal RREF information-set layer bound on reduced flats and sharpened decoupled split bound for all k"
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
author: round31-argon-21
uses: [S0001, S1640, S2560, S2562, S2700]
related: [S0045, S0351, S0622, S2149, S2567, S2703, S2705, S2707]
proofs: [attacks/round31-argon/21-column-class-meet-3way-k3.md]
tags: [Dicke, affine-flats, rref-information-set, column-multiplicity, layer-bound]
referees: [attacks/round35-repair/referee-R05.md]
statement_sha: a3e268fbe6d91c66
---

## Statement

Let $n \ge k \ge 2$ and let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be a non-empty $d$-dimensional affine flat with free coordinate count $s_0(A) = |C_0(A)|$, maximum non-zero column multiplicity $s_{\max}(A) = \max_{v \ne 0} |C_v(A)|$, and Cartesian factorization $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{red}}$ where $d_{\mathrm{red}} := \dim A_{\mathrm{red}} = d - s_0(A)$ (`S2560`).

1. **(Universal RREF Information-Set Layer Bound on $A_{\mathrm{red}}$):** For every integer $m \ge 1$,
   $$\big|A_{\mathrm{red}} \cap \Lambda_m\big| \le D_{m-1}(d_{\mathrm{red}}) - \mathbf{1}_{0 \in A} + \frac{s_{\max}(A)}{m}\binom{d_{\mathrm{red}}}{m - 1}.$$

2. **(Sharpened Decoupled Free-Subcube / Swap-Class Split Bound for All $k \ge 2$):** Convolving across $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{red}}$ gives
   $$\begin{aligned}
   |A \cap \Lambda_k| &\le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + \sum_{j = 1 + \mathbf{1}_{0 \in A}}^k \binom{s_0(A)}{k - j} \left(D_{j-1}(d - s_0(A)) - \mathbf{1}_{0 \in A} + \frac{s_{\max}(A)}{j}\binom{d - s_0(A)}{j - 1}\right) \\
   &\le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + D_{k-1}(d) - D_{k-1}(s_0(A))\mathbf{1}_{0 \in A} + \frac{s_{\max}(A)}{1 + \mathbf{1}_{0 \in A}}\binom{d}{k - 1} \\
   &\le \binom{s_0(A)}{k}\mathbf{1}_{0 \in A} + D_{k-1}(d) + \frac{s_{\max}(A)}{1 + \mathbf{1}_{0 \in A}}\binom{d}{k - 1}.
   \end{aligned}$$

3. **(Explicit Bounds at $k = 3$ and $k = 5$):**
   - At $k = 3$ with $0 \in A$: $|A \cap \Lambda_3| \le \binom{s_0(A)}{3} + s_0(A) P(A) + d_{\mathrm{red}} + \left(1 + \frac{s_{\max}(A)}{3}\right)\binom{d_{\mathrm{red}}}{2} \le \binom{s_0(A)}{3} + D_2(d) - D_2(s_0(A)) + \frac{s_{\max}(A)}{2}\binom{d}{2}$;
   - At $k = 3$ with $0 \notin A$: $|A \cap \Lambda_3| \le \binom{s_0(A)}{2} s_b(A) + s_0(A) P_b(A) + D_2(d_{\mathrm{red}}) + \frac{s_{\max}(A)}{3}\binom{d_{\mathrm{red}}}{2} \le D_2(d) + s_{\max}(A)\binom{d}{2}$;
   - At $k = 5$: $|A \cap \Lambda_5| \le \binom{s_0(A)}{5}\mathbf{1}_{0 \in A} + D_4(d) + \frac{s_{\max}(A)}{1 + \mathbf{1}_{0 \in A}}\binom{d}{4}$.

## Description

Proved in Theorem 3.1 of `attacks/round31-argon/21-column-class-meet-3way-k3.md`. Choosing a set $J_{\mathrm{free}} \subseteq [n] \setminus C_0(A)$ of $d_{\mathrm{red}}$ free (non-pivot) coordinates in the RREF of $M|_{[n]\setminus C_0(A)}$ makes $\mathrm{proj}_{J_{\mathrm{free}}} : A_{\mathrm{red}} \to \mathbb{F}_2^{J_{\mathrm{free}}}$ a bijection. The vectors $z \in A_{\mathrm{red}} \cap \Lambda_m$ with $|\mathrm{proj}_{J_{\mathrm{free}}}(z)| \le m - 1$ are bounded by $D_{m-1}(d_{\mathrm{red}}) - \mathbf{1}_{0 \in A}$ with no factor of $s_{\max}(A)$, while those with $|\mathrm{proj}_{J_{\mathrm{free}}}(z)| = m$ are supported inside $J_{\mathrm{free}}$ and are bounded by $\frac{s_{\max}(A)}{m}\binom{d_{\mathrm{red}}}{m-1}$ since $C_0(A_{\mathrm{red}}) = \emptyset$. This strictly improves [[S2562]] for all $k \ge 2$.

## Evidence

- Proof: `attacks/round31-argon/21-column-class-meet-3way-k3.md` (§3, Theorem 3.1).
- Computational verification: `scripts/r31_21_verify.py` (`S2709`).

## History

- 2026-10-22: Created and proved by Agent 21 in Round 31 Wave 2.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R05.md`): Minor. Route's Vandermonde line has a spurious $+1$; the exact value is $D_{k-1}(d) - D_{k-1}(s_0)$, as sealed. Sealed second inequality of clause 3 at $0 \in A$ is not in the route; clause 1 at $m = 2$ give
- 2026-10-30 attacks/round36-referee/Z2-report.md: route 21 Theorem 3.1 does its own RREF on $A_{\mathrm{red}}$ and never cites S2420; edge dropped.
- 2026-10-30 Route 21 does its own RREF count and never cites S0065; attacks/round36-referee/Y1-report.md.
