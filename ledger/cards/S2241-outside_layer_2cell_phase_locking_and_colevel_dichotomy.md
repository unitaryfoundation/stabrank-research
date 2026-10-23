---
id: S2241
aliases: [S2241]
kind: theorem
title: "Outside-Layer 2-Cell Phase-Ratio Locking, Mixed-Layer Valuation Cap, and Deep 2-Cell Layer Confinement"
status: refereed
priority: normal
date: 2026-10-14
round: 30
uses: [S0047, S2140, S2240]
assumes: []
concludes: []
related: []
proofs: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [outside-layer, 2-cell, phase-locking, valuation-cap, flat-slicing]
lean:
statement_sha: 52a5380cc4a68ffa
---

## Statement

Let $t = \sum_{l=1}^M c_l \phi_l = \mathbf{1}_{\Lambda_k}$, and let $H = \{l\in[M] : \dim A_l > T_*\}$ and $U_{\le T_*} = \bigcup_{\dim A_l \le T_*} A_l$. For any distinct $l_1 \ne l_2 \in H$, let $C_{\{l_1,l_2\}}^H := (A_{l_1}\cap A_{l_2})\setminus \bigcup_{l'\in H\setminus\{l_1,l_2\}} A_{l'}$. Then:
1. **(Outside-Layer Phase-Ratio Locking):** If $C_{\{l_1,l_2\}}^H \setminus (U_{\le T_*}\cup\Lambda_k)$ contains at least one outside-layer point $x_0 \notin \Lambda_k$, then setting $\zeta_{12} := \bar{\tau}_{l_1}(x_0)\tau_{l_2}(x_0) \in \mu_4$,
   $$c_{l_2} = -\bar{\zeta}_{12} c_{l_1}, \qquad v_\varpi(c_{l_1}) = v_\varpi(c_{l_2}), \qquad |c_{l_1}| = |c_{l_2}|,$$
   and every outside-layer point $x \in C_{\{l_1,l_2\}}^H \setminus (U_{\le T_*}\cup\Lambda_k)$ lies in the single relative phase atom $Q_{12}(\zeta_{12}) := \{x \in A_{l_1}\cap A_{l_2} : \bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta_{12}\}$.
2. **(Mixed-Layer Valuation Cap $v_\varpi \in \{-1,-2\}$):** If $C_{\{l_1,l_2\}}^H \setminus U_{\le T_*}$ contains BOTH an outside-layer point $x_0 \notin \Lambda_k$ and an in-layer point $y_0 \in \Lambda_k$, then $c_{l_1}\tau_{l_1}(y_0)(1 - \bar{\zeta}_{12}\bar{\tau}_{l_1}(y_0)\tau_{l_2}(y_0)) = 1$, forcing
   $$c_{l_1}, c_{l_2} \in \Big\{\pm\frac{1}{2},\, \pm\frac{i}{2},\, \frac{\pm 1\pm i}{2}\Big\}, \qquad\text{so}\qquad v_\varpi(c_{l_1}) = v_\varpi(c_{l_2}) \in \{-1, -2\}.$$
3. **(Deep 2-Cell Outside-Layer Emptiness and Flat Closure):** If $\min(v_\varpi(c_{l_1}), v_\varpi(c_{l_2})) \le -3$ ($v_2 \le -3/2$), then $C_{\{l_1,l_2\}}^H \setminus U_{\le T_*}$ cannot meet both $\Lambda_k$ and $\mathbb{F}_2^n\setminus\Lambda_k$. In particular, if $C_{\{l_1,l_2\}}^H \setminus U_{\le T_*}$ meets $\Lambda_k$, then $C_{\{l_1,l_2\}}^H \setminus (U_{\le T_*}\cup\Lambda_k) = \emptyset$, so $(A_{l_1}\cap A_{l_2})\setminus (U_{\le T_*}\cup\operatorname{Ov}_3(H)) \subseteq \Lambda_k$, and by `S0047`, $A_{l_1}\cap A_{l_2} \subseteq \operatorname{cl}_k(U_{\le T_*}\cup\operatorname{Ov}_3(H))$ whenever $\dim(A_{l_1}\cap A_{l_2}) > k + h_{(U_{\le T_*}\cup\operatorname{Ov}_3(H))\cap A_{l_1}\cap A_{l_2}}(k)$.

## Description

Exploits the exact vanishing $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = 0$ on outside-layer points $x \in C_{\{l_1,l_2\}}^H \setminus (U_{\le T_*}\cup\Lambda_k)$ to lock the phase ratio and valuations of any two pieces meeting in a 2-cell outside $\Lambda_k$, and proves that pieces of $\varpi$-adic depth $\ge 3$ ($v_2 \le -3/2$) can never form a mixed-layer 2-cell off $U_{\le T_*}$. Full proof in `attacks/round30-structure/29-referee-24-layer-protrusion.md`, Theorem 2.2.
