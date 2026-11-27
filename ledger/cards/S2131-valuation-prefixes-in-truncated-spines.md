---
id: S2131
aliases: [S2131]
kind: proposition
title: "Valuation prefixes lie in truncated spines in same-mode sign chains"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S0164, S0920, S0923, S2127, S4212]
assumes: []
concludes: []
related: [S2128, S2129, S2130]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]
superseded_by:
tags: [valuation-filtration, truncated-spine, carry-recursion, same-mode-chain]
statement_sha: 9482636b50227e82
---

## Statement

Let $V$ be the span of a same-mode sign chain satisfying hypotheses (i) and (iii) of `S0920` with levels $0, \dots, L$, and let $t = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$ have presented depth $e = \max_{l \in [M]} (-v_\varpi(b_l)) \ge 1$.

1. **(Level bound on valuations):** For every level $k \in \{0, \dots, L\}$ and every block $b$ at level $k$, the owned pieces $B_{F_b}$ (or $u^0_b$ if $k=0$) and $u'_b$ have coefficients $x_{F_b}, y_b \in \mathbb{Z}[1/2]$ satisfying
   $$-v_\varpi(x_{F_b}) \le 2(L - k + 1), \qquad -v_\varpi(y_b) \le 2(L - k + 1).$$
2. **(Valuation prefixes lie in truncated spines):** For every integer $1 \le r \le L$ with $2r < e$, the valuation prefix $W_{e - 2r - 1} = \{l \in [M] : -v_\varpi(b_l) \ge 2r + 1\} = \{l \in [M] : -v_\varpi(b_l) \ge 2r + 2\}$ (`S0164`, `S0165`) satisfies
   $$W_{e - 2r - 1} \subseteq W_{\le L - r}.$$
   In particular, for $r = 1$ ($e \ge 4$), $W_{e - 3} = \{l \in [M] : v_\varpi(b_l) \le -4\} \subseteq W_{\le L - 1}$ contains no leaf pieces ($k = L$).
3. **(Carry rank bound via `S0165`):** When $W_{e - 2r - 1} = W_{\le L - r}$, the carry $c_{e - 2r - 1} = \varpi^{2r} t_{\le L - r}$ is a non-zero scalar multiple of the truncated-spine vector $t_{\le L - r}$ of `S2127`, so `S2127`(1) directly bounds the carry rank:
   $$\chi(c_{e - 2r - 1}) = \chi(t_{\le L - r}) \le |W_{e - 2r - 1}| - \sum_{k=0}^{L - r - 1} \beta_k + \beta^{\mathrm{nf}}_{L - r},$$
   which is strictly less than $|W_{e - 2r - 1}|$ (contradicting `S0165`(2)'s requirement $\chi(c_j) = |W_j|$ for rank-attaining $t$) whenever $\beta^{\mathrm{nf}}_{L - r} < \sum_{k=0}^{L - r - 1} \beta_k$.

## Notes

Proposition 3.2 of `attacks/round30-structure/23-cell-01-rank.md`. Unifies the valuation-prefix carry theorem `S0165` with the Truncated-Spine Edge Theorem `S2127`: in any same-mode chain, the valuation filtration $W_{e - 2r - 1}$ is subordinate to the level filtration $W_{\le L - r}$.

## History

- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.8): valuation prefixes in truncated spines verified. Status set to refereed.
- 2026-10-31 Edge S0165 re-pointed to S4212: clause 3 cites part (2), unchanged and same label; see attacks/round36-referee/Y5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
