---
id: S3538
slug: unconditional-logarithmic-depth-bound-cnot-compatible-lifts-phantom-collapsible-hypergraphs
kind: theorem
status: stated
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["lossless-lifts", "logarithmic-depth", "phantom-collapsible", "cnot-compatible", "S1322"]
uses: [S3727, S4274, S4411]
title: Unconditional logarithmic depth bound e_min(c) <= 2 log_2 chi(c) + 2 for CNOT-compatible lifts on phantom-collapsible hypergraphs
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
statement_sha: 9f4db835698310fc
related: [S0925, S1322, S4413]
---

# S3538: Unconditional logarithmic depth bound e_min(c) <= 2 log_2 chi(c) + 2 for CNOT-compatible lifts on phantom-collapsible hypergraphs

## Statement
Let $c \in V \cap \{0,1\}^{2^n}$ be a target $0/1$ vector with $\chi(c) = M = \dim_K V$, and suppose $\tilde{t}(x, y) = \sum_{l=1}^M \gamma_l \tilde{s}_l(x, y) \in \{0,1\}^{2^{n+k}}$ is a lossless $k$-ancilla lift of $c$ ($\chi(\tilde{t}) = M$, $v_\varpi(2^{d_0}\gamma_l) = -e_l$) such that:
1. **(Cylinder Confinement):** $\mathrm{supp}(\tilde{s}_l) \subseteq A_l \times \mathbb{F}_2^k$ for all $l \in [M]$ (`S3530`, `S3536`);
2. **(Global CNOT Fiber Compatibility):** There exists an affine map $y_{\mathrm{glob}} : \mathbb{F}_2^n \to \mathbb{F}_2^k$ such that $(x, y_{\mathrm{glob}}(x)) \in \mathrm{supp}(\tilde{s}_l)$ for all $l \in [M]$ and all $x \in A_l$ (`S3534`, which holds automatically whenever $\mathrm{supp}(\tilde{s}_l) = A_l \times F_l$ shares a common point $y^* \in \bigcap_l F_l$ or when the cluster hypergraph is a bridge forest / level-stratified chain);
3. **(Phantom-Collapsible Hypergraph):** The pullback configuration $(B'', t^{(0)})$ on $\mathbb{F}_2^n$ defined by $t^{(0)}(x) := \tilde{t}(x, y_{\mathrm{glob}}(x)) \in \{0,1\}^{2^n}$ and $s''_l(x) \propto \tilde{s}_l(x, y_{\mathrm{glob}}(x))$ is phantom-collapsible above shell $2$ (`S3525`).

Then the valuation depth of $c$ (and of $\tilde{t}$) is unconditionally bounded by
$$e^{\min}(V, c) \le E_{\max} \le 2\log_2 M + 2 = 2\log_2 \chi(c) + 2.$$
In particular, no target $c$ with $e^{\min}(V, c) > 2\log_2 \chi(c) + 2$ can admit a lossless $k$-ancilla lift satisfying (1)–(3).

## Proof Summary
Pulling back $\tilde{t}(x, y)$ along the affine graph section $x \mapsto (x, y_{\mathrm{glob}}(x))$ yields $t^{(0)}(x) = \sum_{l=1}^M \gamma'_l s''_l(x) \in \{0,1\}^{2^n}$, where each $s''_l$ is a normalized stabilizer state on $A_l$ and $e'_l = \max\{0, -v_\varpi(\gamma'_l)\} = e_l$. Applying Theorem `S3528` to $(B'', t^{(0)})$ immediately gives $\max_l e_l \le 2\log_2 M + 2$.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 2.6(3).

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): verdict Gap: bounds a given basis's depth by S3528's $e^{\min}$ bound; imports S3530
- 2026-10-30 attacks/round35-repair/succ-14-report.md: missing a log bound for the pullback $t^{(0)}$, a case of S0925, needing rank attainment.
- 2026-10-31 Uses only the definition, now S4274; its own gap stands. attacks/round36-referee/Y11-report.md.
- 2026-10-31 Still open: at $k=0$ it is a log bound on every rank-attaining phantom-collapsible decomposition; the pullback may lose rank. Partial result S4413; see attacks/round38-prove/P10-report.md.
