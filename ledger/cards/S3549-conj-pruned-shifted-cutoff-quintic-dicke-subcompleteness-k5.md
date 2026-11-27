---
id: S3549
kind: conjecture
title: "Sub-completeness of the phantom-free shifted-cutoff deep 3-overlap shadow at k = 5"
status: deprecated
priority: parked
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S0001, S0004, S2342, S2346, S2643, S2880, S3206, S3540, S3541]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3550, S3221, S3743]
proofs: []
referees: []
tags: [conjecture, Dicke, quintic-dicke, deep-shadow, shifted-cutoff, s0045]
superseded_by: S2149
statement_sha: ddb1896150d5378f
---

## Statement

Let $k = 5$ and $T_* = a_N - 1 + \lceil 25/2 \rceil = a_N + 12 = O(\log n)$. For any stabilizer decomposition of $|D^n_5\rangle$ of rank $M \le n^2$, after applying the phantom cluster deletions (`S3188`), unit-modulus edge absorptions (`S3206`), and extended component-collapsed pair-web exchange at shifted cutoff $e_{\mathrm{cut}} = 4$ (`S2958`, `S3540`) at total cost at most $O(n^2)$, the pruned deep 3-overlap shadow $\operatorname{Ov}_3(H_{\mathrm{deep}}^{\mathrm{pruned}}) \setminus U_{\le T_*}$ ($H_{\mathrm{deep}}^{\mathrm{pruned}} \subseteq H_{\ge 5}$) satisfies
$$\left|\Lambda_5 \cap \big(\operatorname{Ov}_3(H_{\mathrm{deep}}^{\mathrm{pruned}}) \setminus U_{\le T_*}\big)\right| \le (1 - \delta)\binom{n}{5}$$
for an absolute constant $\delta \in (0, 1]$ and all sufficiently large $n$.

## Context

This conjecture refines the $\mu_0 = 2$, $k = 5$ case of [[S2149]] by incorporating the full Wave 3 structural pruning of [[S3540]] and [[S3541]] (phantom cluster removal, unit-modulus immunity, shifted cutoff $e_{\mathrm{cut}} = 4$, degree-4 odd phase collapse, degree-6 4-cell collapse, and universal codimension-2 layer-hull drop). By [[S3550]], it implies [[S0045]], [[S0622]], and the project goal [[S0023]].

## History

- 2026-10-29 parked after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 15, Agent 15): verdict Gap: hypothesis cites computation cards; $H^{\mathrm{pruned}}_{\mathrm{deep}}$ undefined; capped at $M\le n^2$ so cannot reach S0045 Rewrite with defined objects before offering it as frontier.
- 2026-10-30 attacks/round35-repair/succ-13-15-report.md: its uses hold deprecated S3540, S3541, so it becomes tainted; reduction S3221, capped form S3743; the review marks it for rewriting.
- 2026-10-30 attacks/round35-repair/W2-K-report.md: S3188 is dropped so that it does not show tainted.
