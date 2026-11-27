---
id: S2887
aliases: [S2887]
kind: theorem
title: Global telescoping hub-elimination tree and additive layer slicing law bypassing outside-layer closure loss
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0065, S0543, S2360, S2880, S2881, S2883]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346, S2525, S2888, S2889, S4043]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-5, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [Dicke, telescoping-tree, hub-elimination, additive-slicing, outside-layer-bypass, round31]
superseded_by: S3887
statement_sha: 4bb83de9c901f182
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix $e_{\mathrm{sh}} \ge 0$ and $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$, and let $\mathcal{T}$ be a rooted telescoping coset decision tree with root $F_{\mathrm{root}} = \mathbb{F}_2^n$ and terminal leaf set $\mathcal{L}_{\mathrm{term}} = \mathcal{L}_{\mathrm{lo}} \sqcup \mathcal{L}_{\mathrm{reg}}$, where each internal node $F_u$ splits along a proper intersection subflat $A_*(u) = \bigcap_{l \in T_u}(A_l \cap F_u) \subsetneq F_u$ ($T_u \subseteq F_{\mathrm{prop}}^{\mathrm{deep}}(F_u)$, $|T_u| \ge 2$) of relative codimension $m_u = \mathrm{codim}_{F_u}(A_*(u)) \ge 1$ into its inner child $F_{u, 0} := A_*(u)$ and its $m_u$ telescoping outer coset children $F_{u, 1}, \dots, F_{u, m_u}$ ([[S2881]]). Assume each leaf $v \in \mathcal{L}_{\mathrm{lo}}$ has $\dim F_v \le T_*$ and each leaf $v \in \mathcal{L}_{\mathrm{reg}}$ satisfies $\dim F_v \ge a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + a_{\mathrm{full}}(F_v) + 3)\rceil$ and $g_{\mathrm{full}, F_v}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F_v$. Then:
1. **(Universal Hub Elimination Across All Leaves):** For every internal node $u$, the tuple $T_u$ has empty intersection on every descendant of $F_{u, 1}, \dots, F_{u, m_u}$ and lies in $F_{\mathrm{full}}^{\mathrm{deep}}(F_v)$ on every descendant $F_v \subseteq F_{u, 0} = A_*(u)$. Thus no split tuple $T_u$ is contained in $F_{\mathrm{prop}}^{\mathrm{deep}}(F_v)$ on any leaf $v \in \mathcal{L}_{\mathrm{term}}$.
2. **(Unconditional Global Additive Layer Slicing Bound):**
   $$\binom{n}{k} = \sum_{v \in \mathcal{L}_{\mathrm{term}}} |F_v \cap \Lambda_k| \le \left(|\mathcal{L}_{\mathrm{lo}}| + \sum_{v \in \mathcal{L}_{\mathrm{reg}}} |L(F_v)|\right) D_k(T_*) + \sum_{v \in \mathcal{L}_{\mathrm{reg}}} h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k).$$
   In particular, if $\sum_{v \in \mathcal{L}_{\mathrm{reg}}} h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k) \le (1 - \delta)\binom{n}{k}$ for some $\delta \in (0, 1]$, then
   $$\chi(D^n_k) = M \ge \frac{\delta \binom{n}{k}}{|\mathcal{L}_{\mathrm{reg}}| \cdot D_k(T_*)} - \frac{|\mathcal{L}_{\mathrm{lo}}|}{|\mathcal{L}_{\mathrm{reg}}|}.$$

## Description

Resolves the outside-layer hub excision bottleneck on $\mathbb{F}_2^n$: instead of forcing a single global polynomial $p_1$ on $\mathbb{F}_2^n$ to vanish on a high-dimensional hub $A_*$ (which would pay $D_k(\dim A_*)$ for $A_* \setminus \Lambda_k$), partitioning $\mathbb{F}_2^n = \bigsqcup_{v \in \mathcal{L}_{\mathrm{term}}} F_v$ via the telescoping coset tree applies [[S2883]] independently on each leaf $F_v$ and sums $|F_v \cap \Lambda_k|$ additively to $\binom{n}{k}$ with zero $D_k(\dim A_*)$ outside-layer penalty.

## Evidence

Proved in `attacks/round31-argon/30-telescoping-coset-hub-elimination.md` Section 5.1 (Theorem 5.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X2.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by Agent 30.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X2.md`): Wrong. (2) false: one-node tree at $n=12$, or a real split at $n=14$ giving $91\le0$. Last sentence of (1) also false for a non-adapted equation basis. First sentence of (1) stands. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: clause (2) inherits S2883(2) at leaves, clause (1) stands; replacements S3798, S3887; proof goes through S2881, S2883, S0065 only.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: first display of (2) false; S3887 is the display under a leaf hypothesis, S4043 the bound on $M$. First sentence of (1) is S2881(2), (3).
