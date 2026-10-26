---
id: S2242
aliases: [S2242]
kind: theorem
title: "Deep 2-Cell Co-Level Locking, Single-Atom Confinement, and 3-Overlap Hyperplane/Quadric Forcing"
status: refereed
priority: normal
date: 2026-10-14
round: 30
uses: [S2240, S2241]
assumes: []
concludes: []
related: []
proofs: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [deep-2-cell, single-atom-confinement, 3-overlap-forcing, hyperplane-forcing, co-level-locking]
lean:
statement_sha: c540b783f3ac9801
---

## Statement

Let $H_{\mathrm{deep}} = \{l\in H : v_\varpi(c_l) \le -e_{\mathrm{sh}}-1\}$ for an integer cutoff $e_{\mathrm{sh}}\ge 0$, and let $l_1 \ne l_2 \in H_{\mathrm{deep}}$ with $e_1 = -v_\varpi(c_{l_1})$ and $e_2 = -v_\varpi(c_{l_2})$. Suppose the deep 2-cell $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ is non-empty. Then:
1. **(Co-Level Valuation Locking):** $e_1 = e_2$ ($v_\varpi(c_{l_1}) = v_\varpi(c_{l_2})$). Any two deep pieces of distinct $\varpi$-adic valuations have $(A_{l_1}\cap A_{l_2})\setminus U_{\le T_*} \subseteq \operatorname{Ov}_3(H_{\mathrm{deep}})$.
2. **(Single-Atom Confinement at Depth $\ge e_{\mathrm{sh}}+3$):** If $e_1 = e_2 \ge e_{\mathrm{sh}}+3$ and $c_{l_i} = \varpi^{-e_1} u_i$ ($u_i \in R^\times$), there is a unique $\zeta_{12} \in \mu_4$ such that $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$, and **every** point $x \in C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ (both inside and outside $\Lambda_k$) lies in the single relative phase atom
   $$Q_{12}(\zeta_{12}) := \{x \in A_{l_1}\cap A_{l_2} : \bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta_{12}\}.$$
3. **(3-Overlap Forcing on the Three Complement Atoms):** Under (2),
   $$(A_{l_1}\cap A_{l_2}) \setminus Q_{12}(\zeta_{12}) \subseteq U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}).$$
   In particular, if $\lambda_{l_1}|_{A_{l_1}\cap A_{l_2}} \not\equiv \lambda_{l_2}|_{A_{l_1}\cap A_{l_2}} \pmod 2$ is non-constant on $A_{l_1}\cap A_{l_2}$, then the codimension-1 affine hyperplane $\{x\in A_{l_1}\cap A_{l_2} : \lambda_{l_2}(x)-\lambda_{l_1}(x) \not\equiv b_{12}\pmod 2\}$ ($\zeta_{12}=i^{b_{12}}$) is **entirely contained in** $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$; if $\lambda_{l_1}\equiv \lambda_{l_2}\pmod 2$ and $q_{l_1}\not\equiv q_{l_2}\pmod 2$ is non-constant on $A_{l_1}\cap A_{l_2}$, a quadric hypersurface of density $\ge 1/4$ in $A_{l_1}\cap A_{l_2}$ is entirely contained in $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$.

## Description

Proves that any two deep pieces of $\varpi$-adic depth $\ge e_{\mathrm{sh}}+3$ meeting in a 2-cell off $U_{\le T_*}$ must share the exact same $\varpi$-adic valuation and have their 2-cell confined to a single relative phase atom $Q_{12}(\zeta_{12})$, forcing the remaining 3/4 of the phase space (including an entire parallel hyperplane whenever their linear forms differ) into $U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}})$. Full proof in `attacks/round30-structure/29-referee-24-layer-protrusion.md`, Theorem 2.3.
