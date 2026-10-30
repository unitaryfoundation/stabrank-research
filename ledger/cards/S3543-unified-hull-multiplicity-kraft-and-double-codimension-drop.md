---
id: S3543
kind: theorem
title: "Unified hull-multiplicity Kraft conservation and double codimension drop along deep overlap chains"
status: deprecated
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2342, S2820, S2821, S3041, S3042, S3043, S3045]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S0001, S0004, S2825, S2983, S3225]
proofs: [attacks/round32-krypton/15-referee-wave3-and-round32-audit.md]
referees: []
tags: [dicke, hull-multiplicity, kraft-inequality, double-codimension-drop, referee-synthesis]
superseded_by: S2944
statement_sha: b1c33cfac45d8a3f
---

## Statement

Let $k \ge 3$ be a fixed integer, let $T_* = a_N - 1 + \lceil 5k/2 \rceil$, and let $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -1\}$ in a $\varpi^3$-normalized Dicke decomposition.

1. **(Double Layer-Hull Codimension Drop Along Deep Overlap Chains, `S3040`–`S3045`):**
   In every non-trivial deep 3-cell $T = \{l_1, l_2, l_3\}$ ($e_1 = e_2 > e_3$), the leader pair $A_{12} = A_{l_1} \cap A_{l_2}$ satisfies $d^{(k)}(A_{12}) \le \min(d^{(k)}(A_{l_1}), d^{(k)}(A_{l_2})) - 2$, and the 3-way intersection $A_{123}$ satisfies $d^{(k)}(A_{123}) \le d^{(k)}(A_{12}) - 2 \le \min(d^{(k)}(A_{l_1}), d^{(k)}(A_{l_2})) - 4$. In general, any non-redundant $r$-fold deep intersection chain drops layer-hull dimension by at least $2(r - 1)$, forcing $r \le \lfloor (n - T_* - 1)/2 \rfloor + 1$.
2. **(Layer-Hull Multiplicity Decomposition and Kraft Conservation on Coset Trees, `S3120`–`S3124`):**
   Every distinct non-empty layer-hull flat $W \in \mathcal{W}_{\mathrm{hull}}^{(k)}(H_{\mathrm{deep}})$ has multiplicity $m_{\mathrm{hull}}(W) = |\{l \in H_{\mathrm{deep}} : A_l^{(k)} = W\}| \le 2^{\operatorname{codim}_{\mathrm{amb}}(W) - \operatorname{codim}_{\mathrm{hull}}(W)} = 2^{(n - \dim A_l) - (n - 1 - d^{(k)}(W))}$, and across any parallel coset family $\mathcal{C}(V_0) \subseteq \mathcal{W}_{\mathrm{hull}}^{(k)}(H_{\mathrm{deep}})$ with $\dim V_0 = d$:
   $$\sum_{W \in \mathcal{C}(V_0)} m_{\mathrm{hull}}(W) \le M_d \quad\Longrightarrow\quad \left|\Lambda_k \cap \bigcup_{W \in \mathcal{C}(V_0)} W\right| \le M_d D_k(d).$$
3. **(Quadratic Capacity Bound at Bounded Hull Multiplicity, `S3125`–`S3126`):**
   On any subcollection $H' \subseteq H_{\mathrm{deep}}$ whose distinct layer hulls at dimension $d > T_*$ have multiplicity $m_{\mathrm{hull}}(W) \le \mu_{\max}$ and parallel-coset count at most $2^{n-1-d}$, the number of active hulls at dimension $d$ is at most $|H'|$, and if $\sum_{d > T_*} |\mathcal{W}_d(H')| \le C n^2$ then $|H'_{\mathrm{active}} \cap \Lambda_k| \le C n^2 D_k(d_{\max})$.

## Proof

Combine `S3040`–`S3045` for (1) and `S3120`–`S3126` for (2)–(3). $\blacksquare$

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 15, Agent 15): verdict Unverifiable: sealed Statements are not the file's Theorems 4.1-4.9; cited ranges are on unrelated topics (route numbers permuted)
- 2026-10-30 attacks/round35-repair/succ-13-15-report.md: no proof of the sealed text; clauses map to existing cards; $m_{\mathrm{hull}}$ and its Kraft bound are on no other card.
- 2026-10-30 attacks/round35-repair/W2-F-report.md: S3040, S3044 entries dropped; range citation only, the hull drop of clause 1 is in none of S3040-S3045; stays stated.
- 2026-10-30 attacks/round35-repair/W2-I-report.md: proof withdrawn; the card cites the range S3120-S3126 with no step, verdict Unverifiable in the review.
