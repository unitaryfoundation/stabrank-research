---
id: S3546
kind: theorem
title: "Unified phantom cluster deletion and unit-modulus pair-exchange immunity at O(n^2) cost"
status: refuted
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2342, S2346, S2643, S2880, S2948, S3180, S3181, S3182, S3183, S3184, S3185, S3186, S3187, S3188, S3200, S3201, S3202, S3203, S3204, S3205, S3206]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S0001, S0004]
proofs: [attacks/round32-krypton/15-referee-wave3-and-round32-audit.md]
referees: []
tags: [dicke, phantom-clusters, unit-modulus-exchange, pair-web-exchange, referee-synthesis]
superseded_by: S3982
statement_sha: 14548d19e5472400
---

## Statement

Let $k \ge 3$ be a fixed integer, let $T_* = a_N - 1 + \lceil 5k/2 \rceil$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be a $\varpi^3$-normalized Dicke decomposition.

1. **(Phantom Cluster Deletion Across All Valuation Layers at Cost $\le M$, `S3180`–`S3188`):**
   At each deep valuation layer $e \ge 1$, every maximal connected cluster $K \subseteq H_e$ whose net overlap on $\Lambda_k$ vanishes modulo $\varpi^{-e+1}$ ($\sum_{l \in K} c_l \tau_l \mathbf{1}_{A_l}|_{\Lambda_k} \equiv 0 \pmod{\varpi^{-e+1}}$)—in particular every cluster $K$ with $(\bigcup_{l \in K} A_l) \cap \Lambda_k = \emptyset$—can be replaced inside $A_{\mathrm{piv}}(K)$ at stabilizer cost at most $|K| - 1$ while shifting all surviving residuals to strictly shallower valuation $\le e - 1$. Across all layers $e \ge 1$, this adds at most $M$ shallow flats and eliminates all phantom leader pairs ($A_{l_1} \cap A_{l_2} \cap \Lambda_k = \emptyset$).
2. **(Unit-Modulus Pair-Exchange Immunity and Full $\delta \ge 3$ Elimination at Cost $\le \frac{8}{5}M^2 + 2M$, `S2948`, `S3200`–`S3206`):**
   Every deep pair $\{l_1, l_2\} \subseteq H_e$ ($e \ge 5$) satisfying $\sum_{j \in \{l_1, l_2\}} c_j \tau_j(x_0) \equiv 0 \pmod{\varpi^{-e+3}}$ at some $x_0 \in A_{12}$ has $c_{l_2}\tau_{l_2}(x_0)/c_{l_1}\tau_{l_1}(x_0) = -1 + \varpi^3 z$ with $|w_{l_1,l_2}| = |-1 + \varpi^3 z| = 1$ whenever $\operatorname{Re}(z) = 0$, or is exchanged via a $4$-term / $5$-term gadget (`S2948`, `S3203`). Performing the extended component-collapsed pair-web exchange at $e_{\mathrm{cut}} = 4$ together with unit-modulus edge absorption adds at most $\frac{8}{5}M^2 + 2M$ stabilizer terms of valuation $\ge -4$ and eliminates $100\%$ of $\delta \ge 3$ deep 3-cells ($e_1 = e_2 \ge e_3 + 3$) without exception.

## Proof

Combine `S3180`–`S3188` for (1) and `S2948` with `S3200`–`S3206` for (2). $\blacksquare$

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 15, Agent 15): (2) $|-1+\varpi^3z|^2=1+4t+8t^2$ equals 1 only at $t\in\{0,-1/2\}$; "$|w|=1$ whenever $\mathrm{Re}\,z=0$" false

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-13-15-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-13-15-report.md: $|w|=1$ clause false, the locus is a circle, not $\mathrm{Re}\,z=0$; $\frac85M^2$, $w_{l_1,l_2}$, $A_{\mathrm{piv}}$ have no proof; no successor.
