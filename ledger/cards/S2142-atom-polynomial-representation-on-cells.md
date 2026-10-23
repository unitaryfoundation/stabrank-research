---
id: S2142
aliases: [S2142]
kind: lemma
title: Atom-level F2-polynomial representation of Dicke layer indicators on Venn cells
status: refereed
priority: high
date: 2026-04-14
round: attacks/round30-structure
uses: [S0420, S2101]
assumes: []
concludes: []
related: [S1723, S1908, S1921, S2143, S2144]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#lem-21]
referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
superseded_by:
tags: [dicke, venn-cell, atom-polynomial, z4-quadratic, phase-rank, deep-web]
lean:
statement_sha: f7be605305b1515c
---

## Statement

Let $\sum_{l=1}^M c_l \tau_l = \mathbf{1}_{\Lambda_k}$ be an exact stabilizer decomposition over a local ring $R \subseteq \mathbb{Q}(\zeta_8)$ above $2$ with support flats $A_l = \operatorname{supp}(\tau_l)$. For any non-empty subset $T \subseteq [M]$ with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$ and Venn cell $C_T = A_T \setminus \bigcup_{l \notin T} A_l$, let $\rho_T = \dim_{\mathbb{Q}(i)} \operatorname{span}\{\tau_l|_{A_T} : l \in T\} \le |T|$, choose a spanning subset $I(T) \subseteq T$ of size $\rho_T$, and write $\tau_l|_{A_T} = \omega_l i^{\lambda_l(u)} (-1)^{q_l(u)}$ for $l \in I(T)$ with $\lambda_l : U_T \to \mathbb{F}_2$ affine and $q_l : U_T \to \mathbb{F}_2$ quadratic. Let $r_\lambda(T) = \dim_{\mathbb{F}_2} \operatorname{span}\{\lambda_l - \lambda_l(0) : l \in I(T)\} \le \rho_T$. Then:
1. There exists an $\mathbb{F}_2$-polynomial $B_T : A_T \to \mathbb{F}_2$ of degree
   $$\deg_{\mathbb{F}_2}(B_T) \le 2\rho_T + r_\lambda(T) \le 3\rho_T \le 3|T|$$
   (and $\deg_{\mathbb{F}_2}(B_T) \le 2\rho_T \le 2|T|$ if all $\tau_l|_{A_T}$ for $l \in I(T)$ are real-valued up to constant phase) such that $B_T(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in C_T$. Equivalently, setting $O_T = \{x \in A_T : B_T(x) = 1\}$ and $U_T = A_T \setminus C_T = \bigcup_{l \notin T} (A_l \cap A_T)$, we have $O_T \setminus U_T = C_T \cap \Lambda_k$.
2. More generally, for any decomposition $\mathbf{1}_{\Lambda_k} = t_{\mathrm{sh}} + t_W$ where $t_{\mathrm{sh}} \equiv 0 \pmod \varpi$ on $\mathbb{F}_2^n \setminus E_{\mathrm{sh}}$ and $t_W = \sum_{l \in W} c_l \tau_l$, for each $T \subseteq W$ and cell $C_T^W = A_T \setminus \bigcup_{l \in W \setminus T} A_l$, there exists an $\mathbb{F}_2$-polynomial $B_T^W : A_T \to \mathbb{F}_2$ of degree $\le 2\rho_T + r_\lambda(T) \le 3|T|$ such that $B_T^W(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in C_T^W \setminus E_{\mathrm{sh}}$.

## Description

Constructs the intrinsic $\mathbb{F}_2$-polynomial $B_T$ representing $\mathbf{1}_{\Lambda_k}$ on each Venn cell $C_T$ directly from the $\mathbb{Z}_4$-quadratic phases of the active stabilizer states $l \in T$, without invoking any Dickson-polynomial ladder along the ambient coordinates. Because the $2^{\rho_T}$ joint phase-tuple indicators $\prod_{l \in I(T)} (1 + \lambda_l(x) + \alpha_l)(1 + q_l(x) + \beta_l)$ partition $A_T$ into level sets on which $\sum_{l \in T} c_l \tau_l(x)$ is constant, and by `S0425` every partial sub-sum of a state decomposition is $R$-integral on its constancy sets, reducing those constant values modulo the uniformizer $\varpi$ yields an $\mathbb{F}_2$-linear combination $B_T$ of products of $\rho_T$ quadratic factors and $r_\lambda(T)$ independent affine factors. This replaces the ambient $(4\lfloor n/2 \rfloor + 5)^{|T|}$ Dickson-monomial expansion of `S1641`/`S1723` with a single intrinsic polynomial on $A_T$ of degree $\le 3\rho_T \le 3|T|$.

## Evidence

Proved in `attacks/round30-structure/24-layer-cell-pruning.md` (Section 2.1, Lemma 2.1).

## History

- 2026-04-14 created in round 30 by Agent 3 (Route 24).
- 2026-10-14 refereed Correct by round 30 route 29 (attacks/round30-structure/29-referee-24-layer-protrusion.md Section 1.1): atom polynomial representation on cells verified. Status set to refereed.
