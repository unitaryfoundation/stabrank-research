---
id: S2160
aliases: [S2160]
kind: theorem
title: Singleton fibre theorem and universal sub-ray monotonicity on single-flat spans
status: refereed
priority: archived
date: 2026-04-14
round: attacks/round30-structure
uses: [S0100]
assumes: []
concludes: []
related: [S0131, S1908, S2220, S2221]
proofs: [attacks/round30-structure/25-single-flat-thin-cells.md]
referees: [attacks/round30-structure/28-referee25-general-mu-cells.md, attacks/round36-referee/referee-N38.md]
superseded_by:
tags: [single-flat, clifford-phase, isotropic-subspace, singleton-fibre, universal-rays, S0131]
statement_sha: d07689d9591efb4b
---

## Statement

Let $B = \{g_l = \tau_l \mathbf{1}_A\}_{l=1}^M$ be a single-flat stabilizer family on $A \cong \mathbb{F}_2^d$ with normalised phase ratios $h_l(x) = g_l(x)/g_1(x) = i^{u_l(x)}$ ($u_1 = 0$, $u_l(0) = 0$, $u_l = \ell_l + 2 q_l \in \mathbb{Z}_4$), pattern map $u = (u_2, \dots, u_M) : \mathbb{F}_2^d \to P = u(\mathbb{F}_2^d) \subseteq \mathbb{Z}_4^{M-1}$, linear mod-$2$ projection $L = (u \bmod 2) : \mathbb{F}_2^d \to W = P \bmod 2 \le \mathbb{F}_2^{M-1}$, kernel $K = \ker L$, and second-difference $\mathbb{F}_2$-bilinear forms $B_l(x, y) = \frac{1}{2}(u_l(x \oplus y) - u_l(x) - u_l(y)) \in \mathbb{F}_2$. Then:

1. **(Singleton Fibre Theorem):** If there exists at least one $a_0 \in W$ whose mod-$2$ fibre $P_{a_0} = \{p \in P : p \bmod 2 = a_0\} = u(x_{a_0} + K)$ has size $|P_{a_0}| = 1$, then $B_l|_{K \times K} = 0$ for all $l \in [M]$, and on every fibre $F_a = x_a + K$ ($a \in W$) the map $u|_{F_a}$ is affine on $K$:
   $$u(x_a \oplus y) = u(x_a) + 2 B(x_a \oplus x_{a_0}, y) \pmod 4 \qquad (\forall y \in K).$$
   Consequently, every fibre $P_a = u(F_a)$ is an affine subspace of $a + 2\mathbb{F}_2^{M-1}$ of power-of-$2$ size $|P_a| = 2^{\mathrm{rank}\,B(x_a \oplus x_{a_0}, |_K)}$, every level set $u^{-1}(p)$ ($p \in P$) is an affine subflat of $A$, and $u$ factors through the affine quotient $A \to A / K_0 \cong \mathbb{F}_2^{\bar{d}}$ where $K_0 = \{y \in K : B(x_a \oplus x_{a_0}, y) = 0 \ \forall a \in W\}$, preserving $a_{\max}(V)$ and $e_B(V)$.
2. **(Universal Sub-Ray Lattice Monotonicity):** For any pattern set $Q \subseteq \mathbb{Z}_4^{M-1}$ with $\mathrm{rank}(N_Q) = M$ and $Q \bmod 2 = W$, let $\mathcal{U}(Q) = \{g \in (\{0\} \cup \mu_4)^Q \cap \mathrm{col\_span}_K(N_Q) : g(p) = \bar{s}(p \bmod 2)\,i^{\alpha \cdot p}\text{ for some }\bar{s} \in \Sigma(W),\ \alpha \in \mathbb{Z}_4^{M-1}\}$ and $L_{\mathrm{univ}}(Q) = \mathrm{span}_R\{c \in K^M : N_Q c \in \mathcal{U}(Q)\}$. Then for every realisable subset $P = u(A) \subseteq Q$ with $\mathrm{rank}(N_P) = M$ and $P \bmod 2 = W$, we have $L_{\mathrm{univ}}(Q) \subseteq L_{\mathrm{univ}}(P) \subseteq L_S(V)$.

## Description

Provides two general tools for bounding $a_{\max}(V)$ on single-flat $\mu_4$ stabilizer spans without enumerating all $2^{256}$ subsets of $\mathbb{Z}_4^{M-1}$:
1. Monotonicity of the universal sub-ray lattice $L_{\mathrm{univ}}(Q)$ under pattern restriction $P \subseteq Q$, which allows bounding $a_{\max}(V)$ directly on the maximal dual residue sets $Q = P_z|_W$.
2. The Singleton Fibre Theorem, which proves that a single mod-2 fibre of size $1$ forces $K = \ker L$ to be a common isotropic subspace, makes $u$ affine on every fibre $F_a = x_a + K$, forces every fibre size $|P_a|$ to be a power of $2$ with direction varying linearly in $a \oplus a_0 \in W$, and factors $u$ through a low-dimensional affine quotient $A/K_0$.

## Evidence

- Proved in `attacks/round30-structure/25-single-flat-thin-cells.md` (Lemma 1.1, Proposition 1.2, Theorem 1.5, Lemma 1.6).

## History

- 2026-04-14 created in round 30 by agent 4 (route 25).
- 2026-10-15 refereed Correct by round 30 route 28 (attacks/round30-structure/28-referee25-general-mu-cells.md Section 1): proof and computational verification audited; extended to arbitrary subflat punctures in S2220 and real M=8 / mu <= 8 in S2221. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N38.md`): Correct. The second-difference identity gives $B|_{K\times K}=0$, affineness and the $K_0$ factorisation; Lemma 1.1 gives invariance; monotonicity is row restriction. |
- 2026-10-30 Referee N38: only unsealed Prop 1.2 uses S0423, S0424; no $r$ or Smith bound enters. attacks/round36-referee/Y3-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
