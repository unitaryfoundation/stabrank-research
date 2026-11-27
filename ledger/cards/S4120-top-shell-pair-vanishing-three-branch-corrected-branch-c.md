---
id: S4120
aliases: [S4120]
kind: theorem
title: Top-shell pair-vanishing criterion and three-branch classification, corrected Branch C
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0041, S2342, S2660, S2661]
assumes: []
concludes: []
related: [S2662, S2344, S2403, S2502, S2506, S2663, S2664]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round36-referee/referee-N06.md]
referees: [attacks/round36-referee/referee-N34.md]
superseded_by:
tags: [top-shell, pair-vanishing, shell-transfer, phase-anti-alignment, dicke-state, successor, round36]
lean:
statement_sha: f63236d2f169f0d1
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
     $|T_{=E_{\max}-1}(x)| \equiv 0 \pmod 2$ and $\Sigma_{E_{\max}-1}(x) + \varpi |T_{=E_{\max}-2}(x)| \equiv \varpi \pmod{\varpi^2 R} \iff v_\varpi(\Sigma_{E_{\max}}(x)) = 2 \iff \tau_{l_2}(x) = +\tau_{l_1}(x)$, which forces either $|T_{=E_{\max}-1}(x)| \ge 2$ even or ($T_{=E_{\max}-1}(x) = \emptyset$ and $|T_{=E_{\max}-2}(x)| \ge 1$ odd), so $x \in \operatorname{Ov}_2(H_{\max}) \cap \big(\operatorname{Ov}_2(H_{=E_{\max}-1}) \cup \operatorname{Ov}_1(H_{=E_{\max}-2})\big)$.
3. **(Confinement of the Top-Shell Defect Locus $\mathcal{N}_{E_{\max}}$):**
   The top-shell non-vanishing locus $\mathcal{N}_{E_{\max}} := \{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : \Sigma_{E_{\max}}(x) \ne 0\}$ satisfies
   $$\mathcal{N}_{E_{\max}} \subseteq \Big(\operatorname{Ov}_4(H_{\max}) \cup \big(\operatorname{Ov}_2(H_{\max}) \cap \operatorname{Ov}_1(H_{=E_{\max}-1} \sqcup H_{=E_{\max}-2})\big)\Big) \setminus U_{\le T_*} \subseteq \operatorname{Ov}_3(H_{\ge E_{\max}-2}) \setminus U_{\le T_*}.$$

## Description

Successor of S2662, a drop-in. The only change is the left-hand condition of Branch C.

What was wrong. S2662 had $\varpi^{-1}\Sigma_{E_{\max}-1}(x) + \varpi|T_{=E_{\max}-2}(x)| \equiv \varpi \pmod{\varpi^2R}$, with a stray $\varpi^{-1}$. The proof in route 19 has $\varpi\Sigma_{E_{\max}-1} + \varpi^2|T_{=E_{\max}-2}| \equiv \varpi^2 \pmod{\varpi^3R}$, and the sealed text divided the two terms by different powers of $\varpi$. Referee N06 gives a web with $k \ge 1$, $n = k+1$, $T_* = k$, $E_{\max} = 3$, where $v_\varpi(\Sigma_3(0)) = 2$ and $\Sigma_2(0) = i\varpi$. The sealed left side is then the unit $i$; the corrected congruence $i\varpi \equiv \varpi$ holds.

Clauses 1 and 3, Branches A and B, and the "forces" part of Branch C are copied unchanged. The live users S2663-S2667 and S2669 invoke only those parts.

## Evidence

- `attacks/round31-argon/19-top-shell-valuation-induction.md` section 3, Theorem 3.1, proof of (2).
- `attacks/round36-referee/referee-N06.md`, section 2 and the note on S2662.

## History

- 2026-10-30 created in round 36 by agent Z5, successor of S2662.
- 2026-10-30 Created in round 36 as successor of S2662, with Branch C corrected; attacks/round36-referee/Z5-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N34.md`): Correct. Corrected Branch C is route 19's mod-$\varpi^3$ line divided by $\varpi$; I re-derived it with signs. Clauses 1, 3 and Branches A, B follow from S2660, S2661. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
