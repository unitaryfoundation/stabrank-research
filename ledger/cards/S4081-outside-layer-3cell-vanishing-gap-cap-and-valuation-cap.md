---
id: S4081
aliases: [S4081]
kind: theorem
title: Outside-layer exact 3-cell vanishing, gap cap delta in {1,2}, and mixed-layer cap e_3 <= 2, e_1 <= 4 with range e_3 >= -1
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S2240, S2241, S2400]
assumes: []
concludes: []
related: [S2402, S2122, S2242, S2401, S2403, S4080]
proofs: [attacks/round31-argon/06-outside-layer-3cell-protrusion.md, attacks/round36-referee/referee-N01.md]
referees: [attacks/round36-referee/referee-N33.md]
superseded_by:
tags: [outside-layer, 3-cell, exact-vanishing, valuation-cap, successor]
lean:
statement_sha: ff6ef68b1c2d438d
---

## Statement

In the setting of [[S2240]], for $S\subseteq H$ put $A_S=\bigcap_{l\in S}A_l$ and $C_S^H=A_S\setminus\bigcup_{l'\in H\setminus S}A_{l'}$. Let $T=\{l_1,l_2,l_3\}\in\binom H3$ with $c_{l_j}\ne0$, ordered so that $e_1\ge e_2\ge e_3$ ($e_j=-v_\varpi(c_{l_j})$), and write $A_{123}=A_T$. For $x\in A_{123}$ put $\omega_{12}(x)=\bar\tau_{l_1}(x)\tau_{l_2}(x)$, $\omega_{13}(x)=\bar\tau_{l_1}(x)\tau_{l_3}(x)$, and for $\zeta\in\mu_4$ put $Q_{12}(\zeta)=\{x\in A_{123}:\omega_{12}(x)=\zeta\}$, $Q_{13}(\zeta)=\{x\in A_{123}:\omega_{13}(x)=\zeta\}$. Then:

1. **(Outside-layer exact 3-term cancellation.)** If $C_T^H\setminus U_{\le T_*}$ contains a point $x_0\notin\Lambda_k$, then $c_{l_1}\tau_{l_1}(x_0)+c_{l_2}\tau_{l_2}(x_0)+c_{l_3}\tau_{l_3}(x_0)=0$, which forces $e_1=e_2>e_3$ ($\delta:=e_1-e_3\ge1$) and $v_\varpi(\varpi^{e_1}(c_{l_1}\tau_{l_1}(x_0)+c_{l_2}\tau_{l_2}(x_0)))=\delta$.
2. **(Gap cap for co-locked leaders.)** Suppose in addition that $c_{l_2}=-\bar\zeta_{12}c_{l_1}$ for some $\zeta_{12}\in\mu_4$, which holds by [[S2241]](1) whenever $C_{\{l_1,l_2\}}^H\setminus(U_{\le T_*}\cup\Lambda_k)\ne\emptyset$. Then:
   - $\delta\in\{1,2\}$. In particular, if $e_1-e_3\ge3$ then $C_T^H\setminus(U_{\le T_*}\cup\Lambda_k)=\emptyset$.
   - If $\delta=2$, then $c_{l_3}=-2\bar\zeta_{13}c_{l_1}$ for some $\zeta_{13}\in\mu_4$, and $C_T^H\setminus(U_{\le T_*}\cup\Lambda_k)\subseteq Q_{12}(-\zeta_{12})\cap Q_{13}(\zeta_{13})$.
   - If $\delta=1$, then $c_{l_3}=-(1-s_0i)\bar\zeta_{13}c_{l_1}$ for some $s_0\in\{\pm1\}$, $\zeta_{13}\in\mu_4$.
3. **(Mixed-layer cap.)** If moreover $C_T^H\setminus U_{\le T_*}$ contains a point $y_0\in\Lambda_k$, then
   $$c_{l_1}\tau_{l_1}(y_0)\big(1-\bar\zeta_{12}\omega_{12}(y_0)\big)+c_{l_3}\tau_{l_3}(y_0)=1,$$
   which forces $e_3\in\{-1,0,1,2\}$ and $e_1=e_2\in\{1,2,3,4\}$, with $e_3=-1$ only at $\delta=2$, $e_1=1$. Consequently, for any triple $T\subseteq H_{\mathrm{deep}}$ at $e_{\mathrm{sh}}=2$ (so $e_3\ge3$) with $c_{l_2}=-\bar\zeta_{12}c_{l_1}$, the set $C_T^H\setminus U_{\le T_*}$ cannot meet both $\Lambda_k$ and $\mathbb F_2^n\setminus\Lambda_k$.

## Description

Successor of S2402. Clauses 1 and 2 of the root stand in full. In clause 3 the identity, the caps $e_3\le2$, $e_1\le4$ and the final sentence stand (`attacks/round36-referee/referee-N01.md`).

What was wrong. The sealed range $e_3\in\{0,1,2\}$. N01 gives an explicit decomposition at $n=3$, $k=1$, $T_*=1$ with $c_1=\frac{-1+i}2$, $c_2=-c_1$, $c_3=1-i$: $e_1=e_2=1$, $e_3=-1$, $\delta=2$, and $x_0=110$, $y_0=100$. The proof calls this case impossible without reason (route 06 line 225).

What changed. The range only. $Q_{12},Q_{13}$ are defined here, so S2401 is not needed for notation; S0047 and S2140 were never invoked. The users need the cap $e_3\le2$, which is unchanged.

Proof. Clauses 1, 2: at a point off $U_{\le T_*}\cup\Lambda_k$ the three active terms sum to $0$ ([[S2240]](1)); three units have odd sum ([[S2400]]), so $e_1=e_2>e_3$; and $1-\eta\in\{0,2,1\mp i\}$ for $\eta\in\mu_4$ has valuation $\infty,2,1$. Clause 3: from clause 2 write $c_{l_1}\tau_{l_1}(y_0)\alpha=1$ with $\alpha\in\mathbb Z[i]\setminus\{0\}$, so $e_1=v_\varpi(\alpha)$. With $\eta=\bar\zeta_{12}\omega_{12}(y_0)$, N01 note 6 gives: at $\delta=2$, $(e_1,e_3)$ is $(2,0)$ for $\eta=1$, $(1,-1)$ for $\eta=\pm i$, and $(3,1)$ or $(4,2)$ for $\eta=-1$; at $\delta=1$ it is $(1,0)$ for $\eta=\pm1$ and $(2,1)$ or $(3,2)$ for $\eta=\pm i$.

## Evidence

- `attacks/round31-argon/06-outside-layer-3cell-protrusion.md`, Theorem 3.1.
- `attacks/round36-referee/referee-N01.md`, S2402 notes 1 to 6.

## History

- 2026-10-30 created in round 36 by agent Z1 as successor of S2402.
- 2026-10-30 attacks/round36-referee/Z1-report.md: successor of S2402.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N33.md`): Correct. Full table of $\alpha$ recomputed: $\delta=2$ gives $(e_1,e_3)=(2,0),(3,1),(4,2),(1,-1)$; $\delta=1$ gives $(1,0),(2,1),(3,2)$. Matches sealed range and caps. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
