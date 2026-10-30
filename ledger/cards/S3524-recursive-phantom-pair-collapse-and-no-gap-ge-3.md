---
id: S3524
slug: recursive-phantom-pair-collapse-and-no-gap-ge-3-theorem-m-cells
kind: theorem
status: refuted
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["m-cells", "phantom-collapse", "no-gap-3", "parity", "01-depth"]
uses: [S3521, S3523, S2501]
title: Recursive phantom-pair collapse and No-Gap->=3 theorem on m-cell hypergraphs
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
superseded_by: S3726
statement_sha: 9c699dcdc8a6f128
related: [S0925]
---

# S3524: Recursive phantom-pair collapse and No-Gap->=3 theorem on m-cell hypergraphs

## Statement
Let $\Omega_T \ne \emptyset$ be any realised $m$-cell ($m = |T| \ge 1$) for $t = \sum_{l=1}^M c_l s_l \in \{0,1\}^{2^n}$, ordered by $e_1 \ge e_2 \ge \dots \ge e_m$.
1. **(Odd Top-Shell Multiplicity Prohibition):** At any stage of recursive local phantom-pair reduction on $\Omega_T$, if the top active shell is $e_{\mathrm{top}} \ge 1$, the number of residual pieces in $T_{\mathrm{red}}$ at shell $e_{\mathrm{top}}$ must be **even** ($|\{l \in T_{\mathrm{red}} : e_l = e_{\mathrm{top}}\}| \equiv 0 \pmod 2$). No profile of the form $((2k+1) + \text{lower})$ can exist on a non-empty cell.
2. **(Recursive Collapse Across Gaps $\ge 3$):** Whenever the top two residual pieces $\{l_1, l_2\}$ of $T_{\mathrm{red}}$ satisfy $e_1 = e_2 > e_3$ with gap $\delta_{13} = e_1 - e_3 \ge 3$, $\{l_1, l_2\}$ is an approximate local phantom pair modulo $\varpi^{-(e_1-3)}R$ on $\Omega_T$. By `S3521`(3), $\tilde{s}_{l_1} = \zeta_{12}\tilde{s}_{l_2}$ on $W_T = \operatorname{aff}(\Omega_T)$, and replacing $\{l_1, l_2\}$ by the single effective piece $c_{\mathrm{eff}}\tilde{s}_{l_2}$ ($c_{\mathrm{eff}} = c_{l_1}\zeta_{12} + c_{l_2}$) at valuation $e_{\mathrm{eff}} \le e_3$ strictly reduces $|T_{\mathrm{red}}|$ by $1$ (or by $2$ if $c_{\mathrm{eff}} = 0$).
3. **(No-Gap-$\ge 3$ Law on the Reduced Cell $T_{\mathrm{red}}^*$):** Iterating (2) until the top pair of $T_{\mathrm{red}}^*$ is no longer a local phantom pair modulo $\varpi^{-(e_1^*-2)}R$, if $T_{\mathrm{red}}^*$ has a strict step $e_1^* = e_2^* > e_3^*$, then the step size satisfies $\delta^* = e_1^* - e_3^* \in \{1, 2\}$.

## Proof Summary
Part (1) follows by multiplying $\sum_{l \in T_{\mathrm{red}}} c_l s_l(x) \in \{0,1\}$ by $\varpi^{e_{\mathrm{top}}}$ and reducing modulo $\varpi R$: each piece at $e_{\mathrm{top}}$ contributes an odd Gaussian unit $\equiv 1 \pmod{\varpi R}$, so the sum is $\equiv |\{l : e_l = e_{\mathrm{top}}\}| \equiv 0 \pmod 2$. Parts (2) and (3) follow by induction on $|T_{\mathrm{red}}|$ using `S3521`(3).

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 1.5.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-14-report.md`, under this card.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): verdict Minor: uses only the $d=3$ instance of S3521(3); stopping rule inconsistent but conclusion holds Status unchanged.
- 2026-10-30 attacks/round35-repair/succ-14-report.md: sealed clause 2 states the conclusion on $W_T$, which Example E refutes (depths $(4,4,1,1)$, ratio $(-1)^{q_0}$ on $W_T$); clauses 1, 3 hold; successor S3726.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: clause 1 is S2501(2); otherwise with succ-14.
