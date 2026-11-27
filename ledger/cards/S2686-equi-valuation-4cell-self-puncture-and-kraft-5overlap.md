---
id: S2686
aliases: [S2686]
kind: theorem
title: Equi-valuation 4-cell self-puncture, lower-shell parity locking, and Kraft 5-overlap forcing on the top shell
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S2680, S4122]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2405, S2684, S2687]
proofs: [attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N07.md]
superseded_by:
tags: [equi-valuation-4cell, self-puncture, kraft-5-overlap, top-shell, parity-hyperplane, round31, wave2]
statement_sha: e7cba6945cc57646
---

## Statement

In the $\varpi^3$-normalized setting of [[S2680]] and [[S2683]], let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{=e}}{4}$ ($e \ge e_{\mathrm{sh}} + 3$, in particular $T \subseteq H_{\max}$ at $e = E_{\max} \ge 3$) with $A_T = \bigcap_{j=1}^4 A_{l_j} \ne \emptyset$, and define on $A_T$ the affine linear parity functional $\Lambda_T(x) := \sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \pmod 2$ and the quadratic sign-parity functional $Q_T(x) := \sum_{j=1}^4 \tilde{q}_{l_j}(x) \pmod 2$. Then:
1. **(Complete 4-Cell Extinction Criterion):** If $\Lambda_T|_{A_T} \equiv 1$ on $A_T$, OR if ($\Lambda_T|_{A_T} \equiv 0$ and $Q_T|_{A_T} \equiv 1$ on $A_T$), then $C_T^{\ge e-2} \setminus U_{\le T_*} = C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$, and $100\%$ of $A_T \setminus U_{\le T_*}$ is forced into a 5-overlap:
   - When $\Lambda_T|_{A_T} \equiv 1$: $A_T \setminus U_{\le T_*} \subseteq \bigcup_{l_5 \in H_{\ge e-1} \setminus T} (A_T \cap A_{l_5}) \subseteq \operatorname{Ov}_5(H_{\ge e-1})$.
   - When $\Lambda_T|_{A_T} \equiv 0$ and $Q_T|_{A_T} \equiv 1$: $A_T \setminus U_{\le T_*} \subseteq \bigcup_{l_5 \in H_{\ge e-2} \setminus T} (A_T \cap A_{l_5}) \subseteq \operatorname{Ov}_5(H_{\ge e-2})$.
2. **(Affine Hyperplane Self-Puncture & Kraft 5-Overlap Law when $\Lambda_T|_{A_T}$ is Non-Constant):** If $\Lambda_T|_{A_T}$ is non-constant on $A_T$, then $H_T^{\mathrm{odd}} := \{x \in A_T : \Lambda_T(x) = 1\}$ is a codimension-1 **affine hyperplane** of $A_T$ ($\dim H_T^{\mathrm{odd}} = \dim A_T - 1$) that is completely disjoint from $C_T^{\ge e-1} \setminus U_{\le T_*}$ and covered by $H_{\ge e-1} \setminus T$:
   $$H_T^{\mathrm{odd}} \setminus U_{\le T_*} \subseteq \bigcup_{l_5 \in H_{\ge e-1} \setminus T} \big(H_T^{\mathrm{odd}} \cap A_{l_5}\big) \subseteq \operatorname{Ov}_5(H_{\ge e-1}).$$
   Whenever $\dim A_T \ge T_* + \lceil\log_2(2|L|)\rceil + 1$, the Kraft Sum Rule on the affine flat $H_T^{\mathrm{odd}}$ guarantees a fifth piece $l_5 \in H_{\ge e-1} \setminus T$ satisfying $\operatorname{codim}_{A_T}(A_T \cap A_{l_5}) \le \lceil\log_2(|H_{\ge e-1}| - 4)\rceil + 2$.
3. **(Second-Level Quadratic Self-Puncture when $\Lambda_T|_{A_T} \equiv 0$ is Constant):** If $\Lambda_T|_{A_T} \equiv 0$ on $A_T$ and $Q_T|_{A_T}$ is non-constant on $A_T$, then $\{x \in A_T : Q_T(x) = 1\}$ has cardinality $\ge \frac{1}{4} 2^{\dim A_T}$ (and is a codimension-1 affine hyperplane of $A_T$ of size $\frac{1}{2} 2^{\dim A_T}$ whenever $\sum_{j=1}^4 B_{q_{l_j}}|_{W_T \times W_T} = 0$) and is covered off $U_{\le T_*}$ by $\bigcup_{l_5 \in H_{\ge e-2} \setminus T} (A_T \cap A_{l_5}) \subseteq \operatorname{Ov}_5(H_{\ge e-2})$.

## Description

Applies the dual modulo-$\varpi^3$ parity laws of [[S2683]] to prune equi-valuation 4-cells (including all 4-cells inside the top valuation shell $H_{\max}$). Whenever $\Lambda_T$ is non-constant, half of $A_T$ is an affine hyperplane forced into $\operatorname{Ov}_5(H_{\ge e-1})$ with a Kraft codimension bound; and whenever $\Lambda_T \equiv 0$ is constant on $A_T$, the second-level quadratic parity form $Q_T$ takes over and punctures $\{Q_T(x) = 1\}$ into $\operatorname{Ov}_5(H_{\ge e-2})$.

## Evidence

Proved in `attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md` Section 7 (Theorem 7.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 20.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N07.md`): Minor. Direct from S2683 and Lemma 4.1; the hyperplane parenthetical needs $B_{q}$ read as polar form of $\tilde q$ (ledger convention). |
- 2026-10-30 Round 36: needs S2683 clauses (1), (2), which stand; re-pointed to S4122, and uses trimmed per N07; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
