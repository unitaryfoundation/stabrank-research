---
id: S4163
aliases: [S4163]
kind: lemma
title: Intra-fibre saturation exponent bound and transversal singleton-fibre subflats, corrected
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0100, S0425, S0500, S2162, S2462]
assumes: []
concludes: []
related: [S2903, S2107, S0544, S3790]
proofs: [attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md, attacks/round36-referee/referee-N14.md]
referees: [attacks/round36-referee/referee-N34.md]
superseded_by:
tags: [round36, single-flat, mod2-fibre, saturation-lattice, singleton-fibre]
lean:
statement_sha: 7682f9c69799a730
---

## Statement

Let $V = \mathrm{span}_{\mathbb{Q}(i)}(\tau_1, \dots, \tau_M)$ be a single-flat $\mu_4$ quadratic phase family on $A \cong \mathbb{F}_2^d$ with joint linear-part map $L : \mathbb{F}_2^d \to W \le \mathbb{F}_2^M$ ($r_L = \dim W$, $K = \ker L$) and mod-2 fibres $F_a = L^{-1}(a) = x_a + K$. For each $a \in W$, let $\Lambda_a := \mathrm{rowspace}_R(N_{F_a}) = \Lambda_a^{\mathbb{R}} D_a \subseteq R^M$ and let
$$\overline{\Lambda}_a := \bigl(\Lambda_a \otimes_R \mathbb{Q}(i)\bigr) \cap R^M = \overline{\Lambda}_a^{\mathbb{R}} D_a \subseteq R^M$$
be its saturation in $R^M$ of rank $\rho_a = \mathrm{rank}(N_{F_a})$.

1. **(Intra-fibre saturation exponent bound):** For any $\rho_a$-element column basis $I_a \subseteq [M]$ of $N_{F_a}^{\mathbb{R}}$, let $2^{\epsilon_a}$ be the largest Smith invariant factor of the $\rho_a$-column real quadratic evaluation matrix $N_{F_a, I_a}^{\mathbb{R}}$. Then
   $$2^{\epsilon_a} \overline{\Lambda}_a \subseteq \Lambda_a, \qquad \text{so} \qquad \langle \bar{\lambda}, 2^{\epsilon_a} c \rangle \in R \quad \forall \bar{\lambda} \in \overline{\Lambda}_a, \; \forall t = N_A c \in L_V.$$
   In particular, $2^{\epsilon_a} \le 2$ ($\varpi^2$) for $\rho_a \le 3$, $2^{\epsilon_a} \le 4$ ($\varpi^4$) for $\rho_a \in \{4, 5\}$, and $2^{\epsilon_a} \le 8$ ($\varpi^6$) for $\rho_a = 6$, with $\epsilon_{\mathrm{char}}(P_z) = 4$ across all $8$ maximal rank-6 dual sets at $k = 3$ (`S2162`).
2. **(Horizontal transversal singleton-fibre subflats):** Choose a linear complement $U_W \le \mathbb{F}_2^d$ of $K = \ker L$ so that $\mathbb{F}_2^d = K \oplus U_W$ and $L|_{U_W} : U_W \xrightarrow{\sim} W$. For every $z \in K$, the horizontal affine subflat $A_z := z + U_W \cong \mathbb{F}_2^{r_L}$ has bijective linear-part map $L|_{A_z} : A_z \xrightarrow{\sim} W$, so every mod-2 fibre of $A_z$ is a singleton ($|F_a \cap A_z| = 1$ for all $a \in W$). If $\dim V|_{A_z} \le 4$ then $a_{\max}(V|_{A_z}) \le 4$ (`S0425`), and if $\dim V|_{A_z} = |A_z|$ then $a_{\max}(V|_{A_z}) = 0$ (`S0500`(c)).

## Description

Successor of S2903, whose verdict from referee N14 is Gap.

What was wrong: the last sentence of S2903(2) claimed $a_{\max}(V|_{A_z}) \le 6$ for all $r_L \le 3$ from S0500. The atoms on $A_z$ are singletons, so S0500 applies only when $\dim V|_{A_z} = |A_z|$. The dimensions $5, 6, 7$ at $r_L = 3$ have no proof, and the route's bound $e_B \le 6$ has no basis: real rank-7 sets on $8$ rows have $\epsilon = 8$. No counterexample is known, so S2903 is deprecated, not refuted.

What changed: the sentence is restricted to the two cases that hold. Clause 1 and the singleton-fibre part of clause 2 are unchanged. The citation of S0544 at $\rho_a = 6$ is replaced by the determinant count, since S0544 does not state that ceiling. S3790 is not needed at $\rho_a \le 3$.

Proof of the bounds in clause 1, from N14. Normalise the first column. For $\rho \le 3$ two independent $\{0,-1\}$ difference vectors have determinant $\pm1$, so $d_\rho \le 2$. For $\rho = 4, 5, 6$, $|\det| = 2^{\rho-1}|D|$ with $D$ a $0/1$ determinant, $|D| \le 2, 3, 5$, so $v_2(\det) \le 4, 5, 7$. With $2 \mid d_i$ for $i \ge 2$ this gives $v_2(d_\rho) \le 2, 2, 3$. Extra rows only help. The inclusion in clause 1 is the projection argument of route 31 Lemma 3.1.

## Evidence

- `attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md`, Lemma 3.1 and its proof.
- `attacks/round36-referee/referee-N14.md`, S2903.

## History

- 2026-10-30 created in round 36 by agent Z9, corrected form of S2903.
- 2026-10-30 Created in round 36 by agent Z9, corrected form of S2903; see attacks/round36-referee/Z9-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N34.md`): Minor. Route proves the saturation inclusion over $\mathbb{Z}_{(2)}$, sealed text is over $R$: tensor with $R = \mathbb{Z}_{(2)} \oplus i\mathbb{Z}_{(2)}$. Exponent ceilings re-derived from $0/1$ determinants. Clause 2 restrict
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
