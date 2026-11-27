---
id: S2663
aliases: [S2663]
kind: theorem
title: "One-step top-shell coefficient shift c_l -> c_l - varpi^-E_max and depth-3 collapse on original high flats"
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S2342, S4120]
assumes: []
concludes: []
related: [S2343, S2506, S2664, S2665, S2666]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N06.md]
superseded_by:
tags: [top-shell, coefficient-shift, depth-collapse, valuation-induction, dicke-state, round31]
statement_sha: 184dfa2cc8f1e293
---

## Statement

In the setting of [[S2661]] and [[S2662]], suppose $E_{\max} \ge 3$ and all high pieces $l \in H$ ($\dim A_l > T_*$) are $\varpi^3$-normalized via [[S2342]](1) as $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R$). Define the shifted high coefficients $(\tilde{c}_l)_{l \in H}$ by
$$\tilde{c}_l := \begin{cases} c_l - \varpi^{-E_{\max}} = \varpi^{-(E_{\max}-3)} r_l & \text{if } l \in H_{\max}, \\ c_l & \text{if } l \in H \setminus H_{\max}. \end{cases}$$
Then:

1. **(Uniform Depth Drop by $\ge 3$ on $H_{\max}$ Without Creating New Flats):**
   Every top-shell piece $l \in H_{\max}$ satisfies $\tilde{c}_l \in \varpi^{-(E_{\max}-3)} R$ (i.e. $-v_\varpi(\tilde{c}_l) \le E_{\max} - 3$), so the maximum $\varpi$-adic depth of $(\tilde{c}_l)_{l \in H}$ on the original high flats $\{A_l\}_{l \in H}$ satisfies
   $$\widetilde{E}_{\max} := \max_{l \in H}\big(-v_\varpi(\tilde{c}_l)\big) \le \max\Big(E_{\max} - 3,\ \max_{l \in H \setminus H_{\max}} e_l\Big) \le E_{\max} - 1,$$
   with $\widetilde{E}_{\max} \le E_{\max} - 3$ whenever $H_{=E_{\max}-1} = H_{=E_{\max}-2} = \emptyset$.
2. **(Exact Pointwise Agreement Off $\mathcal{N}_{E_{\max}}$ Including on $\Lambda_k \setminus U_{\le T_*}$):**
   For every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$,
   $$\sum_{l \in H} \tilde{c}_l s_l(x) = \mathbf{1}_{\Lambda_k}(x) - \varpi^{-E_{\max}} \Sigma_{E_{\max}}(x).$$
   In particular, $\sum_{l \in H} \tilde{c}_l s_l(x) = \mathbf{1}_{\Lambda_k}(x)$ holds identically on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{N}_{E_{\max}})$, where $\mathcal{N}_{E_{\max}} = \{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : \Sigma_{E_{\max}}(x) \ne 0\} \subseteq \operatorname{Ov}_3(H_{\ge E_{\max}-2}) \setminus U_{\le T_*}$.

## Description

Proved in `attacks/round31-argon/19-top-shell-valuation-induction.md` Section 4 (Theorem 4.1). Subtracting the leading $\varpi$-adic term $\varpi^{-E_{\max}}$ from every coefficient in the top shell $H_{\max}$ reduces the valuation depth of all pieces in $H_{\max}$ by at least $3$ on the original high flats $\{A_l\}_{l \in H_{\max}}$, while preserving the exact value $\mathbf{1}_{\Lambda_k}(x)$ at every point of $\mathbb{F}_2^n \setminus U_{\le T_*}$ (both inside and outside $\Lambda_k$) where $\Sigma_{E_{\max}}(x) = 0$.

## Evidence

- `attacks/round31-argon/19-top-shell-valuation-induction.md` §4 (Theorem 4.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 19.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N06.md`): Correct. The definitions give the depth drop and the pointwise formula; the inclusion needs only S2662(3), which stands. |
- 2026-10-30 Round 36: needs clause 3 of S2662 only, which stands; re-pointed to S4120, and uses trimmed per N06; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
