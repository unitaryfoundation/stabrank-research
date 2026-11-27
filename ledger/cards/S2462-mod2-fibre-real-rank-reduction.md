---
id: S2462
kind: theorem
title: "Mod-2 fibre factorization and real-rank Smith reduction on a single flat"
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0420, S0544, S2162]
assumes: []
concludes: []
related: [S2107]
proofs: [attacks/round31-argon/09-single-flat-l1-code-merging.md]
referees: [attacks/round35-repair/referee-R02.md]
tags: [single-flat, mod2-fibre, real-rank, smith-bound]
statement_sha: dc0dfb17be8388a8
---

## Statement

Let $\tau_1, \dots, \tau_M$ be $M$ linearly independent full-support quadratic phase states on a single flat $A \cong \mathbb{F}_2^d$ ($0 \in A$, $\tau_l(0) = 1$), written as $\tau_l(x) = i^{\ell_l(x)}(-1)^{q_l(x)}$ with $\ell_l : \mathbb{F}_2^d \to \mathbb{F}_2$ linear ($\ell_1 = 0$) and $q_l : \mathbb{F}_2^d \to \mathbb{F}_2$ quadratic ($q_l(0) = 0, q_1 = 0$). Let $L = (\ell_1, \dots, \ell_M) : \mathbb{F}_2^d \to \mathbb{F}_2^M$, $K := \ker L$, $W := \mathrm{im}(L)$, and partition $A = \bigsqcup_{a \in W} F_a$ into the mod-2 fibres $F_a := L^{-1}(a) = x_a + K$.

1. **(Mod-2 Fibre Factorization into Real $\{\pm 1\}$-Matrices):** On every fibre $F_a = x_a + K$ ($a \in W$), the evaluation matrix $N_{F_a} \in R^{F_a \times M}$ factors as
   $$N_{F_a} = N_{F_a}^{\mathbb{R}} D_a, \qquad D_a := \mathrm{diag}\bigl(\tau_1(x_a), \dots, \tau_M(x_a)\bigr) \in \mathrm{GL}_M(R),$$
   where $N_{F_a}^{\mathbb{R}}(z, l) := (-1)^{B_{q_l}(x_a, z) \oplus q_l(z)} \in \{\pm 1\}$ is a real $\{\pm 1\}$-matrix of rank $\rho_a := \mathrm{rank}(N_{F_a})$.
2. **(Fibre Nullspace Congruence):** For each $a \in W$, let $V_a^{\mathbb{R}} := \ker_{\mathbb{Q}}(N_{F_a}^{\mathbb{R}}) \subset \mathbb{Q}^M$ and $V_a := \ker_{\mathbb{Q}(i)}(N_{F_a}) = D_a^{-1}(V_a^{\mathbb{R}} \otimes_{\mathbb{Q}} \mathbb{Q}(i))$ ($\dim V_a = M - \rho_a$). Then for any $c \in \mathbb{Q}(i)^M$ with $t = \sum_{l=1}^M c_l \tau_l \in R^A$,
   $$\varpi^{s_{\mathbb{R}}(\rho_a)} c \in V_a + R^M,$$
   where $s_{\mathbb{R}}(r)$ is the maximum $\varpi$-adic Smith exponent of a rank-$r$ real $\{\pm 1\}$-matrix (`S0544`).
3. **(Full-Rank Fibre Theorem):** Let $\rho_{\max} := \max_{a \in W} \rho_a$. Whenever $\rho_{\max} = M$ (i.e. at least one mod-2 fibre $F_a$ has full rank $\rho_a = M$), we have $V_a = \{0\}$ and
   $$a_{\max}(V) \le e_B(V) \le s_{\mathbb{R}}(M).$$
   In particular, for $M = 6$, any single-flat configuration with $\rho_{\max} = 6$ satisfies $a_{\max}(V) \le e_B(V) \le s_{\mathbb{R}}(6) = 6$.

## Proof

1. For any $z \in K = \ker L$, $\ell_l(z) = 0$ for all $l = 1, \dots, M$. Hence $\ell_l(x_a + z) = \ell_l(x_a) \oplus \ell_l(z) = \ell_l(x_a)$ and $q_l(x_a + z) = q_l(x_a) \oplus B_{q_l}(x_a, z) \oplus q_l(z)$, so $\tau_l(x_a + z) = i^{\ell_l(x_a)}(-1)^{q_l(x_a)} (-1)^{B_{q_l}(x_a, z) \oplus q_l(z)} = \tau_l(x_a) N_{F_a}^{\mathbb{R}}(z, l)$. Since $\tau_l(x_a) \in \{\pm 1, \pm i\} = R^\times$, $D_a \in \mathrm{GL}_M(R)$ and $\mathrm{rank}(N_{F_a}) = \mathrm{rank}(N_{F_a}^{\mathbb{R}}) = \rho_a$.
2. On $F_a$, $N_{F_a} c = N_{F_a}^{\mathbb{R}}(D_a c) \in R^{F_a}$. Let $J_a \subset \{1, \dots, M\}$ ($|J_a| = \rho_a$) be a set of $\rho_a$ linearly independent columns of $N_{F_a}^{\mathbb{R}}$. Subtracting a vector $v_a \in V_a$ from $c$ so that $c' := c - v_a$ is supported on $J_a$, we have $N_{F_a, J_a}^{\mathbb{R}}(D_{a, J_a} c'_{J_a}) = N_{F_a} c \in R^{F_a}$. Since $N_{F_a, J_a}^{\mathbb{R}}$ is a real $\{\pm 1\}$-matrix of full column rank $\rho_a$, by definition of $s_{\mathbb{R}}(\rho_a)$ (`S0544`) we have $\varpi^{s_{\mathbb{R}}(\rho_a)} D_{a, J_a} c'_{J_a} \in R^{\rho_a}$. Since $D_a \in \mathrm{GL}_M(R)$, $\varpi^{s_{\mathbb{R}}(\rho_a)} c' \in R^M$, so $\varpi^{s_{\mathbb{R}}(\rho_a)} c \in V_a + R^M$.
3. If $\rho_a = M$, then $V_a = \{0\}$, so (2) gives $\varpi^{s_{\mathbb{R}}(M)} c \in R^M$, meaning $a_{\max}(V) \le e_B(V) \le s_{\mathbb{R}}(M)$. For $M = 6$, `S0544` gives $s_{\mathbb{R}}(6) = 6$. $\blacksquare$

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R02.md`): Minor. All three clauses check. Only slip: neither $s_{\mathbb R}$ nor $s_{\mathbb R}(6)=6$ is in S0544 (they are in S2100); three-line derivation below. |
- 2026-10-31 Neither the card's proof nor route 09 Theorem 2.2 invokes S2161; edge dropped; attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
