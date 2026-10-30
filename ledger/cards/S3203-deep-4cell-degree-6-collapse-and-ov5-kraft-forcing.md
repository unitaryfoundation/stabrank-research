---
id: S3203
slug: deep-4cell-degree-6-collapse-and-ov5-kraft-forcing
title: Universal Degree-6 Non-Vanishing Collapse on Hull Subflats of Deep 4-Cells and Ov5 Kraft Forcing
kind: theorem
status: refuted
priority: high
tags: [round-31, wave-3, deep-4-cell, degree-collapse, layer-cell-hull, ov4-elimination, grassmannian-slicing]
uses: [S0001, S0004, S0052, S0065, S2240, S2422, S2760, S2782, S2783, S2801, S2841, S2842, S2906, S3200, S3201, S3202]
related: [S0045, S0622, S2149, S3204, S3205, S3206]
proofs: [attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md]
scripts: [scripts/r31_46_grassmannian_ov4_elimination_verify.py]
created: 2026-10-22
date: 2026-10-22
superseded_by: S4020
statement_sha: 156a741959202bca
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a realized deep 4-cell ($\Omega_T^\circ = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$) with ordered exponents $e_1 \ge e_2 \ge e_3 \ge e_4 \ge e_{\mathrm{sh}} + 1$.

Then:
1. **(Complete Exponent Hierarchy & Linear Parity Lock on $F_*(T)$).** For $g_T^H(x)$ to vanish at any outside-$\Lambda_k$ point of $C_T^H \setminus U_{\le T_*}$, the top two exponents must tie ($e_1 = e_2$), and $T$ falls into one of three valuation hierarchies (`S2906`):
   - **Type $2+1+1$ ($e_1 = e_2 > e_3 > e_4$):** On $F_*(T)$, $\tilde{\lambda}_{12}|_{F_*(T)} \equiv 0$, so the relative linear rank satisfies $\tilde{r}_\lambda(T, F_*(T)) \le 2$.
   - **Type $2+2$ ($e_1 = e_2 > e_3 = e_4$, $\delta := e_1 - e_3 \ge 1$):** On $F_*(T)$, $\tilde{\lambda}_{12}|_{F_*(T)} \equiv 0$, so $\tilde{r}_\lambda(T, F_*(T)) \le 2$.
   - **Type $4+0$ ($e_1 = e_2 = e_3 = e_4$):** Every $x \in \Omega_T^\circ$ has $(a_1, a_2, a_3, a_4) \pmod 2$ of even weight $\in \{0, 2, 4\}$ (so $\bigoplus_{j=1}^4 a_j(x)$ is constant on $F_*(T)$ and $\tilde{r}_\lambda(T, F_*(T)) \le 2$). Moreover, if $e_{\mathrm{sh}} = 0$ and $e_1 = e_4 = 1$, then $\bigoplus_{j=1}^4 a_j(x) \equiv 1 \pmod 2$ on all of $\Omega_T^\circ$, whereas every zero of $g_T^H$ requires $\bigoplus_{j=1}^4 a_j(x) \equiv 0 \pmod 2$; hence **$g_T^H(x) \ne 0$ for $100\%$ of $x \in F_*(T) \setminus U_{\le T_*}$** ($P_T^{\ne 0}|_{F_*(T)} \equiv 1$, $b_{\mathrm{eff}}(T, F_*(T)) = 0$).
2. **(Universal Degree-6 Collapse on Every Anchored Hull Subflat $F \subseteq F_*(T)$).** Let $F \subseteq F_*(T)$ be any affine subflat of dimension $d' = \dim_{\mathbb{F}_2} F$ containing at least one anchor $x_0 \in \Omega_T^\circ$. Using the exact $\mathbb{Z}[\zeta_8]/(\varpi^3)$ expansion $i^a (-1)^q \equiv 1 + a\varpi + (a \oplus q)\varpi^2 \pmod{\varpi^3}$, there exists a polynomial $\Phi_T(x)$ on $F_*(T)$ of algebraic degree $\deg_{\mathbb{F}_2}(\Phi_T) \le 2$ (specifically: $\Phi_T = \tilde{q}_{12} \oplus \mathbf{1}_{e_1-e_3=1}\tilde{\lambda}_{13} \oplus \mathbf{1}_{e_1-e_3 \ge 2}$ in Type $2+1+1$; $\Phi_T = \tilde{\lambda}_{34} \oplus \mathbf{1}_{\delta=1}$ in Type $2+2$; and $\Phi_T = (\tilde{\lambda}_{12} \oplus \tilde{\lambda}_{13}) \oplus (\tilde{q}_{12} \oplus \tilde{q}_{13} \oplus \tilde{q}_{14} \oplus \tilde{\lambda}_{12}\tilde{\lambda}_{13})$ in Type $4+0$) such that $\Phi_T(x) = 0$ whenever $g_T^H(x) = 0$ on $F_*(T) \setminus U_{\le T_*}$. Consequently:
   - **Branch A ($\Phi_T|_F \not\equiv 0$):** $\deg_{\mathbb{F}_2}(\Phi_T|_F) \le 2$ and $|\mathrm{supp}_F(P_T^{\ne 0})| \ge |\mathrm{supp}_F(\Phi_T)| \ge 2^{d' - 2}$.
   - **Branch B ($\Phi_T|_F \equiv 0$):** Both one linear constraint ($\tilde{r}_\lambda(T, F) \le 2$) and one quadratic degree-$2$ variable are eliminated on $F$, leaving at most two independent quadratic bits and two independent linear bits in the exact non-vanishing indicator $P_T^{\ne 0}|_F$. Therefore:
     $$
     b_{\mathrm{eff}}(T, F) = \deg_{\mathbb{F}_2}(P_T^{\ne 0}|_F) \;\le\; 2 + 2 + 2 = 6, \qquad |\mathrm{supp}_F(P_T^{\ne 0})| \;\ge\; 2^{d' - 6}.
     $$
     Furthermore, whenever $e_1 - e_3 \ge 2$ (in Type $2+1+1$ or Type $2+2$), the pair sum $l_1 + l_2$ has fixed 2-adic valuation $e_1 - 1$, reducing the cell on Branch B to an effective 3-element system and collapsing the degree further to $b_{\mathrm{eff}}(T, F) \le 5$ ($|\mathrm{supp}_F(P_T^{\ne 0})| \ge 2^{d' - 5}$).
3. **(Sharpened Deep 4-Cell Thresholds and $\mathrm{Ov}_5(H)$ Forcing).** For every realized deep 4-cell $T \in \binom{H_{\mathrm{deep}}}{4}$:
   - The effective non-vanishing degree exponent satisfies $b_{\mathrm{deep}}^*(4) \le 6$ (and $\le 5$ when $e_1 - e_3 \ge 2$, and $0$ when $e_1 = e_4 = 1, e_{\mathrm{sh}} = 0$), strictly improving the general bound $b^*(4) = 9$ of `S2783(1)`.
   - On any singleton-pinned subflat $E \subseteq F_*(T)$ containing $x_0$ ($E \in \{E_*^{(0)}(x_0), Q_{\mathrm{swap}}(x_0), F_{\mathrm{sun}}^{\mathrm{even}}(x_0)\}$), the $k$-independent point-indicator slicing threshold of `S3200` drops from $d_0^*(4) = 10$ down to
     $$
     d_{0,\mathrm{deep}}^*(4) \;\le\; 7 \quad (\text{and } \le 6 \text{ if } e_1 - e_3 \ge 2,\; 1 \text{ if } e_1 = e_4 = 1, e_{\mathrm{sh}} = 0).
     $$
     Thus whenever $\dim_{\mathbb{F}_2} E_*^{(0)}(x_0) \ge 7$ (in particular whenever $d_*(T) \ge k - r_1 + 7$), every $7$-dimensional subflat $W = x_0 + U \subseteq E_*^{(0)}(x_0)$ hits an active 5th hyperplane $A_l$ ($l \in \mathcal{L}_{\mathrm{act}}^*(T)$), forcing $W \cap \mathrm{Ov}_5(H) \ne \emptyset$ and $\sum_{l \in \mathcal{L}_{\mathrm{act}}(E_*^{(0)}),\, c_l \le 7} 2^{-c_l} > 2^{-7}$.
   - On $F_*(T)$ itself, the general $k$-dependent threshold $d_{\mathrm{tr}}^*(k; b_{\mathrm{deep}}^*(4))$ drops from $k + 6$ (`S2783` at $b^*=9$) down to $k + 4$ ($7, 9, 11$ for $k = 3, 5, 7$).

## Proof

See Section 4 (Theorem 4.1) of `attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md`. Verified across all three deep 4-cell hierarchies ($2+1+1, 2+2, 4+0$) in `scripts/r31_46_grassmannian_ov4_elimination_verify.py` (Suite 4).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R19.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R19.md`): Wrong. Clause 2: sealed $\Phi_T$ is not the route's and fails at $e = (4,4,2,1)$. Clause 1 even weight contradicts its own "Moreover". Clause 3: $\mathrm{Ov}_5(H) = \emptyset$ example, threshold $k+4$ fails 
- 2026-10-30 attacks/round35-repair/W2-L-report.md: the sealed card rests on objects that exist nowhere; $\Phi_T$ recomputed modulo $\varpi^3$ with corrected constants; successors S4019, S4020, S4021.
