---
id: S2542
slug: three-edge-protrusion-and-third-layer-hypergraph-formula
kind: theorem
title: "Three-Edge Affine-Plane Protrusion Law and Exact Third-Layer Hypergraph Formula"
priority: high
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N03.md]
round: attacks/round31-argon
agent: 04
tags: [Dicke, second-layer, third-layer, affine-plane-protrusion, hypergraph]
uses: [S2240, S2241, S4100]
proofs: [attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
date: 2026-10-22
statement_sha: 90fdba1e68c1c762
---

## Statement
1. **(3-Edge Affine-Plane Protrusion Law on $\Lambda_2$)**: For any three distinct edges $x_1,x_2,x_3 \in \Lambda_2$, every affine flat $A_l$ containing $\{x_1,x_2,x_3\}$ also contains $y := x_1 + x_2 + x_3 \in \mathrm{aff}(x_1,x_2,x_3)$ ($T(x_1)\cap T(x_2)\cap T(x_3) \subseteq T(y)$). Moreover, $y \in \Lambda_2$ **if and only if** $\{x_1,x_2,x_3\}$ is a 3-edge path $P_4$ (where $y$ completes $C_4 = K_{2,2}$); for all other 3-edge isomorphism types, $y \notin \Lambda_2$ is an outside-layer point:
   - $K_3 \implies y = 0 \in \Lambda_0$;
   - $K_{1,3}$ or $P_3 \sqcup K_2 \implies y \in \Lambda_4$;
   - $3K_2 \implies y \in \Lambda_6$.
   Consequently, whenever a non-$P_4$ triple has $T(x_1)\cap T(x_2)\cap T(x_3) \ne \emptyset$ in an exact decomposition of $D^n_2$, `S2240` forces $|T(y)| \ge 2$ and `S2241` locks co-levels $s_{l_1} = s_{l_2}$ whenever $|T(y)| = 2$.
2. **(Exact $k=3$ Hypergraph Classification of $A \cap \Lambda_3$)**: For any affine flat $A = x_0 + U \subseteq \mathbb{F}_2^n$ with quotient map $\pi_A : [n] \to \mathbb{F}_2^n/U$, fibers $C_\alpha = \pi_A^{-1}(\alpha)$, and syndrome $\beta_A = x_0 + U$, every pair $\{i,j\} \in \binom{[n]}{2}$ has link $L_{H_3(A)}(i,j) = C_{\pi_A(i)+\pi_A(j)+\beta_A}\setminus\{i,j\}$ of co-degree at most $\sigma_*(A)$, and
   $$|A \cap \Lambda_3| = \binom{|C_{\beta_A}|}{3} + |C_{\beta_A}|\sum_{\alpha \ne \beta_A} \binom{|C_\alpha|}{2} + \sum_{\substack{\{\alpha_1,\alpha_2,\alpha_3\}\text{ distinct} \\ \alpha_1+\alpha_2+\alpha_3 = \beta_A}} |C_{\alpha_1}|\,|C_{\alpha_2}|\,|C_{\alpha_3}|,$$
   where $C_{\beta_A} = A \cap \Lambda_1$. In particular, if $0 \in A$, $C_0 = \emptyset$, and $\sigma(A) = 1$, then $H_3(A)$ is a linear 3-uniform hypergraph (Steiner partial triple system) on at most $3d$ active vertices.

## Description
(1) Over $\mathbb{F}_2$, $y = x_1+x_2+x_3$ is the unique fourth point of $\mathrm{aff}(x_1,x_2,x_3)$, so $x_1,x_2,x_3 \in A_l \implies y \in A_l$. Checking the symmetric difference of the three 2-element supports for the five 3-edge graph isomorphism types ($K_3$, $K_{1,3}$, $P_3\sqcup K_2$, $3K_2$, $P_4$) gives $|y| \in \{0,4,4,6,2\}$ respectively. Since $\sum_{l\in T(y)}\tau_l(y) = 0$ for $y \notin \Lambda_2$, `S2240` and `S2241` apply directly.
(2) $e_i+e_j+e_r \in A \iff \pi_A(i)+\pi_A(j)+\pi_A(r) = \beta_A \iff r \in C_{\pi_A(i)+\pi_A(j)+\beta_A}\setminus\{i,j\}$. Partitioning triples $\{i,j,r\} \in A \cap \Lambda_3$ according to whether $|\{\pi_A(i),\pi_A(j),\pi_A(r)\}|$ equals $1$ (forcing $3\alpha = \alpha = \beta_A$), $2$ (forcing $2\alpha + \gamma = \gamma = \beta_A$), or $3$ (distinct $\alpha_1,\alpha_2,\alpha_3$ with $\alpha_1+\alpha_2+\alpha_3=\beta_A$) yields the exact 3-term formula. $\square$

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N03.md`): Minor. All clauses check. Three repairs: $\lvert V_3\rvert\le3d$ by a basis of the span, $\lvert T(y)\rvert\ge2$ directly, undefined $s_l$ read as valuation. |
- 2026-10-30 Borrows $\sigma,\sigma_*$ from S2540, now S4100; S2242 not invoked by the sealed text (referee N03). See attacks/round36-referee/Z3-report.md.
