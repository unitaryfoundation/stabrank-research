---
id: S2662
aliases: [S2662]
kind: theorem
title: "Exact top-shell pair-vanishing criterion and three-branch classification of |T_max(x)| = 2 off U_<=T*"
status: refuted
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S2342, S2660, S2661]
assumes: []
concludes: []
related: [S2344, S2403, S2502, S2506, S2663, S2664]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4120
tags: [top-shell, pair-vanishing, shell-transfer, phase-anti-alignment, dicke-state, round31]
statement_sha: 7d15ec4e0823a3e0
---

## Statement

In the setting of [[S2661]], assume $E_{\max} \ge 3$ and all high pieces $l \in H$ are $\varpi^3$-normalized via [[S2342]](1). Let $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ be any point where $|T_{\max}(x)| = 2$, say $T_{\max}(x) = \{l_1, l_2\}$. Then:

1. **(Equivalence of Mod-$\varpi^3$ Vanishing and Exact Complex Vanishing on Pair Points):**
   Since $\tau_{l_1}(x), \tau_{l_2}(x) \in \mu_4$, the pair sum $\Sigma_{E_{\max}}(x) = \tau_{l_1}(x) + \tau_{l_2}(x)$ has $v_\varpi(\Sigma_{E_{\max}}(x)) \in \{1, 2, \infty\}$, so
   $$\Sigma_{E_{\max}}(x) \equiv 0 \pmod{\varpi^3 R} \iff \Sigma_{E_{\max}}(x) = 0 \iff \tau_{l_2}(x) = -\tau_{l_1}(x).$$
2. **(Exact Three-Branch Classification of $|T_{\max}(x)| = 2$ by Lower-Shell Interference):**
   At any $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ with $T_{\max}(x) = \{l_1, l_2\}$, exactly one of the following three cases occurs:
   - **Branch A (Exact Pair Cancellation, $\Sigma_{E_{\max}}(x) = 0$):**
     $\varpi \Sigma_{E_{\max}-1}(x) + \varpi^2 \Sigma_{E_{\max}-2}(x) \equiv 0 \pmod{\varpi^3 R} \iff \Sigma_{E_{\max}}(x) = 0 \iff \tau_{l_2}(x) = -\tau_{l_1}(x)$. In particular, whenever $T_{=E_{\max}-1}(x) = \emptyset$ and $|T_{=E_{\max}-2}(x)| \equiv 0 \pmod 2$ (including all points where $T_{=E_{\max}-1}(x) = T_{=E_{\max}-2}(x) = \emptyset$), $\Sigma_{E_{\max}}(x) = 0$ holds identically.
   - **Branch B ($\delta = 1$ Shell Transfer, $v_\varpi(\Sigma_{E_{\max}}(x)) = 1$):**
     $|T_{=E_{\max}-1}(x)| \equiv 1 \pmod 2 \iff v_\varpi(\Sigma_{E_{\max}}(x)) = 1 \iff \tau_{l_2}(x) = \pm i \tau_{l_1}(x)$, which forces $x \in \operatorname{Ov}_2(H_{\max}) \cap \operatorname{Ov}_1(H_{=E_{\max}-1})$.
   - **Branch C ($\delta = 2$ Shell Transfer, $v_\varpi(\Sigma_{E_{\max}}(x)) = 2$):**
     $|T_{=E_{\max}-1}(x)| \equiv 0 \pmod 2$ and $\varpi^{-1}\Sigma_{E_{\max}-1}(x) + \varpi |T_{=E_{\max}-2}(x)| \equiv \varpi \pmod{\varpi^2 R} \iff v_\varpi(\Sigma_{E_{\max}}(x)) = 2 \iff \tau_{l_2}(x) = +\tau_{l_1}(x)$, which forces either $|T_{=E_{\max}-1}(x)| \ge 2$ even or ($T_{=E_{\max}-1}(x) = \emptyset$ and $|T_{=E_{\max}-2}(x)| \ge 1$ odd), so $x \in \operatorname{Ov}_2(H_{\max}) \cap \big(\operatorname{Ov}_2(H_{=E_{\max}-1}) \cup \operatorname{Ov}_1(H_{=E_{\max}-2})\big)$.
3. **(Confinement of the Top-Shell Defect Locus $\mathcal{N}_{E_{\max}}$):**
   The top-shell non-vanishing locus $\mathcal{N}_{E_{\max}} := \{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : \Sigma_{E_{\max}}(x) \ne 0\}$ satisfies
   $$\mathcal{N}_{E_{\max}} \subseteq \Big(\operatorname{Ov}_4(H_{\max}) \cup \big(\operatorname{Ov}_2(H_{\max}) \cap \operatorname{Ov}_1(H_{=E_{\max}-1} \sqcup H_{=E_{\max}-2})\big)\Big) \setminus U_{\le T_*} \subseteq \operatorname{Ov}_3(H_{\ge E_{\max}-2}) \setminus U_{\le T_*}.$$

## Description

Proved in `attacks/round31-argon/19-top-shell-valuation-induction.md` Section 3 (Theorem 3.1). Shows that for any two fourth roots of unity $\tau_{l_1}(x), \tau_{l_2}(x) \in \mu_4$, congruence $\tau_{l_1}(x) + \tau_{l_2}(x) \equiv 0 \pmod{\varpi^3 R}$ is equivalent to exact cancellation $\tau_{l_1}(x) + \tau_{l_2}(x) = 0$ in $\mathbb{C}$. Combined with the 3-shell congruence of [[S2661]] and the even-parity law of [[S2660]], this proves that $\Sigma_{E_{\max}}(x)$ vanishes identically off $U_{\le T_*}$ except where $x$ lies in $\operatorname{Ov}_4(H_{\max})$ or meets $H_{=E_{\max}-1} \sqcup H_{=E_{\max}-2}$.

## Evidence

- `attacks/round31-argon/19-top-shell-valuation-induction.md` §3 (Theorem 3.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N06.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by agent 19.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N06.md`): Wrong. Branch C has a stray $\varpi^{-1}$; the proof gives a different congruence. Explicit web: $v_\varpi(\Sigma_3)=2$ while the sealed left side is the unit $i$. |
- 2026-10-30 Refuted, referee N06: stray factor in Branch C, explicit web. Successor S4120; attacks/round36-referee/Z5-report.md.
