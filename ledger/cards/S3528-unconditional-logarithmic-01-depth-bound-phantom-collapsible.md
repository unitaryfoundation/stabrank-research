---
id: S3528
slug: unconditional-logarithmic-01-depth-bound-phantom-collapsible-loopy-poset-hypergraphs
kind: theorem
status: refuted
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["01-depth", "logarithmic-bound", "loopy-hypergraph", "phantom-collapsible", "S0925"]
uses: [S2510, S3520, S3524, S3525, S3526]
title: Unconditional logarithmic 0/1 depth bound e_min(V,t) <= 2 log_2 M + 2 on phantom-collapsible loopy poset hypergraphs
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
statement_sha: 4a1c5b3816f71d88
related: [S0925, S2508]
---

# S3528: Unconditional logarithmic 0/1 depth bound e_min(V,t) <= 2 log_2 M + 2 on phantom-collapsible loopy poset hypergraphs

## Statement
Let $V = \operatorname{span}_K(B)$ be an $M$-dimensional stabilizer subspace on $\mathbb{F}_2^n$ ($M \ge 1$), and let $t \in V \cap \{0,1\}^{2^n}$. Suppose that in an exchange-minimal basis $B$ attaining $e^{\min}(V, t) = E_{\max}$, the configuration $(B, t)$ is phantom-collapsible above shell $e_0 = 2$ (`S3525`) and its phantom-reduced step digraph $G_{\mathrm{step}}^{\mathrm{red}}$ (`S3526`) satisfies the loopy binary-splitting lineage property (`S2508`: every downward $(2+1)$ step at depth $e > 2$ merges two distinct top-shell cluster lineages, or any shared ancestor is reducible via cut-ideal elimination `S3527`). Then the minimal valuation depth of $t$ satisfies the unconditional logarithmic bound
$$e^{\min}(V, t) \le 2\log_2 M + 2.$$

## Proof Summary
By `S3520` and `S3525`, every top-shell cluster at $E_{\max} > 2$ initiates a directed path in the strict DAG $G_{\mathrm{step}}^{\mathrm{red}}$ (`S3526`) terminating at shell $\le 2$. Each edge in $G_{\mathrm{step}}^{\mathrm{red}}$ has step size $\delta_b \in \{1, 2\}$ (`S3524`, `S3526`), so a path from $E_{\max}$ to $\le 2$ has length $L \ge (E_{\max} - 2)/2$. At each step, the top tie $e_{l_1} = e_{l_2}$ requires two distinct pieces in the parent cluster, doubling the ancestor piece count $M(v) \ge M(u_1) + M(u_2) \ge 2^{L_v}$ (`S2508`), whence $M \ge 2^L$ and $E_{\max} \le 2L + 2 \le 2\log_2 M + 2$.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 1.7(4).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-14-report.md`, under this card.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): verdict Gap: no descent below the top shell; doubling under a vague "lineage" hypothesis; rank attainment absent; title "unconditional"
- 2026-10-30 attacks/round35-repair/succ-14-report.md: hypotheses hold as sealed on the $L=5$ chain (multiplicity 3, every shared ancestor reducible), $e^{\min}=12>2\log_222+2$; no successor; Evidence from note Section 7.
