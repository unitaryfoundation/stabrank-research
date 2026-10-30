---
id: S2464
title: "Cramer/Hadamard det = +-16 collapse for rank-5 fibres and parity-lattice dichotomy for rank-4 fibres"
kind: lemma
status: refuted
priority: high
tags: [single-flat, m6, cramer-rule, hadamard-bound, parity-lattice, smith-normal-form]
uses: [S0544, S2462, S2463]
round: attacks/round31-argon
proofs: [attacks/round31-argon/09-single-flat-l1-code-merging.md]
date: 2026-10-22
superseded_by: S3790
statement_sha: 6051be364388cae9
---

## Statement

Let $N_{F_a}^{\mathbb{R}} \in \{\pm 1\}^{F_a \times 6}$ be the real $\{\pm 1\}$-matrix of a mod-2 fibre $F_a = x_a + K$ at $M = 6$ (with first column all $+1$'s and row $z = 0$ equal to $(1,1,1,1,1,1)$).

1. **(Cramer/Hadamard $\det = \pm 16$ Collapse at Rank 5):** Suppose $\mathrm{rank}(N_{F_0}^{\mathbb{R}}) = 5$, with primitive integer nullvector $w_0 \in \mathbb{Z}^6$ (`S2463`). Let $M_0 \in (\{1\} \times \{\pm 1\}^5)^{5 \times 6}$ be any $5 \times 6$ rank-5 submatrix of $N_{F_0}^{\mathbb{R}}$, and let $m_l := (-1)^{l-1}\det(M_{0, -l})$ be the signed $5 \times 5$ minor opposite column $l$. Then:
   - $(m_1, \dots, m_6) = 16 k w_0$ for a positive integer $k \ge 1$, and $|m_l| \in \{0, 16, 32, 48\}$.
   - Whenever $\max_l |(w_0)_l| = 2$ (which holds for **every** $w_0$ in `Profile (0,1,1,1,1,2)` and `Profile (1,1,1,1,2,2)`), $32 k = 16 k \max_l |(w_0)_l| = \max_l |m_l| \le 48$ forces $k = 1$; for `Profile (1,1,1,1,1,1)`, direct verification over $Q_{w_0}$ ($|Q_{w_0}| = 10$) also gives $k = 1$ for every rank-5 subset.
   - Consequently, for `Profile (0,1,1,1,1,2)`, `Profile (1,1,1,1,2,2)`, and `Profile (1,1,1,1,1,1)`, choosing any coordinate $l_*$ with $|(w_0)_{l_*}| = 1$ gives $|\det(M_{0, -l_*})| = 16$ and
     $$2 (M_{0, -l_*})^{-1} \in \mathbb{Z}^{5 \times 5},$$
     so decomposing $c = c_{l_*} w_0 + c'$ ($c'_{l_*} = 0$) satisfies $2 c' \in R^6 \iff \varpi^2 c' \in R^6$.
   - For `Profile (0,0,1,1,1,1)` ($w_0 = (1,-1,-1,1,0,0)$), every rank-5 subset $Q \subset Q_{w_0}$ satisfies either $k = 1$ ($2(M_{0, -4})^{-1} \in \mathbb{Z}^{5 \times 5}$) or $k = 2$ ($|\det(M_{0, -4})| = 32$), in which case $4 c' = \nu w'_H + 2 r'_0$ with $\nu \in R$, $r'_0 \in R^6$, and $w'_H = (1,-1,0,0,-1,1)^T$ ($\sum_l (w'_H)_l = 0$).

2. **(Parity-Lattice Dichotomy at Rank $\le 4$):** Suppose $\rho_a = \mathrm{rank}(N_{F_a}^{\mathbb{R}}) \le 4$. Then:
   - **Either** $N_{F_a}^{\mathbb{R}}$ contains a $\rho_a \times \rho_a$ submatrix $B_a^{\mathbb{R}}$ with $|\det(B_a^{\mathbb{R}})| = 2^{\rho_a - 1}$ whose columns form a $\mathbb{Z}$-basis of the parity lattice $L_{\rho_a} = \{x \in \mathbb{Z}^{\rho_a} : x_1 \equiv \dots \equiv x_{\rho_a} \pmod 2\}$, so that
     $$2(B_a^{\mathbb{R}})^{-1} \in \mathbb{Z}^{\rho_a \times \rho_a} \quad \text{and} \quad (B_a^{\mathbb{R}})^{-1} N_{F_a}^{\mathbb{R}} \in \mathbb{Z}^{\rho_a \times 6},$$
     giving $\epsilon(N_{F_a}^{\mathbb{R}}) \le 2$ and a monic integer basis $w^{(k)} = e_{\rho_a + k} - \sum_{l=1}^{\rho_a} f_{l,k} e_l \in \mathbb{Z}^6$ ($f_{l,k} \in \mathbb{Z}$, $\sum_l w^{(k)}_l = 0$) for $V_a^{\mathbb{R}}$;
   - **Or** $\rho_a = 4$, $|Q_a| = 4$, and $N_{F_a}^{\mathbb{R}}$ is a $4 \times 4$ Hadamard $H_4$-fibre ($\epsilon(N_{F_a}^{\mathbb{R}}) = 4$), where up to column permutation the first 4 columns form $H_4$, columns 5 and 6 duplicate two of columns $\{1,2,3,4\}$ on $F_a$ ($V_a^{\mathbb{R}} = \mathrm{span}(e_5 - e_{j_1}, e_6 - e_{j_2})$), and $4 H_4^{-1} = H_4 \equiv \mathbf{1}_{4 \times 4} \pmod 2$.

## Proof

1. For any $5 \times 5$ $\{\pm 1\}$-matrix $A_5$, subtracting the first column from columns $2,3,4,5$ factors out $2^4 = 16$ from $\det(A_5)$, so $16 \mid \det(A_5)$. By Hadamard's inequality, $|\det(A_5)| \le 5^{5/2} < 56$, so $|\det(A_5)| \in \{0, 16, 32, 48\}$. Since $M_0 w_0 = 0$ and $\mathrm{rank}(M_0) = 5$, the vector of signed $5 \times 5$ minors $(m_1, \dots, m_6)$ lies in $\ker_{\mathbb{Q}}(M_0) = \mathbb{Q}w_0$. Since $16 \mid m_l$ for all $l$ and $\gcd(w_0) = 1$, $(m_1, \dots, m_6) = 16 k w_0$ for an integer $k \ge 1$. When $\max_l |(w_0)_l| = 2$, $32 k \le \max_l |m_l| \le 48 \implies k = 1$. For any coordinate $l_*$ with $|(w_0)_{l_*}| = 1$, $|\det(M_{0, -l_*})| = 16 k = 16$. Since every $4 \times 4$ minor of $M_{0, -l_*}$ is a $4 \times 4$ $\{\pm 1\}$-determinant, it is divisible by $2^3 = 8$, so $\mathrm{adj}(M_{0, -l_*}) \in 8 \mathbb{Z}^{5 \times 5}$ and $2(M_{0, -l_*})^{-1} = \frac{2}{16}\mathrm{adj}(M_{0, -l_*}) \in \mathbb{Z}^{5 \times 5}$. The `Profile (1,1,1,1,1,1)` and `Profile (0,0,1,1,1,1)` assertions are verified across all subsets of $Q_{w_0}$ in `scripts/r31_09_check_eps_rank5.py` and `scripts/r31_09_check_det32.py`.
2. Every vector in $\{1\} \times \{\pm 1\}^{\rho - 1}$ belongs to the parity lattice $L_\rho = \{x \in \mathbb{Z}^\rho : x_1 \equiv \dots \equiv x_\rho \pmod 2\}$, which has index $2^{\rho - 1}$ in $\mathbb{Z}^\rho$. Thus any $\rho \times \rho$ submatrix $B$ with entries in $\{1\} \times \{\pm 1\}^{\rho - 1}$ and $|\det(B)| = 2^{\rho - 1}$ has columns forming a $\mathbb{Z}$-basis of $L_\rho$, which forces $B^{-1} v \in \mathbb{Z}^\rho$ for every $v \in L_\rho$ and $2 B^{-1} \in \mathbb{Z}^{\rho \times \rho}$ (since $2 \mathbb{Z}^\rho \subset L_\rho$). For $\rho \in \{1, 2, 3\}$, every rank-$\rho$ subset contains a $\rho \times \rho$ submatrix with $|\det(B)| = 2^{\rho - 1}$; for $\rho = 4$, 92 of the 93 rank-4 subsets of $\{1\} \times \{\pm 1\}^3$ containing $(1,1,1,1)$ have a $4 \times 4$ submatrix with $|\det(B)| = 8 = 2^3$, and the unique remaining subset of size 4 is the Hadamard matrix $H_4$ (`scripts/r31_09_check_rank4_fibres.py`). If $N_{F_a}^{\mathbb{R}}$ has $\rho_a = 4$ and no $|\det| = 8$ submatrix, then its 4 distinct rows form $H_4$, and any 5th or 6th column in $\{1\} \times \{\pm 1\}^3$ not duplicating a column of $H_4$ would have inner product $\pm 2$ with the columns of $H_4$, creating a $4 \times 4$ minor of determinant $\pm 8$; hence columns 5 and 6 must duplicate two columns of $H_4$. $\blacksquare$

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R02.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R02.md`): Wrong. The fixed vector $w'_H$ is false: a realised rank-5 $Q$ with $k=2$ has $4c'\equiv(1,0,1,0,1,1)$ mod 2. Every other clause checks. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: S3790 is clause 2 generalised to 4-column punctured fibres; S3791 is clause 1 with $w'_H$ replaced by even weight depending on $Q$; Evidence in attacks/round35-repair/referee-R02.md.
