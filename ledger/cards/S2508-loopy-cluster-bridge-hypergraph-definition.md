---
id: S2508
aliases: [S2508]
kind: definition
title: "Loopy cluster bridge hypergraphs in F_2^n"
status: stated
priority: normal
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0100, S2200, S2205]
assumes: []
concludes: []
related: [S2126, S2201, S2202, S2203, S2204, S2509, S2510]
proofs: []
referees: []
superseded_by:
tags: [definition, loopy-hypergraph, cluster-bridge, cell-poset, three-way-cell, round31]
statement_sha: dabdebb6152df42b
---

## Statement

A **loopy cluster bridge hypergraph** $\mathfrak{H} = (\mathcal{G}, \{B_p\}_{p \in V(\mathcal{G})}, \{F_b\}_{b \notin \mathcal{R}}, \{C_p\}_{p \in V(\mathcal{G})})$ in $\mathbb{F}_2^n$ consists of:

1. **(Directed pseudoforest topology):** A finite directed graph $\mathcal{G} = (V(\mathcal{G}), E(\mathcal{G}))$ in which every vertex $b \in V(\mathcal{G})$ has in-degree $\le 1$, with root set $\mathcal{R} = \{r \in V(\mathcal{G}) : \mathrm{indeg}(r) = 0\}$ and child set $\mathrm{ch}(p) = \{b \in V(\mathcal{G}) \setminus \mathcal{R} : (p, b) \in E(\mathcal{G})\}$.
2. **(Disjoint block flats and 3-cell child footprints):** Pairwise disjoint nonempty affine flats $\{B_p\}_{p \in V(\mathcal{G})}$ in $\mathbb{F}_2^n$, and for each non-root block $b \notin \mathcal{R}$ with parent $p = p(b)$, a nonempty subflat $F_b \subseteq B_p$ such that $\{F_b : b \in \mathrm{ch}(p)\}$ are pairwise disjoint inside $B_p$ (with child zone $Z_p := \bigsqcup_{b \in \mathrm{ch}(p)} F_b$ and non-child region $N_p := B_p \setminus Z_p$), and $S_b := F_b \sqcup B_b$ is an affine flat split into two complementary hyperplane cosets $F_b$ and $B_b$.
3. **($r_p$-piece loopy 2-cell block clusters):** A linearly independent stabilizer basis $B = \bigsqcup_{p \in V(\mathcal{G})} C_p$ of $V = \mathrm{span}_K(B)$ of total dimension $M = \sum_{p \in V(\mathcal{G})} r_p$, where each block $p \in V(\mathcal{G})$ owns a cluster $C_p = \{s_{p, 1}, \dots, s_{p, r_p}\}$ of $r_p \ge 2$ stabilizer states such that:
   - for $b \notin \mathcal{R}$, $s_{b, 1} = \alpha_b \mathbf{1}_{F_b} + \gamma_b \mathbf{1}_{B_b}$ ($\alpha_b, \gamma_b \in \mu_4$) is the incoming bridge state supported on $S_b = F_b \sqcup B_b$ (for $r \in \mathcal{R}$, $s_{r, 1} = \gamma_r \mathbf{1}_{B_r}$ is supported on $B_r$), and $s_{p, 2}, \dots, s_{p, r_p}$ are supported inside $B_p$;
   - on $N_p$, the realised atomic cells of $C_p$ form a connected 2-way overlap graph $\mathcal{G}_2(N_p)$ on $C_p$ (allowing arbitrary cycles), while on each child footprint $F_b$ ($b \in \mathrm{ch}(p)$), the active pieces of $C_p$ together with $s_{b, 1}|_{F_b} = \alpha_b \mathbf{1}_{F_b}$ form 2-way or 3-way cells where the native pieces of $C_p$ restrict to multiples of a block phase $\tau_p : B_p \to \mu_4$.

## Description

Definition 4.1 of `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`. Generalizes coordinate-free bridge forests (`S2200`) and bridge pseudoforests (`S2205`) by allowing each block $p \in V(\mathcal{G})$ to own a loopy 2-way cell cluster $C_p$ of arbitrary size $r_p \ge 2$ on $B_p$ (rather than a single 2-piece pair), while connecting parent and child blocks through 3-way footprint cells $F_b \subseteq B_p$.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md` §4.1 (Definition 4.1).

## History

- 2026-10-22 created in round 31 by agent 11.
- 2026-10-31 S4412 reads every realised cell inside $N_p$ as having at most two pieces; under a larger reading S4412 and S4413 do not apply. See `attacks/round38-prove/referee-Q19.md`.
