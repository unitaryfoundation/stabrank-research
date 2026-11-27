---
id: S3544
kind: theorem
title: "Unified leader-pair absorption and relative-fibre hub slicing across deep 3-cell stars"
status: deprecated
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2342, S2643, S2681, S2682, S2880, S3060, S3061, S3062, S3063, S3064, S3065, S3066, S3163, S3165]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S0001, S0004, S3002, S3106, S3225]
proofs: [attacks/round32-krypton/15-referee-wave3-and-round32-audit.md]
referees: []
tags: [Dicke, leader-pair-star, relative-fibre, hub-slicing, referee-synthesis]
superseded_by: S4320
statement_sha: 24ccd878dfcab38b
---

## Statement

Let $k \ge 3$ be a fixed integer, let $T_* = a_N - 1 + \lceil 5k/2 \rceil$, and let $P = \{l_1, l_2\} \subseteq H_e$ ($e \ge 5$) be a leader pair with hub flat $A_{12} = A_{l_1} \cap A_{l_2}$ and layer hull $A_{12}^{(k)}$ of dimension $d_{12} = d^{(k)}(A_{12})$.

1. **(Leader-Pair Star Absorption and Distinct-Fibre Injection into $\operatorname{Ov}_4$, `S3060`–`S3063`, `S3160`):**
   Every surviving deep 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ with leader pair $P = \{l_1, l_2\}$ satisfies $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq (A_{12} \setminus U_{\le T_*}) \cap \Lambda_k$, and any point $x \in A_{12} \setminus U_{\le T_*}$ covered by two distinct followers $l_3 \ne l_3'$ lies in $\operatorname{Ov}_4(H_{\mathrm{deep}})$. Thus the active 3-cells with leader pair $P$ partition into pairwise disjoint subsets of $(A_{12} \setminus U_{\le T_*}) \cap \Lambda_k$ together with points in $\operatorname{Ov}_4(H_{\mathrm{deep}})$:
   $$\left|\Lambda_k \cap \bigcup_{l_3 \in \mathcal{F}(l_1, l_2)} (C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus (\operatorname{Ov}_4(H_{\mathrm{deep}}) \cup U_{\le T_*}))\right| \le |A_{12} \cap \Lambda_k| \le D_k(d_{12}).$$
2. **(Relative-Fibre Rank Dichotomy and Quadratic Hub Slicing Bound, `S3161`–`S3167`):**
   Decompose the followers $l_3 \in \mathcal{F}(l_1, l_2)$ into $A_{123}^{(k)} = A_{12}^{(k)} \cap \ker(r_{l_3})$, where $\rho(l_3) = \dim\operatorname{span}(r_{l_3}) \ge 2$ (`S3140`).
   - All followers sharing the same restriction subspace $W \subseteq (A_{12}^{(k)})^*$ of rank $\rho \ge 2$ occupy disjoint parallel cosets of $\ker(W)$ inside $A_{12}^{(k)}$, so their total disjoint $\Lambda_k$-union is bounded by $|A_{12} \cap \Lambda_k| \le D_k(d_{12})$.
   - Across distinct restriction subspaces $W_1, \dots, W_s$ not absorbed into $\operatorname{Ov}_4(H_{\mathrm{deep}})$, pairwise intersections lie in $\operatorname{Ov}_4(H_{\mathrm{deep}})$, yielding the hub-star bound
     $$\sum_{P = \{l_1, l_2\} \in E_{\mathrm{lead}}} \left|\Lambda_k \cap \bigcup_{l_3 \in \mathcal{F}(P)} (C_{P \cup \{l_3\}}^{\mathrm{deep}} \setminus (\operatorname{Ov}_4(H_{\mathrm{deep}}) \cup U_{\le T_*}))\right| \le |E_{\mathrm{lead}}| \cdot D_k(d_{12}^{\max}).$$

## Proof

Combine `S3060`–`S3066` for (1) and `S3160`–`S3167` for (2). $\blacksquare$

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 15, Agent 15): verdict Unverifiable: sealed Statements are not the file's Theorems 4.1-4.9; cited ranges are on unrelated topics (route numbers permuted)
- 2026-10-30 attacks/round35-repair/succ-13-15-report.md: no proof of the sealed text; clauses map to existing cards; the relative-fibre rank dichotomy and the bound for general $k$ have no card.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: stated; range citations with no step, and "S3160" occurs only in a clause title about leader pairs.
