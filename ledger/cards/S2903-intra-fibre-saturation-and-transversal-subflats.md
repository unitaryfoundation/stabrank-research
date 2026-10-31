---
id: S2903
kind: lemma
title: "Intra-fibre saturation exponent bound and transversal singleton-fibre subflats"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S0425, S2162, S2462]
assumes: []
concludes: []
related: [S2107]
proofs: [attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [single-flat, mod2-fibre, saturation-lattice, singleton-fibre]
superseded_by: S4163
statement_sha: 0f017b3a2a6e5abd
---

## Statement

Let $V = \mathrm{span}_{\mathbb{Q}(i)}(\tau_1, \dots, \tau_M)$ be a single-flat $\mu_4$ quadratic phase family on $A \cong \mathbb{F}_2^d$ with joint linear-part map $L : \mathbb{F}_2^d \to W \le \mathbb{F}_2^M$ ($r_L = \dim W$, $K = \ker L$) and mod-2 fibres $F_a = L^{-1}(a) = x_a + K$. For each $a \in W$, let $\Lambda_a := \mathrm{rowspace}_R(N_{F_a}) = \Lambda_a^{\mathbb{R}} D_a \subseteq R^M$ and let
$$\overline{\Lambda}_a := \bigl(\Lambda_a \otimes_R \mathbb{Q}(i)\bigr) \cap R^M = \overline{\Lambda}_a^{\mathbb{R}} D_a \subseteq R^M$$
be its saturation in $R^M$ of rank $\rho_a = \mathrm{rank}(N_{F_a})$.

1. **(Intra-Fibre Saturation Exponent Bound):** For any $\rho_a$-element column basis $I_a \subseteq [M]$ of $N_{F_a}^{\mathbb{R}}$, let $2^{\epsilon_a}$ be the largest Smith invariant factor of the $\rho_a$-column real quadratic evaluation matrix $N_{F_a, I_a}^{\mathbb{R}}$. Then
   $$2^{\epsilon_a} \overline{\Lambda}_a \subseteq \Lambda_a, \qquad \text{so} \qquad \langle \bar{\lambda}, 2^{\epsilon_a} c \rangle \in R \quad \forall \bar{\lambda} \in \overline{\Lambda}_a, \; \forall t = N_A c \in L_V.$$
   In particular, $2^{\epsilon_a} \le 2$ ($\varpi^2$) for $\rho_a \le 3$, $2^{\epsilon_a} \le 4$ ($\varpi^4$) for $\rho_a \in \{4, 5\}$ (`S0425`), and $2^{\epsilon_a} \le 8$ ($\varpi^6$) for $\rho_a = 6$ (`S0544`), with $\epsilon_{\mathrm{char}}(P_z) = 4$ across all $8$ maximal rank-6 dual sets at $k = 3$ (`S2162`).
2. **(Horizontal Transversal Singleton-Fibre Subflats):** Choose a linear complement $U_W \le \mathbb{F}_2^d$ of $K = \ker L$ so that $\mathbb{F}_2^d = K \oplus U_W$ and $L|_{U_W} : U_W \xrightarrow{\sim} W$. For every $z \in K$, the horizontal affine subflat $A_z := z + U_W \cong \mathbb{F}_2^{r_L}$ has bijective linear-part map $L|_{A_z} : A_z \xrightarrow{\sim} W$, so every mod-2 fibre of $A_z$ is a singleton ($|F_a \cap A_z| = 1$ for all $a \in W$). When $r_L \le 3$, $|A_z| \le 8$ and `S0500` gives $a_{\max}(V|_{A_z}) \le 6$.

## Proof

1. Coordinate projection $\pi_{I_a} : \mathbb{Z}_{(2)}^M \to \mathbb{Z}_{(2)}^{I_a}$ is injective on $\overline{\Lambda}_a^{\mathbb{R}}$ because $\mathrm{rank}(N_{F_a, I_a}^{\mathbb{R}}) = \rho_a = \mathrm{rank}(\overline{\Lambda}_a^{\mathbb{R}})$. Since $2^{\epsilon_a} \mathbb{Z}_{(2)}^{I_a} \subseteq \mathrm{rowspace}_{\mathbb{Z}_{(2)}}(N_{F_a, I_a}^{\mathbb{R}}) = \pi_{I_a}(\Lambda_a^{\mathbb{R}})$, we have $\pi_{I_a}(2^{\epsilon_a} \overline{\Lambda}_a^{\mathbb{R}}) \subseteq 2^{\epsilon_a} \mathbb{Z}_{(2)}^{I_a} \subseteq \pi_{I_a}(\Lambda_a^{\mathbb{R}})$, so injectivity of $\pi_{I_a}$ on $\overline{\Lambda}_a^{\mathbb{R}}$ gives $2^{\epsilon_a} \overline{\Lambda}_a^{\mathbb{R}} \subseteq \Lambda_a^{\mathbb{R}}$. Multiplying on the right by $D_a \in \mathrm{GL}_M(R)$ yields $2^{\epsilon_a} \overline{\Lambda}_a \subseteq \Lambda_a$.
2. For each $z \in K$ and $x_a \in U_W$, $L(z + x_a) = L(x_a) = a$, so $A_z \cap F_a = \{z + x_a\}$ has size $1$. For $r_L \le 3$, $\dim A_z \le 3$ and `S0500` gives $a_{\max}(V|_{A_z}) \le 6$. $\blacksquare$

## History

- 2026-10-30 attacks/round35-repair/W2-A-report.md: needs $2^{\epsilon_a}\le2$ at $\rho_a\le3$, the first alternative of S3790.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N14.md`): Gap. Clause 1 is correct. Last sentence: atoms on $A_z$ are singletons, so S0500 applies only when $\dim V|_{A_z}=|A_z|$; dimensions $5,6,7$ at $r_L=3$ are unproved. |
- 2026-10-30 N14 Gap: last sentence of clause 2 unproved at dimensions $5,6,7$; the corrected form is S4163, attacks/round36-referee/Z9-report.md.
