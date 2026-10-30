---
id: S3521
slug: global-phantom-absence-and-local-phantom-pair-collapse-deep-m-cells
kind: theorem
status: refuted
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["phantom-clusters", "01-depth", "m-cells", "stabilizer-rank", "local-cancellation"]
uses: [S0203, S2502, S2504, S3160, S3162]
title: Global phantom cluster absence in rank-attaining spans and local phantom pair collapse on deep m-cells
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
superseded_by: S3720
statement_sha: be500edf5a24f4e1
related: [S0925]
---

# S3521: Global phantom cluster absence in rank-attaining spans and local phantom pair collapse on deep m-cells

## Statement
Let $t = \sum_{l=1}^M c_l s_l \in \{0,1\}^{2^n}$ be a stabilizer decomposition of a $0/1$ target over $K = \mathbb{Q}(i)$.
1. **(Global Phantom Absence):** If $M = \chi(t)$, then by `S0203` every non-empty subset $P \subseteq [M]$ satisfies $\chi(\sum_{l \in P} c_l s_l) = |P|$; in particular, $t$ contains zero global phantom clusters ($g_P \not\equiv 0$ for all $\emptyset \ne P \subseteq [M]$). Even if $B = (s_1, \dots, s_M)$ is only $K$-linearly independent, $g_P \not\equiv 0$ globally on $\mathbb{F}_2^n$ for all $\emptyset \ne P \subseteq [M]$.
2. **(Exact Local Phantom Pair Deletion on $\Omega_T$):** Let $\Omega_T \ne \emptyset$ be a realised $m$-cell ($m = |T| \ge 4$) with affine hull $W_T = \operatorname{aff}(\Omega_T)$ and restrictions $\tilde{s}_l = s_l|_{W_T}$. If disjoint pairs $P_q = \{l_{q,1}, l_{q,2}\} \subseteq T$ ($1 \le q \le r$) satisfy $c_{l_{q,1}}s_{l_{q,1}}(x) + c_{l_{q,2}}s_{l_{q,2}}(x) = 0$ for all $x \in \Omega_T$, then deleting $\bigsqcup_{q=1}^r P_q$ reduces the boundary equation on $\Omega_T$ to the phantom-reduced cell $T_{\mathrm{red}} = T \setminus \bigsqcup_{q=1}^r P_q$: $\sum_{l \in T_{\mathrm{red}}} c_l s_l(x) = t(x) \in \{0,1\}$.
3. **(Codimension-0 Lock of Approximate Local Phantom Pairs):** If $\{l_1, l_2\} \subseteq T$ ($e_{l_1} = e_{l_2} = e$) satisfies $c_{l_1}s_{l_1}(x) + c_{l_2}s_{l_2}(x) \equiv 0 \pmod{\varpi^{-(e-d)} R}$ on $\Omega_T$ with $d \ge 2$, then $\tilde{s}_{l_1}(x) = \zeta_{12} \tilde{s}_{l_2}(x)$ on $W_T$ for a constant $\zeta_{12} \in \mu_4$, and $(c_{l_1}\zeta_{12} + c_{l_2})\tilde{s}_{l_2}(x)$ is a single effective piece $c_{\mathrm{eff}} \tilde{s}_{l_2}(x)$ at constant valuation $e_{\mathrm{eff}} \le e - d$ across all of $\Omega_T$ (or vanishes identically if $c_{\mathrm{eff}} = 0$).

## Proof Summary
Part (1) follows from `S0203` and linear independence. For Parts (2)–(3), on $W_T = \operatorname{aff}(\Omega_T)$, $\tilde{s}_{l_1}/\tilde{s}_{l_2} = \chi_{12}(x) \in \mu_4$. Congruence modulo $\varpi^{-(e-2)} R$ forces $u_{l_1}\chi_{12}(x) + u_{l_2} \equiv 0 \pmod{\varpi^2 R}$, so $\chi_{12}(x) = -\overline{u_{l_1}} u_{l_2} =: \zeta_{12}$ is constant on $\Omega_T$ and hence on $W_T$, collapsing the pair to $(c_{l_1}\zeta_{12} + c_{l_2})\tilde{s}_{l_2}(x)$.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 1.2.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): part 3 false at $d=2$ ($1=-1\bmod2$); true for $d\ge3$

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-14-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-14-report.md: clause 3 false at $d=2$ and, in the words 'on $W_T$', for every $d$ (Example E); S3720 is the true case, S3721 clause 2, S3722 clause 1.
