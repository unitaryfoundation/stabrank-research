---
id: S3526
slug: unit-holonomy-dag-theorem-phantom-reduced-m-cell-depth-step-digraphs
kind: theorem
status: deprecated
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["step-digraph", "dag", "unit-holonomy", "phantom-collapsible", "01-depth"]
uses: [S2505, S2204, S3726, S4274]
title: Unit-holonomy DAG theorem for phantom-reduced m-cell depth-step digraphs
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
superseded_by: S4276
statement_sha: b27529ff1fe43aa5
related: [S0925]
---

# S3526: Unit-holonomy DAG theorem for phantom-reduced m-cell depth-step digraphs

## Statement
Let $(B, t)$ be a stabilizer configuration for $t \in \{0,1\}^{2^n}$ that is phantom-collapsible above shell $e_0 = 2$ (`S3525`). Partition the pieces in $H_{>2} = \{l \in [M] : e_l > 2\}$ into 2-cell connected components (clusters) $C_1, \dots, C_K$ linked by effective 2-cells in the phantom-reduced hypergraph.
Define the **phantom-reduced step digraph** $G_{\mathrm{step}}^{\mathrm{red}}$ on $\{C_1, \dots, C_K\}$ by placing a directed edge $C_p \to C_q$ of weight $\delta_b = e(C_p) - e(C_q)$ for every phantom-reduced $(2+1)$ 3-cell $b = \{l_1, l_2, l_3\}$ with $l_1, l_2 \in C_p$, $l_3 \in C_q$, and $e_{l_1} = e_{l_2} > e_{l_3}$. Then:
1. **(Well-Defined Cluster Valuations and Unit Holonomy):** Every cluster $C_p$ has a single uniform valuation $e(C_p) > 2$, and every cycle of effective 2-cells inside $C_p$ has unit holonomy $+1$ (`S2505`).
2. **(Strict DAG with Step Weights $\delta_b \in \{1, 2\}$):** Every directed edge $C_p \to C_q$ in $G_{\mathrm{step}}^{\mathrm{red}}$ satisfies $\delta_b = e(C_p) - e(C_q) \in \{1, 2\}$, and $G_{\mathrm{step}}^{\mathrm{red}}$ is a strict directed acyclic graph (DAG) with zero directed cycles.

## Proof Summary
After recursive local phantom-pair collapse (`S3524`), every effective 2-cell enforces $e_{l_1} = e_{l_2}$ and unit phase lock (`S2504`–`S2505`), so $e(C_p)$ is constant on each 2-cell cluster $C_p$. Every effective $(2+1)$ 3-cell (including Type $(2+1+1)$ 4-cells reduced via `S3523`) has top tie $e_{l_1} = e_{l_2} = e(C_p)$ and step $\delta_b = e(C_p) - e(C_q) \in \{1, 2\}$ (`S2506`, `S3523`, `S3524`). Because $e(C_p)$ strictly decreases along every directed edge, $G_{\mathrm{step}}^{\mathrm{red}}$ has no directed cycles.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 1.7(2).

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): verdict Minor: DAG claim tautological; cite S2204 Status unchanged.
- 2026-10-30 attacks/round35-repair/succ-14-report.md: step bound comes from termination of S3726, not from the false $\delta_{34}$ clause.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: per-edge $\delta\in\{1,2\}$ is not in S2506; it comes from phantom reduction.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N74.md`): Gap. "Phantom-reduced hypergraph" and "effective 2-cell" are undefined; the step bound cites deprecated S2506 and refuted S3523. True on a strict reading via S2505; a looser reading breaks clause 1 on the chain $L=2$. |
- 2026-10-31 Per attacks/round36-referee/referee-N74.md, acyclicity is strict decrease of $e(C_p)$, so S2507 is not needed.
- 2026-10-31 Key terms undefined; S4276 fixes the strict reading of attacks/round36-referee/referee-N74.md, on which both clauses hold. attacks/round36-referee/Y11-report.md.
