---
id: S2127
aliases: [S2127]
kind: theorem
title: "Truncated-Spine Edge Theorem for same-mode sign chains"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0562, S0920, S0921, S0923, S1060]
assumes: []
concludes: []
related: [S0925, S1063, S1222, S2128, S2129, S2131, S1221, S2126, S2202]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round30-structure/27-referee23-poset-01-depth.md, attacks/round36-referee/referee-N64.md]
superseded_by:
tags: [truncated-spine, same-mode-chain, stabilizer-rank, rank-deficit, branching-profile]
statement_sha: 885aef8854850e22
---

## Statement

Let $V$ be the span of a same-mode sign chain satisfying hypotheses (i) and (iii) of `S0920` (with arbitrary level quadratics $Q_k$ on $Z_p$ at all levels $k$, arbitrary branching profile $(\beta_0, \dots, \beta_L)$, and arbitrary leaf quadratics at level $L$, **without** assuming hypothesis (ii) of `S0920` on any level). Let $M = 2 \sum_{k=0}^L \beta_k = \dim V$, and let $t = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$.

For any cut level $k_0 \in \{0, 1, \dots, L\}$, partition the $M$ basis pieces into $W_{\le k_0}$ (the $2\sum_{k=0}^{k_0} \beta_k$ pieces owned by blocks at levels $0 \le k \le k_0$) and $W_{> k_0}$ (the $2\sum_{k=k_0 + 1}^L \beta_k$ pieces owned by blocks at levels $k > k_0$), and write $t = t_{\le k_0} + t_{> k_0}$ where $t_{\le k_0} = \sum_{l \in W_{\le k_0}} b_l s_l$ and $t_{> k_0} = \sum_{l \in W_{> k_0}} b_l s_l$.

Let $\beta^{\mathrm{nf}}_{k_0} = \#\{p \in \mathcal{B}_{k_0} : \chi(\mathbf{1}_{Z_p}) \ge 2\} \le \beta_{k_0}$ be the number of blocks at level $k_0$ whose child-zone $Z_p$ is non-flat. Then:

1. **(Truncated-spine stabilizer rank bound):**
   $$\chi(t_{\le k_0}) \le \sum_{k=0}^{k_0} \beta_k + \beta_{k_0} + \beta^{\mathrm{nf}}_{k_0} = |W_{\le k_0}| - \sum_{k=0}^{k_0 - 1} \beta_k + \beta^{\mathrm{nf}}_{k_0}.$$
2. **(Global rank-deficit lower bound at cut level $k_0$):** Since $\chi(t_{> k_0}) \le |W_{> k_0}| = 2 \sum_{k=k_0 + 1}^L \beta_k$, subadditivity $\chi(t) \le \chi(t_{\le k_0}) + \chi(t_{> k_0})$ gives, for **every** $k_0 \in \{0, 1, \dots, L\}$,
   $$M - \chi(t) \ge \sum_{k=0}^{k_0 - 1} \beta_k - \beta^{\mathrm{nf}}_{k_0}.$$
3. **(Internal-level non-flatness bound via branching degree):** For every internal level $k_0 \in \{0, 1, \dots, L - 1\}$, every block $p \in \mathcal{B}_{k_0}$ has $Z_p = \bigsqcup_{b \in \mathrm{ch}(p)} F_b$. Whenever $|\mathrm{ch}(p)| \le 1$, $Z_p$ is either empty or a single affine flat $F_b$, so $\chi(\mathbf{1}_{Z_p}) \le 1$ (even if $Q_{k_0}|_{Z_p}$ is non-flat!). Therefore, for every $k_0 \in \{0, 1, \dots, L - 1\}$,
   $$\beta^{\mathrm{nf}}_{k_0} \le \beta^{\mathrm{br}}_{k_0} := \#\big\{p \in \mathcal{B}_{k_0} : |\mathrm{ch}(p)| \ge 2\big\} \le \beta_{k_0},$$
   and consequently
   $$M - \chi(t) \ge \sum_{k=0}^{k_0 - 1} \beta_k - \beta^{\mathrm{br}}_{k_0} \ge \sum_{k=0}^{k_0 - 1} \beta_k - \beta_{k_0}.$$

## Notes

Theorem 2.5 of `attacks/round30-structure/23-cell-01-rank.md`. By cutting the chain at an internal level $k_0 < L$ and keeping the pieces above $k_0$ in their original basis form, this theorem bypasses leaf non-flatness (`S1063`) and internal non-flatness (`S1222`) completely.

## History

- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.7): basis partition and single-child flatness of Z_p for k_0 < L verified. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N64.md`): Minor. Every clause proved. "Owned" must be the route's child-owner convention, not S0920's; the sealed count forces this. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
