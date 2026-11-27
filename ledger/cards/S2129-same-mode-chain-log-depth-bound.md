---
id: S2129
aliases: [S2129]
kind: theorem
title: "S0925 holds with C = 2 on all same-mode sign chains (settles S1222)"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0920, S0923, S2127]
assumes: []
concludes: []
related: [S0925, S1222, S0627, S1063, S2126, S2128, S2131, S1221, S2203]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round30-structure/27-referee23-poset-01-depth.md, attacks/round36-referee/referee-N64.md]
superseded_by:
tags: [S0925, same-mode-chain, logarithmic-depth-bound, rank-attainment, settles-S1222]
statement_sha: 5889e0029ec4f090
---

## Statement

Let $V$ be the span of **any** same-mode sign chain satisfying hypotheses (i) and (iii) of `S0920` (with arbitrary level quadratics $Q_k$ at all levels $k$, arbitrary branching profile $(\beta_0, \dots, \beta_L)$, and arbitrary leaf quadratics at level $L$, without assuming hypothesis (ii) of `S0920`), and let $t \in V \cap \{0,1\}^{2^n}$ be a $0/1$ vector attaining full stabilizer rank $\chi(t) = M = \dim V$.

Let $L' \in \{0, \dots, L\}$ be the deepest level containing a block $b$ whose owned pieces appear in $t$ with non-zero coefficient (if no such block exists, $t = 0$ and $M = 0$). Then:

1. **(Super-exponential active block growth):** For every level $k_0 \in \{1, \dots, L'\}$, the Truncated-Spine Edge Theorem (`S2127`) applied to the active sub-chain on levels $0, \dots, L'$ gives
   $$\beta_{k_0} \ge \beta^{\mathrm{nf}}_{k_0} \ge \sum_{k=0}^{k_0 - 1} \beta_k, \qquad \text{and for } k_0 < L':\quad \beta^{\mathrm{br}}_{k_0} \ge \beta^{\mathrm{nf}}_{k_0} \ge \sum_{k=0}^{k_0 - 1} \beta_k.$$
   By induction on $k_0 \in \{0, 1, \dots, L'\}$,
   $$\sum_{k=0}^{k_0} \beta_k \ge 2^{k_0} \beta_0 \ge 2^{k_0}, \qquad \text{and for } k_0 \ge 1:\quad \beta_{k_0} \ge \beta^{\mathrm{nf}}_{k_0} \ge 2^{k_0 - 1} \beta_0 \ge 2^{k_0 - 1}.$$
2. **(Unconditional logarithmic depth bound $C = 2$):** Consequently,
   $$M = 2 \sum_{k=0}^L \beta_k \ge 2 \sum_{k=0}^{L'} \beta_k \ge 2^{L' + 1} \beta_0 \ge 2^{L' + 1}.$$
   Since the active sub-chain has $L' + 1$ levels, `S0923` gives $e^{\min}(V, t) \le e(B, t) \le 2(L' + 1)$, and therefore
   $$e^{\min}(V, t) \le 2(L' + 1) \le 2 \log_2(M / \beta_0) \le 2 \log_2 M.$$

Thus `S0925` holds with constant $C = 2$ on **every** same-mode sign chain satisfying `S0920`(i),(iii), and the asymptotic question of `S1222` (whether removing hypothesis `S0920`(ii) allows a polynomial-size rank-attaining $0/1$ family with $\omega(\log M)$ depth) is settled negatively.

## Notes

Theorem 2.7 of `attacks/round30-structure/23-cell-01-rank.md`. Removes hypothesis (ii) of `S0920` completely from `S1221` by applying the Truncated-Spine Edge Theorem (`S2127`) simultaneously at all cut levels $k_0 \in \{1, \dots, L'\}$.

## History

- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.7): inductive doubling S_{k_0} >= 2^{k_0} beta_0 and logarithmic depth bound verified. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N64.md`): Minor. Follows from S2127. The depth step needs a three-line repair for blocks with an empty cell; $M$ must be read as the piece count. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
