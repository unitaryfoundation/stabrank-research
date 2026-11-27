---
id: S2507
aliases: [S2507]
kind: theorem
title: "3-Cell Directed Cycle Unit-Holonomy Pinning Theorem: deep step digraphs are DAGs"
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S2205, S2505]
assumes: []
concludes: []
related: [S0925, S2206, S2506, S2508, S2509, S2510]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: [attacks/round36-referee/referee-N69.md]
superseded_by:
tags: [cycle-holonomy, directed-cycle, self-pinning, unit-multiplier, dag-structure, three-way-cell, round31]
statement_sha: 2f07561386246316
---

## Statement

Let $t = \sum_{l=1}^M c_l s_l \in V \cap \{0,1\}^{2^n}$, and suppose a sequence of pairs $P_1 = \{i_1, j_1\}, \dots, P_r = \{i_r, j_r\}$ ($r \ge 1$, indices mod $r$) forms a **directed cycle of 3-cell depth steps** (`S2505`(2) or `S2503`(3)), where for each $m \in \{1, \dots, r\}$:
- $T_m = P_m \cup \{k_m\} \in \mathcal{T}$ is a realised 3-cell linking $P_m$ to a third piece $k_m$ in the same rank-1 2-cell component as $P_{m+1}$ ($c_{k_m} = \beta_m c_{i_{m+1}} + \delta_m$ with $\beta_m \in \mu_4$, $\delta_m \in R$);
- $P_m$ satisfies the step relation $\pi_m c_{i_m} = -\zeta_m c_{k_m} + \rho_m$ with step multiplier $\pi_m \in \{2, 1 \pm i\}$ ($v_\varpi(\pi_m) \in \{1, 2\}$), $\zeta_m \in \mu_4$, and $\rho_m \in R$.

Then eliminating $c_{i_2}, \dots, c_{i_r}$ around the cycle yields the **cycle fixed-point equation**:
$$\Big(\Pi_{\mathrm{cyc}} - (-1)^r \Omega_{\mathrm{cyc}}\Big) c_{i_1} \in R, \qquad \Pi_{\mathrm{cyc}} := \prod_{m=1}^r \pi_m, \quad \Omega_{\mathrm{cyc}} := \prod_{m=1}^r (\zeta_m \beta_m) \in \mu_4.$$
Because $v_\varpi(\Pi_{\mathrm{cyc}}) = \sum_{m=1}^r v_\varpi(\pi_m) \ge r \ge 1$ and $v_\varpi(\Omega_{\mathrm{cyc}}) = 0$, the cycle multiplier
$$D_{\mathrm{cyc}} := \Pi_{\mathrm{cyc}} - (-1)^r \Omega_{\mathrm{cyc}} \in R^\times$$
is a **$\varpi$-adic unit** ($v_\varpi(D_{\mathrm{cyc}}) = 0$). Consequently:
$$c_{i_m} \in R, \quad c_{k_m} \in R, \quad \text{and} \quad -v_\varpi(c_{j_m}) \le 2 \qquad \forall m \in \{1, \dots, r\}.$$
In particular, **no directed cycle of 3-cell depth steps can exist at depth $> 2$, so the deep 3-cell step digraph $\mathcal{D}_{\mathrm{step}}(t)$ is strictly a DAG**.

## Description

Theorem 3.3 of `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`. Generalizes the Loopy Bridge-Pseudoforest Self-Pinning Theorem (`S2205`) to arbitrary 1-2-3 cell hypergraphs allowing both opposite-phase halving steps ($\pi_m = 2$, $v_\varpi = 2$) and orthogonal-phase Gaussian steps ($\pi_m = 1 \pm i$, $v_\varpi = 1$): around any directed cycle of length $r \ge 1$, the product $\Pi_{\mathrm{cyc}}$ has valuation $\ge r \ge 1$ while the phase transport $(-1)^r \Omega_{\mathrm{cyc}} \in \mu_4$ has valuation $0$, making their difference a $\varpi$-adic unit that pins the entire cycle to depth $\le 2$.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md` §3.3 (Theorem 3.3).

## History

- 2026-10-22 created in round 31 by agent 11.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: step relations are hypotheses; S2503 to S3815, label only.
- 2026-10-30 Algebra on hypothesised step relations; the bound on $c_{j_m}$ follows from S2500 (attacks/round36-referee/Y3-note.md, N3). attacks/round36-referee/Y3-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N69.md`): Minor. Fixed-point algebra correct. Proof never derives the $c_{j_m}$ bound and $\mathcal D_{\mathrm{step}}$ is undefined; each repaired in one line, and $c_{j_m}\in R$ actually holds. |
- 2026-10-31 Per attacks/round36-referee/referee-N69.md, the proof is pure algebra and these are never invoked; S2205 is left to the repair agents.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
