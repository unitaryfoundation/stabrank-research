---
id: S3520
slug: minimal-depth-unit-pivot-obstruction-and-zero-discrepancy-prohibition-01-targets
kind: theorem
status: refereed
priority: archived
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["01-depth", "unit-pivot-shift", "loopy-hypergraph", "shell-subtraction", "minimal-depth"]
uses: [S2204, S2640, S3085, S3086, S2342]
title: Minimal-depth unit-pivot obstruction and zero-discrepancy mode prohibition for 0/1 targets
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
referees: [attacks/round36-referee/referee-N74.md]
statement_sha: 0f0539f7f0a899c8
related: [S0925]
---

# S3520: Minimal-depth unit-pivot obstruction and zero-discrepancy mode prohibition for 0/1 targets

## Statement
Let $B = (s_1, \dots, s_M)$ be a $K$-linearly independent family of normalized stabilizer states on $\mathbb{F}_2^n$ ($K = \mathbb{Q}(i)$, $R = \mathbb{Z}_{(1+i)}[i]$, $\varpi = 1+i$) spanning $V = \operatorname{span}_K(B)$, and let $t = \sum_{l=1}^M c_l s_l \in V \cap \{0,1\}^{2^n}$ have maximum valuation depth $E_{\max} = \max_l e_l \ge 3$ ($e_l = \max\{0, -v_\varpi(c_l)\}$). Write each coefficient via the universal $\varpi^3$-normalized shell decomposition (`S2640`) as $c_l = d_l + c_l^{(1)}$ with $d_l = \varpi^{-e_l} u_l$ ($u_l \in \mu_4$) and $v_\varpi(c_l^{(1)}) \ge -(e_l - 3)$.

Let $\mathcal{C} \subseteq H_{\ge e_*}$ be a connected component of pieces linked by active 2-cells and $(2+1)$ 3-cells above cutoff $e_*$ with $\mathcal{C} \cap H_{=E_{\max}} \ne \emptyset$.
1. **(Zero-Discrepancy Prohibition):** If every 2-cell and 3-cell in $\mathcal{C}$ satisfies the unit-pivot propagation laws (`S3085`, `S3086`), every downward $(2+1)$ 3-cell leaving $\mathcal{C}$ has step $\delta_b \ge 3$ (so $d_{l_1}s_{l_1} + d_{l_2}s_{l_2} = 0$ on $\Omega_b$), and $\sum_{l \in T \cap \mathcal{C}} d_l s_l|_{\Omega_T} \equiv 0$ on every realised cell $\Omega_T$ with $|T| \ge 4$ (and no cell has $|T \cap \mathcal{C}| = 1$), then $\Delta_{\mathcal{C}}(x) := \sum_{l \in \mathcal{C}} d_l s_l(x)$ vanishes identically on $\mathbb{F}_2^n$, contradicting the linear independence of $B$.
2. **(Minimal-Depth Pinning Theorem):** In any basis $B$ attaining $e^{\min}(V, t) = E_{\max}$ with minimal top-shell size $|H_{=E_{\max}}|$, every top-shell 2–3 connected component $\mathcal{C} \subseteq H_{=E_{\max}}$ must be pinned by either (a) a downward $(2+1)$ 3-cell step of size $\delta \in \{1, 2\}$ into shell $E_{\max}-1$ or $E_{\max}-2$, or (b) an active boundary cell $\Omega_T$ with $|T| \ge 4$ on which $\sum_{l \in T \cap \mathcal{C}} d_l s_l|_{\Omega_T} \not\equiv 0$.

## Proof Summary
By `S2640`, on any 2-cell $\Omega_{\{l_1, l_2\}}$ at shell $e \ge 3$, $c_{l_1}s_{l_1} + c_{l_2}s_{l_2} \in R$ implies $u_{l_1}\zeta_{12} + u_{l_2} \equiv 0 \pmod{\varpi^3 R}$, which for units in $\mu_4$ forces exact equality $u_{l_1}\zeta_{12} + u_{l_2} = 0$, hence $d_{l_1}s_{l_1} + d_{l_2}s_{l_2} = 0$ identically on $\Omega_{\{l_1, l_2\}}$. The same holds on any $(2+1)$ 3-cell with $\delta_b \ge 3$ or internal unit-pivot shift (`S3085`–`S3086`). If no $\delta \in \{1, 2\}$ step or non-cancelling $\ge 4$-cell boundary exists, $\Delta_{\mathcal{C}}(x)$ vanishes on all cells $\Omega_T$ ($|T| \ge 1$) and hence on $\mathbb{F}_2^n$, contradicting linear independence of $B$ (or allowing exchange/coeff shift to drop $\mathcal{C}$ to $\le E_{\max}-3$).

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 1.1.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): verdict Minor: S2506(2)'s argument plus an (O3) clause for $\ge4$-cells; mod-$\varpi^3$ injectivity checked; S3085/S3086/S2640 cited for things they do not state Status unchanged.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: its proof redoes the S2506(2) argument in place and does not cite it as a step.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N74.md`): Minor. Every cell checked by (P) and (F): clause 2 holds for any basis, minimality unused. Repairs: "each coefficient" must exclude $v_\varpi(c_l)>0$; the route never derives "no cell with $|T\cap\mathcal C|=1$". |
- 2026-10-31 Per attacks/round36-referee/referee-N74.md, the normal form $\alpha=u+\varpi^3\beta$ is S2342(1), which S2640 assumes without stating; S2505 and S2507 are never invoked.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
