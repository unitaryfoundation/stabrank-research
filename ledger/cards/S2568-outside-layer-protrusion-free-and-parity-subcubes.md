---
id: S2568
kind: proposition
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: normal
tags: [Dicke, affine-flats, outside-layer-protrusion, free-subcube, parity-subcube, intersection-flat]
uses: [S2560]
related: [S2561, S2562, S2567, S4113]
created: 2026-10-22
updated: 2026-10-22
author: round31-argon-14
title: "Exact outside-layer protrusion of free-cone coordinate subcubes and even-swap parity subcubes on intersection flats"
proofs: [attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
superseded_by: S4113
statement_sha: 59901b6c9c55da78
---

## Statement

Let $A_T = \bigcap_{l \in T} A_l \subseteq \mathbb{F}_2^n$ be a non-empty intersection of affine flats in a Dicke-state decomposition $\Phi = \sum_{l=1}^r \tilde{\phi}_l$ on $\Lambda_k$, with free coordinate cone $C_0(A_T) = \bigcap_{l \in T} C_0(A_l)$ of size $s_0 = s_0(A_T)$ and non-zero column classes $C_v(A_T)$ of sizes $s_v = |C_v(A_T)|$.

1. **(Free-Cone Coordinate Subcube Protrusion):** If $0 \in A_T$ and $s_0 \ge k + 1$, then the $s_0$-dimensional coordinate subcube
   $$Q_0(A_T) := \mathbb{F}_2^{C_0(A_T)} \times \{0\}_{[n] \setminus C_0(A_T)} \subseteq A_T$$
   contains $\binom{s_0}{w}$ points of exact Hamming weight $w$ for every $0 \le w \le s_0$, and hence $2^{s_0} - \binom{s_0}{k}$ outside-layer points in $A_T \setminus \Lambda_k$. Every outside-layer point $y \in Q_0(A_T) \setminus \Lambda_k$ lies in every flat $A_l$ ($l \in T$) and therefore satisfies $\deg_{\mathcal{A}}(y) \ge |T| + 1$ by the outside-cancellation degree bound [[S2141]](3).

2. **(Even-Swap Parity Subcube Protrusion):** For any non-zero column class $C_v(A_T)$ of size $s_v \ge 2$ and any point $x_0 \in A_T \cap \Lambda_k$ with $r_0 := |x_0 \cap C_v(A_T)| \in [0, k]$, the $(s_v - 1)$-dimensional affine parity subcube
   $$Q_{v, \mathrm{even}}(x_0) := x_0 + \mathrm{Even}(C_v(A_T)) \subseteq A_T$$
   contains $\binom{s_v}{r_0 + 2m}$ outside-layer points of exact Hamming weight $k + 2m > k$ for every $1 \le m \le \lfloor (s_v - r_0)/2 \rfloor$, and $\binom{s_v}{r_0 - 2m}$ outside-layer points of exact Hamming weight $k - 2m < k$ for every $1 \le m \le \lfloor r_0 / 2 \rfloor$, for a total of $2^{s_v - 1} - \binom{s_v}{r_0}$ outside-layer points in $A_T \setminus \Lambda_k$, each having $\deg_{\mathcal{A}}(y) \ge |T| + 1$.

## Proof

**Part 1:** Since $0 \in A_T$ and $e_i \in \mathrm{dir}(A_T)$ for all $i \in C_0(A_T)$ by [[S2560]], we have $Q_0(A_T) = 0 + \mathrm{span}\{e_i : i \in C_0(A_T)\} \subseteq A_T$. On $Q_0(A_T)$, all coordinates outside $C_0(A_T)$ vanish, so the Hamming weight in $\mathbb{F}_2^n$ coincides with the Hamming weight in $\mathbb{F}_2^{C_0(A_T)}$, yielding $\binom{s_0}{w}$ points of weight $w$ for each $0 \le w \le s_0$. For $w \ne k$, every such point $y$ lies in $A_T \setminus \Lambda_k \subseteq \bigcap_{l \in T} A_l \setminus \Lambda_k$, so $\Phi(y) = 0$ requires at least one additional flat $l' \notin T$ with $y \in A_{l'}$ whenever $\sum_{l \in T} \tilde{\phi}_l(y) \ne 0$, and in general $\deg_{\mathcal{A}}(y) \ge |T|$ (and $\ge |T| + 1$ whenever the $T$-sum is non-vanishing, or $\ge 2$ for $|T| = 1$ by [[S2141]](3)).

**Part 2:** By [[S2560]](1), $\mathrm{Even}(C_v(A_T)) \subseteq V_{\mathrm{pair}}(A_T) \subseteq \mathrm{dir}(A_T)$, so $Q_{v, \mathrm{even}}(x_0) = x_0 + \mathrm{Even}(C_v(A_T)) \subseteq A_T$ is an affine flat of dimension $s_v - 1$. Every $y \in Q_{v, \mathrm{even}}(x_0)$ agrees with $x_0$ on $[n] \setminus C_v(A_T)$, where it has weight $k - r_0$, and its restriction $y|_{C_v(A_T)}$ ranges over all subsets of $C_v(A_T)$ whose cardinality has the same parity as $r_0$. Choosing $w = r_0 \pm 2m \in [0, s_v]$ ones inside $C_v(A_T)$ gives $\binom{s_v}{r_0 \pm 2m}$ points in $Q_{v, \mathrm{even}}(x_0)$ of total Hamming weight $(k - r_0) + (r_0 \pm 2m) = k \pm 2m \ne k$. Summing over all $w \equiv r_0 \pmod 2$ with $w \ne r_0$ gives $2^{s_v - 1} - \binom{s_v}{r_0}$ outside-layer points in $A_T \setminus \Lambda_k$. $\blacksquare$

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N04.md`, under this card.

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N04.md`): Wrong. Counts hold. $\deg_{\mathcal A}(y)\ge|T|+1$ fails: two-term decompositions of $D^2_1$ and $D^4_2$ have outside points of degree $2=|T|$. S2141(3) is a polynomial-degree formula. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: Wrong in attacks/round36-referee/referee-N04.md; degree at least $|T|+1$ fails on two-term decompositions. S4113 keeps the counts and the true degree floor.
