---
id: S2501
aliases: [S2501]
kind: theorem
title: "Iterated residue-parity law and effective pair-collapse on general m-cells"
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0100, S2100, S2120, S2500]
assumes: []
concludes: []
related: [S0925, S2502, S2503, S2504]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: [attacks/round35-repair/referee-R04.md]
superseded_by:
tags: [residue-parity, pair-collapse, effective-cell, three-way-cell, valuation-tying, round31]
statement_sha: db619af8d463d921
---

## Statement

Let $t = \sum_{l=1}^M c_l s_l \in R^{2^n}$ and let $\Omega_T \ne \emptyset$ ($T \in \mathcal{T}$) be a realised cell with $e_T = \max_{l \in T}(-v_\varpi(c_l)) \ge 1$.

1. **(Automatic depth drop of any top-depth pair):** For any two pieces $i, j \in T_{\max}$ ($e_i = e_j = e_T$) and any $\zeta \in \mu_4$, the combined coefficient $\tilde{c}_{ij}(\zeta) := c_i \zeta + c_j$ satisfies $-v_\varpi(c_i \zeta + c_j) \le e_T - 1$.
2. **(Iterated parity law after constant-ratio pair collapse):** Suppose a subset $P = \bigsqcup_{s=1}^r \{i_s, j_s\} \subseteq T$ consists of $r$ disjoint pairs such that on $\Omega_T$, each pair has a constant phase ratio $\tau_{i_s}(x)/\tau_{j_s}(x) \equiv \zeta_s \in \mu_4$ ($\forall x \in \Omega_T$). Let $\widetilde{T} := \{p_1, \dots, p_r\} \sqcup (T \setminus P)$ ($|\widetilde{T}| = |T| - r$) be the effective piece set on $\Omega_T$ with effective coefficients $\tilde{c}_{p_s} := c_{i_s}\zeta_s + c_{j_s}$ ($1 \le s \le r$) and $\tilde{c}_l := c_l$ ($l \in T \setminus P$), and let $e'_T := \max_{u \in \widetilde{T}} (-v_\varpi(\tilde{c}_u))$. If $e'_T \ge 1$, then the number of effective terms attaining depth $e'_T$ is **even**:
   $$\big|\{u \in \widetilde{T} : -v_\varpi(\tilde{c}_u) = e'_T\}\big| \equiv 0 \pmod 2.$$
3. **(Exact Cancel-to-Third-Piece Law on Single-Atom 3-Cells):** On any realised 3-cell $T = \{i, j, k\} \in \mathcal{T}$ with $e_i = e_j = e_T > e_k$ on which $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij} \in \mu_4$ is constant on $\Omega_{\{i,j,k\}}$, the effective 2-term sum $(c_i\zeta_{ij} + c_j)\tau_j(x) + c_k\tau_k(x) = t(x)$ satisfies:
   $$-v_\varpi(c_i \zeta_{ij} + c_j) = -v_\varpi(c_k) = e_k \quad (\text{if } e_k \ge 1), \qquad \text{and} \qquad c_i \zeta_{ij} + c_j \in R \quad (\text{if } e_k \le 0).$$

## Description

Theorem 1.2 of `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`. Shows that the Even-Top-Multiplicity Law (`S2500`) iterates down the valuation filtration whenever top-depth pairs are phase-locked on $\Omega_T$: collapsing each constant-ratio pair $\{i_s, j_s\}$ into $(c_{i_s}\zeta_s + c_{j_s})\tau_{j_s}$ yields a smaller sum of unit-phase terms on $\Omega_T$, to which `S2500` applies verbatim. On a single-atom 3-cell $\Omega_{\{i,j,k\}}$, this reduces the 3-term equation to an effective 2-cell between $\tilde{c}_{ij} = c_i\zeta_{ij} + c_j$ and $c_k$, forcing their valuations to tie whenever $e_k \ge 1$.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md` §1.2 (Theorem 1.2).

## History

- 2026-10-22 created in round 31 by agent 11.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R04.md`): Correct. Clause 1 is unit plus unit mod $\varpi$; clause 2 is S2500's pointwise argument on the collapsed sum; clause 3 covers both $e_k\ge1$ and $e_k\le0$. |
- 2026-10-30 The proof is the parity law on collapsed sums; S2122 is not invoked. attacks/round36-referee/Y3-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
