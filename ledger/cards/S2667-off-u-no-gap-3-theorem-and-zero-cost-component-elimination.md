---
id: S2667
aliases: [S2667]
kind: theorem
title: "Off-U_<=T* No-Gap->=3 Theorem and zero-cost elimination of defect-free top-shell components"
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S2660, S2666, S4120]
assumes: []
concludes: []
related: [S2343, S2401, S2502, S2663, S2664, S2665]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N06.md]
superseded_by:
tags: [no-gap-theorem, top-shell, component-elimination, minimality-obstruction, dicke-state, round31]
statement_sha: ccd67f6d6494adc3
---

## Statement

In the setting of [[S2666]], let $\mathcal{K} \subseteq H_{\max}$ ($E_{\max} \ge 3$) be a connected component of the extended top-shell graph $\widehat{\Gamma}_2(H_{\max})$, with unweighted component sum $\Psi_{\mathcal{K}}(x) := \sum_{l \in \mathcal{K}} s_l(x)$ and off-$U_{\le T_*}$ defect locus $\mathcal{N}(\mathcal{K}) := \{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : \Psi_{\mathcal{K}}(x) \ne 0\}$. Then:

1. **(Confinement of Component Defect Locus $\mathcal{N}(\mathcal{K})$):**
   At every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ where $|T_{\max}(x)| \le 2$ and $T_{=E_{\max}-1}(x) = T_{=E_{\max}-2}(x) = \emptyset$, we have $\Psi_{\mathcal{K}}(x) = 0$. Consequently,
   $$\mathcal{N}(\mathcal{K}) \subseteq \Big(\operatorname{Ov}_4(H_{\max}) \cup \big(\operatorname{Ov}_2(H_{\max}) \cap \operatorname{Ov}_1(H_{=E_{\max}-1} \sqcup H_{=E_{\max}-2})\big)\Big) \cap \Big(\bigcup_{l \in \mathcal{K}} A_l\Big) \setminus U_{\le T_*}.$$
2. **(Zero-Cost Off-$U_{\le T_*}$ Elimination of Defect-Free Components):**
   If $\mathcal{N}(\mathcal{K}) = \emptyset$ (i.e., $\Psi_{\mathcal{K}}(x) = 0$ for all $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$, which holds whenever $\mathcal{K}$ meets neither $\operatorname{Ov}_4(H_{\max}) \setminus U_{\le T_*}$ nor $(H_{=E_{\max}-1} \sqcup H_{=E_{\max}-2}) \setminus U_{\le T_*}$), then replacing $c_l \mapsto c_l - c_{l_*(\mathcal{K})}$ for $l \in \mathcal{K}$ leaves the high sum $\sum_{l \in H} c_l s_l(x)$ **identically unchanged on all of $\mathbb{F}_2^n \setminus U_{\le T_*}$**, removes the root piece $l_*(\mathcal{K})$ from $H$ (reducing $|H|$ by at least $1$), and drops all remaining $l \in \mathcal{K} \setminus \{l_*(\mathcal{K})\}$ to depth $\le E_{\max} - 3$ at zero exceptional-set cost.
3. **(Global Minimality Obstruction):**
   In any rank-minimal decomposition ($M = \chi(D^n_k)$), no non-empty subset $\mathcal{K} \subseteq H_{\max}$ can satisfy $\Psi_{\mathcal{K}}(x) = 0$ for all $x \in \mathbb{F}_2^n$. Hence either $\mathcal{N}(\mathcal{K}) \ne \emptyset$ (forcing $\mathcal{K}$ to step down to $H_{=E_{\max}-1} \sqcup H_{=E_{\max}-2}$ or enter $\operatorname{Ov}_4(H_{\max})$ off $U_{\le T_*}$), or $\emptyset \ne \operatorname{supp}(\Psi_{\mathcal{K}}) \subseteq U_{\le T_*}$ (in which case $\mathcal{K}$ is eliminated off $U_{\le T_*}$ at zero cost by Part 2).

## Description

Proved in `attacks/round31-argon/19-top-shell-valuation-induction.md` Section 8 (Theorem 8.1). Extends the No-Gap-$\ge 3$ Theorem of [[S2506]] to the high web $H$ off $U_{\le T_*}$: any top-shell component $\mathcal{K}$ that avoids both $\operatorname{Ov}_4(H_{\max}) \setminus U_{\le T_*}$ and $(H_{=E_{\max}-1} \sqcup H_{=E_{\max}-2}) \setminus U_{\le T_*}$ has $\Psi_{\mathcal{K}} \equiv 0$ on $\mathbb{F}_2^n \setminus U_{\le T_*}$ and can be collapsed off $U_{\le T_*}$ at zero cost while deleting its root piece $l_*(\mathcal{K})$.

## Evidence

- `attacks/round31-argon/19-top-shell-valuation-induction.md` §8 (Theorem 8.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 19.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: its proof redoes the S2506(2) argument in place and does not cite it as a step.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N06.md`): Correct. (1) is S2666(2) plus parity; (2) the change is $c_{l_*}\Psi_{\mathcal K}$; (3) $\Psi_{\mathcal K}\equiv0$ removes a piece from a rank-attaining decomposition. |
- 2026-10-30 Round 36: needs Branch A of S2662 only, which stands; re-pointed to S4120, and uses trimmed per N06; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
