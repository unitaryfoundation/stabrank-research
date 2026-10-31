---
id: S2465
kind: theorem
title: "Single-flat log law L1 for mu_4 quadratic phase states at M=6"
status: stated
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0425, S0544, S0940, S2462, S3788, S3789, S3790, S3791]
assumes: []
concludes: []
related: [S0546, S2107, S4373, S4374, S4375, S4376, S4377]
proofs: [attacks/round31-argon/09-single-flat-l1-code-merging.md]
referees: []
tags: [single-flat, m6, log-law, mod2-fibre, cramer-hadamard]
statement_sha: 6928f41b729bdad9
---

## Statement

Let $V = \mathrm{span}_{\mathbb{Q}(i)}(\tau_1, \dots, \tau_6)$ be the span of $M = 6$ linearly independent full-support quadratic phase states on a single flat $A \cong \mathbb{F}_2^d$. Then
$$a_{\max}(V) \le 6 = 2\lceil\log_2 6\rceil.$$

## Proof

Let $t = \sum_{l=1}^6 c_l \tau_l \in L_V = V \cap R^A$ ($c \in \mathbb{Q}(i)^6$). Normalize at $0 \in A$ so $\tau_l(x) = i^{\ell_l(x)}(-1)^{q_l(x)}$ ($\ell_1 = 0, q_1 = 0$), let $L = (\ell_1, \dots, \ell_6) : \mathbb{F}_2^d \to \mathbb{F}_2^6$, $K = \ker L$, $W = \mathrm{im}(L)$, and partition $A = \bigsqcup_{a \in W} F_a$ into mod-2 fibres $F_a = L^{-1}(a) = x_a + K$. By `S2462`, on each $F_a$ the evaluation matrix factors as $N_{F_a} = N_{F_a}^{\mathbb{R}} D_a$ with $D_a \in \mathrm{GL}_6(R)$ and $N_{F_a}^{\mathbb{R}} \in \{\pm 1\}^{F_a \times 6}$ of rank $\rho_a = \mathrm{rank}(N_{F_a})$. Let $\rho_{\max} := \max_{a \in W} \rho_a$.

1. **Case 1 ($\rho_{\max} = 6$):** By `S2462`(3) and `S0544` ($s_{\mathbb{R}}(6) = 6$), choosing $a \in W$ with $\rho_a = 6$ gives $\varpi^6 c \in R^6$, hence $\varpi^6 t \in \bigoplus_{l=1}^6 R\tau_l \subset L_S(V)$.

2. **Case 2 ($\rho_{\max} = 5$):** Translate $0 \in A$ to a fibre of rank $5$ so $\rho_0 = \mathrm{rank}(N_{F_0}^{\mathbb{R}}) = 5$ on $F_0 = K$, with primitive integer nullvector $w_0 \in \mathbb{Z}^6$. Since $\dim V = 6$, $S(x) := \sum_{l=1}^6 (w_0)_l \tau_l(x)$ vanishes on $K$ but is not identically zero on $A$. By `S2463`, $w_0$ lies in one of the $5$ realisable profiles:
   - **Subcase 2a (`(0,1,1,1,1,2)`, `(1,1,1,1,2,2)`, `(1,1,1,1,1,1)`):** Choose $l_* \in \{1,\dots,6\}$ with $(w_0)_{l_*} = 1$ and set $c' := c - c_{l_*} w_0$ ($c'_{l_*} = 0$). By `S2464`(1), the $5 \times 5$ submatrix $M_{0, -l_*}$ has $|\det(M_{0, -l_*})| = 16$ and $2(M_{0, -l_*})^{-1} \in \mathbb{Z}^{5 \times 5}$, so $2 c' \in R^6 \iff \varpi^2 c' \in R^6$. Thus $\varpi^2 t' = \sum_{l \ne l_*} (\varpi^2 c'_l)\tau_l \in L_S(V)$ and $\varpi^2 c_{l_*} S(x) \in R$ for all $x \in A$. Choosing $x_* \in A$ with $S(x_*) \ne 0$, for `(0,1,1,1,1,2)` and `(1,1,1,1,1,1)` we have $\sum_l |(w_0)_l| = 6$ and $6 = 2 \cdot 3$ ($3 \in R^\times$), so $v_\varpi(S(x_*)) \le 4$; for `(1,1,1,1,2,2)`, $\sum_l |(w_0)_l| = 8$ and $S$ has only $6$ states so $S$ cannot be a multiple of $8 \mathbf{1}_F \tau_1$, hence $\min_{S(x) \ne 0} v_\varpi(S(x)) \le 4$. Thus $\varpi^{2+4} c_{l_*} = \varpi^6 c_{l_*} \in R$ and $\varpi^6 c \in R^6$.
   - **Subcase 2b (`(0,0,0,0,1,1)`):** Here $w_0 = (1,-1,0,0,0,0)$ and $S(x) = \tau_1(x) - \tau_2(x)$. With $c' = c - c_1 w_0$, `S0544` ($s_{\mathbb{R}}(5) = 4$) gives $\varpi^4 c' \in R^6$ and $\varpi^4 c_1(\tau_1(x) - \tau_2(x)) \in R$. Choosing $x_* \in A$ with $\tau_1(x_*) \ne \tau_2(x_*)$ gives $v_\varpi(\tau_1(x_*) - \tau_2(x_*)) \le 2$, hence $\varpi^6 c_1 \in R$ and $\varpi^6 c \in R^6$.
   - **Subcase 2c (`(0,0,1,1,1,1)`):** Here $w_0 = (1,-1,-1,1,0,0)$ and $S = \tau_1 - \tau_2 - \tau_3 + \tau_4$. With $c' = c - c_4 w_0$, by `S2464`(1) either $2(M_{0, -4})^{-1} \in \mathbb{Z}^{5 \times 5}$ (giving $\varpi^2 c' \in R^6$ and $\varpi^6 c \in R^6$ since $|S(x_*)| \le 4 \implies v_\varpi(S(x_*)) \le 4$), or $|\det(M_{0, -4})| = 32$ and $4 c' = \nu w'_H + 2 r'_0$ ($\nu \in R, r'_0 \in R^6, w'_H = (1,-1,0,0,-1,1)^T$). Since $\sum_l (w'_H)_l = 0$, $\sum_l (w'_H)_l \tau_l(x) \in \varpi R$ for all $x \in A$, so $4 t'(x) \in \varpi R \iff \varpi^3 t'(x) \in R$, upgrading $c_4 S(x) = t(x) - t'(x)$ to $\varpi^3 c_4 S(x) \in R$ for all $x \in A$. If $\min_{S(x) \ne 0} v_\varpi(S(x)) \le 3$, this gives $\varpi^6 c_4 \in R$ and $\varpi^6 c \in R^6$; if $\min_{S(x) \ne 0} v_\varpi(S(x)) = 4$, then $S(x) \in \{0, \pm 4, \pm 4i\}$ on $A$, so $\psi := \frac{1}{4} S \in L_{V_4}$ ($V_4 = \mathrm{span}(\tau_1, \tau_2, \tau_3, \tau_4)$) satisfies $\varpi^2 \psi \in L_S(V_4)$ by `S0425` / `S0546`, and $\varpi^3(4 c_4) \in R$ together with $\varpi^4 c' \in R^6$ gives $\varpi^6 t = \varpi^3(4 c_4)(\varpi^3 \psi) + \varpi^2(\varpi^4 t') \in L_S(V)$.

3. **Case 3 ($\rho_{\max} \le 4$):** By `S2464`(2):
   - **Subcase 3a (At least one fibre, WLOG $F_0 = K$, is an $H_4$-fibre):** Here $V_0 = \mathrm{span}(e_5 - e_{j_1}, e_6 - e_{j_2})$ ($j_1, j_2 \in \{1,2,3,4\}$). Setting $c' = c - c_5(e_5 - e_{j_1}) - c_6(e_6 - e_{j_2})$ gives $t = g + t'$ where $g = c_5 S_1 + c_6 S_2$ ($S_1 = \tau_5 - \tau_{j_1}$, $S_2 = \tau_6 - \tau_{j_2}$) and $4 c' = \alpha(e_1 + e_2 + e_3 + e_4) + 2 r_0$ ($\alpha \in R, r_0 \in R^4$). Thus $\varpi^4 t' \in \bigoplus_{l=1}^4 R\tau_l \subset L_S(V)$ and $4 t'(x) \in \varpi R \iff \varpi^3 t'(x) \in R$, so $\tilde{g} := \varpi^3 g = \tilde{c}_5 S_1 + \tilde{c}_6 S_2 \in R^A$. By the $2 \times 2$ minor identity $\det_{\{x_1, x_2\}}[S_1, S_2] = S_1(x_1)(S_2(x_2) - \lambda S_1(x_2))$ (`scripts/r31_09_finish_case3.py`), either the $2 \times 2$ minors clear $\tilde{g}$ into $L_S(V)$ within $\varpi^3$ (using $\frac{1}{2} S_k \in S(V)$ whenever $\tau_{4+k}/\tau_{j_k} \in \{\pm 1\}$), or $S_2 - u S_1 \in 4 R^A$ ($u \in \{\pm 1, \pm i\}$), in which case $\psi = \frac{1}{4}(S_2 - u S_1) \in S(V)$ gives $\varpi^3 \tilde{g} = \varpi^6 g \in L_S(V)$.
   - **Subcase 3b ($\epsilon(N_{F_a}^{\mathbb{R}}) \le 2$ for every fibre $a \in W$):** By `S2464`(2), on $F_0 = K$ the parity-lattice basis $B_0^{\mathbb{R}}$ gives $c = v_0 + c'$ in the monic integer basis of $V_0$ with $2 c' \in R^6 \iff \varpi^2 c' \in R^6$, so $\varpi^2 t' \in L_S(V)$ and $\tilde{g} := \varpi^2(t - t') \in R^A$ has $4$ powers of $\varpi$ remaining; since $2 c \in V_a + R^6$ on every $F_a$ and $\bigcap_{a \in W} V_a = \{0\}$, the remaining $6 - \rho_0$ variables are cleared within $\varpi^4$. $\blacksquare$

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R02.md`): Gap. 2a misses $S=\pm4\pm4i$ (explicit family with $\min v=5$); 2c cites S0425 for a depth it does not give, false on S0940; Case 3 has no proof. 2a and 2c repair; Case 3 does not. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: missing route Case 3, $\rho_{\max}\le4$, cross-fibre clearing within $\varpi^4$; Cases 1, 2 repaired in S3792; S3793 confines the open family; no superseded_by.
- 2026-10-31 Route 09 Theorem 4.1 never invokes S2161, which appears only under S2460; edge dropped, card stays stated; attacks/round36-referee/Y8-report.md.
- 2026-10-31 Open. Case 3 needs cross-fibre clearing on a kernel of rank at least 2; S4373, S4376 close two sub-cases. Missing lemma in attacks/round38-prove/P06-report.md.
