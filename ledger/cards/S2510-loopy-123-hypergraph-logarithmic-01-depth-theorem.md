---
id: S2510
aliases: [S2510]
kind: theorem
title: "Logarithmic 0/1 Depth Theorem for loopy cluster 1-2-3 cell hypergraphs (S0925)"
status: deprecated
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0100, S2203, S2205, S2505, S2507, S2508, S3808, S4273]
assumes: []
concludes: []
related: [S0627, S0925, S2206, S2506, S4412]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: []
superseded_by: S4412
tags: [S0925, loopy-hypergraph, logarithmic-depth-bound, rank-attainment, three-way-cell, zero-one-target, round31]
statement_sha: 1f5477f0b451e58e
---

## Statement

Let $\mathfrak{H} = (\mathcal{G}, \{B_p\}, \{F_b\}, \{C_p\})$ be any loopy cluster bridge hypergraph in $\mathbb{F}_2^n$ (`S2508`) of dimension $M = \dim V = \sum_{p \in V(\mathcal{G})} r_p$ ($r_p = |C_p| \ge 2$), and let $t \in V \cap \{0,1\}^{2^n}$ be a **rank-attaining** $0/1$ target ($\chi(t) = M$). Then:

1. **(Acyclicity of Deep Propagating Components):** By the 3-Cell Directed Cycle Unit-Holonomy Pinning Theorem (`S2507`) and `S2205`, any directed cycle in $\mathcal{G}$ has all cycle bridge coefficients pinned at depth $\le 2$. Hence every propagating component $\mathcal{T}$ of $\mathfrak{H}$ carrying depth $> 2$ is a rooted tree of height $L_{\mathcal{T}} = \Delta(\mathcal{T}) \ge 0$.
2. **(Exponential Growth of Cluster Surplus Across Cut Levels):** On every propagating subtree $\mathcal{T}$ of height $L_{\mathcal{T}} \ge 1$, applying the Loopy Cluster Cut-Ideal Rank-Deficit Theorem (`S2509`) to the downward-closed level ideals $\mathcal{I}_k = \{p \in V(\mathcal{T}) : \mathrm{depth}_{\mathcal{T}}(p) \le k\}$ ($1 \le k \le L_{\mathcal{T}}$) forces
   $$\sum_{p \in \partial\mathcal{I}_k} (r_p - 1) \ge \beta^{\mathrm{nf}}(\partial\mathcal{I}_k) \ge \sum_{p \in \mathcal{I}_k^\circ} (r_p - 1) \qquad \forall k \in \{1, \dots, L_{\mathcal{T}}\},$$
   so by induction the cumulative surplus $S_k(\mathcal{T}) := \sum_{p \in \mathcal{I}_k} (r_p - 1)$ satisfies $S_k(\mathcal{T}) \ge 2^k S_0(\mathcal{T}) \ge 2^k$ and the total number of basis pieces in $\mathcal{T}$ satisfies
   $$M_{\mathcal{T}} := \sum_{p \in V(\mathcal{T})} r_p = |V(\mathcal{T})| + S_{L_{\mathcal{T}}}(\mathcal{T}) \ge 2^{L_{\mathcal{T}} + 1}.$$
3. **(Unconditional Logarithmic $0/1$ Depth Bound):** Since each 3-cell depth step increases $-v_\varpi(c)$ by at most $2$ (`S2502`, `S2505`), the maximum step height $\Delta = \max_{\mathcal{T}} L_{\mathcal{T}}$ satisfies $M \ge 2^{\Delta + 1}$ and
   $$e^{\min}(V, t) \le e(B, t) \le 2\Delta + 2 \le 2\log_2 M$$
   (or $e^{\min}(V, t) \le 2\log_2 M + 2$ if $\mathcal{T}$ is rooted at a depth-$\le 2$-pinned internal block).

## Description

Theorem 4.3 of `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`. Establishes Conjecture `S0925` ($e^{\min}(V, t) \le 2\log_2 M + 2$) for all loopy cluster 1-2-3 cell bridge hypergraphs (`S2508`), extending `S2203` and `S2205` to hypergraphs where blocks contain arbitrary loopy 2-cell cycles and interact through 3-way cells.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md` §4.3 (Theorem 4.3).

## History

- 2026-10-22 created in round 31 by agent 11.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: step at most 2 is S3808(1); S2503 to S3815.
- 2026-10-30 Neither is invoked: route 11 Theorem 4.3 rests on S2507, S2205, S2509, S3808. attacks/round36-referee/Y3-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N69.md`): Gap. Cell-constancy comes from the false clause of S2509; S2509(2) hypotheses unverified at terminal blocks; propagating undefined; level cuts need not be ideals; terminal depth $\le2$ unproved. |
- 2026-10-31 Per attacks/round36-referee/referee-N69.md, these are never invoked; S2126, S2202 and S2203 are left to the repair agents.
- 2026-10-31 Proof withdrawn: needs $t|_{N_p}$ constant on blocks with $r_p\ge3$, false in S2509, plus gaps 2-5 of attacks/round36-referee/referee-N69.md; S2202 never invoked. attacks/round36-referee/Y11-report.md.
- 2026-10-31 Route 11 never cites S2126; agrees with referee N69. attacks/round36-referee/Y9-report.md.
- 2026-10-31 Clause 2 is undefined as sealed. S4412 proves acyclicity, block doubling and $e(B,t)\le2\log_2M$ when no footprint mixes cell values; mixed footprints stay open; see attacks/round38-prove/P10-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q19.md` confirmed the rejection of the sealed text.
