---
id: S2669
aliases: [S2669]
kind: theorem
title: "Unconditional shell-stratified layer slicing theorem via top-shell valuation induction eliminating pure depth-<=2 overlaps"
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S0047, S2664, S2665, S4060, S3906, S4170]
assumes: []
concludes: []
related: [S0045, S0351, S0622, S2346, S2666, S2667, S2668, S2670, S2671]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N06.md]
superseded_by:
tags: [shell-stratified-slicing, valuation-induction, 3-overlap-pruning, dicke-state, round31]
statement_sha: 188512f59fc8ee58
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix $T_* := a_2 - 1 + \lceil 5k/2 \rceil$ ($a_2 = O(k\log n)$ as in [[S0052]] and [[S2346]]), and define $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = \{l \in [M] : \dim A_l > T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H_{\ge m} := \{l \in H : -v_\varpi(c_l) \ge m\}$. Run the top-shell coefficient shift of [[S2664]] downward from $e = E_{\max}$ to $e = 3$, producing $c_l^{(2)} \in \varpi^{-2} R$ for all $l \in H$. Then:

1. **(Exact Pointwise Equality Outside $\mathcal{E}_2$ Including All Overlaps Restricted to $H_{\le 2}$):**
   The shallow high web $\widetilde{G}_H^{(2)}(x) := \sum_{l \in H} c_l^{(2)} s_l(x)$ is supported on the original high flats $\{A_l\}_{l \in H}$ ($\dim A_l > T_*$), satisfies $\max_{l \in H}(-v_\varpi(c_l^{(2)})) \le 2$, and equals $\mathbf{1}_{\Lambda_k}(x)$ at **every** point $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_2)$, where the shell-defect locus $\mathcal{E}_2 := \bigcup_{e=3}^{E_{\max}} \mathcal{N}_e^{\mathrm{eff}}$ satisfies
   $$\mathcal{E}_2 \subseteq \bigcup_{e=3}^{E_{\max}} \Big(\operatorname{Ov}_4\big(H_{=e}^{\mathrm{eff}}\big) \cup \big(\operatorname{Ov}_2(H_{=e}^{\mathrm{eff}}) \cap \operatorname{Ov}_1(H_{=e-1}^{\mathrm{eff}} \sqcup H_{=e-2}^{\mathrm{eff}})\big)\Big) \setminus U_{\le T_*} \subseteq \big(\operatorname{Ov}_2(H_{\ge 3}) \cap \operatorname{Ov}_3(H_{\ge 1})\big) \setminus U_{\le T_*}.$$
   In particular, every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ with $|T_{\ge 3}(x)| \le 1$ (including all points of $\operatorname{Ov}_3(H_{\le 2})$ that are disjoint from $H_{\ge 3}$) lies outside $\mathcal{E}_2$ and has $\widetilde{G}_H^{(2)}(x) = \mathbf{1}_{\Lambda_k}(x)$.
2. **(Unconditional Shell-Stratified Layer Slicing Inequality):**
   For every cover $E_{\mathrm{strat}} \subseteq \mathbb{F}_2^n$ of $\mathcal{E}_2$ (in particular, for $E_{\mathrm{strat}} = \mathcal{E}_2$), we have $\Lambda_k \subseteq \operatorname{cl}_k(U_{\le T_*} \cup E_{\mathrm{strat}})$, and therefore unconditionally:
   $$\binom{n}{k} \le |L| \cdot D_k\Big(a_2 - 1 + \big\lceil\tfrac{5k}{2}\big\rceil\Big) + h_{\mathcal{E}_2}(k) \le M \cdot D_k\Big(a_2 - 1 + \big\lceil\tfrac{5k}{2}\big\rceil\Big) + h_{\mathcal{E}_2}(k).$$

## Description

Proved in `attacks/round31-argon/19-top-shell-valuation-induction.md` Section 10.1 (Theorem 10.1). Sharpens the unconditional slicing inequality of [[S2343]] and [[S2346]] by replacing the full deep 3-overlap $\operatorname{Ov}_3(H_{\ge 1}) \setminus U_{\le T_*}$ with the shell-stratified defect locus $\mathcal{E}_2 \subseteq (\operatorname{Ov}_2(H_{\ge 3}) \cap \operatorname{Ov}_3(H_{\ge 1})) \setminus U_{\le T_*}$: because shells $e = 1, 2$ are already in $\varpi^{-2} R$ and never shifted, arbitrary-multiplicity overlaps inside $H_{\le 2}$ (as well as equi-shell 3-cells and unperturbed gap-$\ge 3$ cells) incur zero error.

## Evidence

- `attacks/round31-argon/19-top-shell-valuation-induction.md` §10.1 (Theorem 10.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 19.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: clause 2 is S4060 at $e=2$ with $\mathcal F=\{A_l\}_{l\in L}$, $E=\mathcal E_2$. Read $a_2$ as $a_N$ (S3906).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N06.md`): Minor. (1) is S2665 at $e_{\mathrm{sh}}=0$. (2) needs S4060, not sealed S0052, with $a_2=a_N$ by S3906. The closure clause is in S4060's proof, not its Statement. |
- 2026-10-30 Round 36: S2662 reached only through S2664, edge dropped; S3906 added for $a_2=a_N$; uses trimmed per N06; attacks/round36-referee/Z5-report.md.
- 2026-10-30 $k\ge2$: the closure clause of (2) is S4170(3) at $e=2$, which S4060 does not state (N06, Z5); attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
