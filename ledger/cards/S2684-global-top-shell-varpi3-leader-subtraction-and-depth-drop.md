---
id: S2684
aliases: [S2684]
kind: theorem
title: Global top-shell varpi^3-leader subtraction and 3-step depth reduction without flat blowup
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S2342, S2680]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2683, S2686, S2687]
proofs: [attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N07.md]
superseded_by:
tags: [top-shell, leader-subtraction, depth-reduction, component-collapse, flat-preserving, round31, wave2]
statement_sha: 19cfcfd77b11c31e
---

## Statement

In the $\varpi^3$-normalized setting of [[S2680]], suppose $E_{\max} := \max_{l \in H}(-v_\varpi(c_l)) \ge 3$. For each $l \in H_{\max} = H_{=E_{\max}}$, decompose $c_l = \varpi^{-E_{\max}}(1 + \varpi^3 r_l) = \varpi^{-E_{\max}} + \tilde{c}_l$, where $\tilde{c}_l := \varpi^{-(E_{\max}-3)} r_l \in \varpi^{-(E_{\max}-3)} R$, and define the unweighted top-shell sum and the 3-step depth-reduced top-shell web:
$$\Psi_{H_{\max}}(x) := \sum_{l \in H_{\max}} \tau_l(x)\mathbf{1}_{A_l}(x), \qquad \widetilde{G}_H^{\mathrm{top}}(x) := \sum_{l \in H_{\max}} \tilde{c}_l \tau_l(x)\mathbf{1}_{A_l}(x) + \sum_{l \in H_{\le E_{\max}-1}} c_l \tau_l(x)\mathbf{1}_{A_l}(x).$$
Then:
1. **(Flat-Preserving 3-Step Valuation Drop on $H_{\max}$):** The replaced web $\widetilde{G}_H^{\mathrm{top}}$ is supported purely on the **original high flats $\{A_l\}_{l \in H}$** ($\dim A_l > T_*$), reduces the $\varpi$-adic depth of every piece $l \in H_{\max}$ by at least $3$ steps ($-v_\varpi(\tilde{c}_l) \le E_{\max} - 3$), and satisfies $\sum_{l \in H} c_l s_l(x) - \widetilde{G}_H^{\mathrm{top}}(x) = \varpi^{-E_{\max}} \Psi_{H_{\max}}(x)$.
2. **(Exact Vanishing of $\Psi_{H_{\max}}$ Off Top-Shell 4-Overlaps and $\delta \in \{1, 2\}$ Bridges):** Define the exceptional top-shell bridge locus $\mathcal{E}_{\mathrm{top}} := (\operatorname{Ov}_4(H_{\max}) \cup \mathcal{E}_{\delta=1} \cup \mathcal{E}_{\delta=2}) \setminus U_{\le T_*}$, where
   $$\mathcal{E}_{\delta=1} := \bigcup_{\{l_1, l_2\} \in \binom{H_{\max}}{2}} \bigcup_{l_3 \in H_{=E_{\max}-1}} \big(H_{12}^{\mathrm{odd}} \cap A_{l_3}\big),$$
   $$\mathcal{E}_{\delta=2} := \bigcup_{\{l_1, l_2\} \in \binom{H_{\max}}{2}} \left(Q_{12}(+1) \cap \Big(\operatorname{Ov}_2(H_{=E_{\max}-1}) \cup \bigcup_{l_3 \in H_{=E_{\max}-2}} A_{l_3}\Big)\right).$$
   Then at **every** point $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{\mathrm{top}})$, we have $\Psi_{H_{\max}}(x) = 0$ **identically in $\mathbb{Z}[i]$**, and hence
   $$\widetilde{G}_H^{\mathrm{top}}(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \big(U_{\le T_*} \cup \mathcal{E}_{\mathrm{top}}\big).$$
   In particular, if $H_{=E_{\max}-1} = H_{=E_{\max}-2} = \emptyset$, then $\mathcal{E}_{\delta=1} = \mathcal{E}_{\delta=2} = \emptyset$ and $\widetilde{G}_H^{\mathrm{top}}(x) = \mathbf{1}_{\Lambda_k}(x)$ holds at every point of $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_4(H_{\max}))$.

## Description

Exploits the emptiness of $|T_{\max}(x)| \in \{1, 3\}$ on the top valuation shell $H_{\max}$ (`S2680`) together with canonical $\varpi^3$-phase normalization (`S2342`): because every $l \in H_{\max}$ has the identical leading coefficient $\varpi^{-E_{\max}}$ modulo $\varpi^{-(E_{\max}-3)} R$, subtracting $\varpi^{-E_{\max}} \Psi_{H_{\max}}(x)$ globally across all of $H_{\max}$ drops the depth of $H_{\max}$ by $3$ steps on the original flats $\{A_l\}_{l \in H_{\max}}$ with zero error outside $\operatorname{Ov}_4(H_{\max})$ and the $\delta \in \{1, 2\}$ lower-shell intersections.

## Evidence

Proved in `attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md` Section 5 (Theorem 5.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 20.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: only the parity law is used, S2400 and S2680; its bridge loci at gaps 1, 2 have the true phases.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N07.md`): Correct. Cases $|T_{\max}|\in\{0,2\}$ and S2680(2a-c) force $x\in Q_{12}(-1)$ off $\mathcal E_{\mathrm{top}}$. |
- 2026-10-30 Round 36: uses trimmed per referee N07; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
