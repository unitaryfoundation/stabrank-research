---
id: S2460
kind: lemma
title: "Single-flat stabilizer code merging, subgroup-sum Gauss valuation formula, and zero-loss r=0 hyperplane split"
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0420, S0500, S2160, S2161]
assumes: []
concludes: []
related: [S2107]
proofs: [attacks/round31-argon/09-single-flat-l1-code-merging.md]
referees: []
tags: [single-flat, code-merging, gauss-sum, shift-difference, hyperplane-split]
superseded_by: S3786
statement_sha: 7b96f8dc3f40b291
---

## Statement

Let $A \cong \mathbb{F}_2^d$ be a single affine flat ($0 \in A$), and let $\tau_1, \dots, \tau_M \in S(V)$ be $M$ linearly independent full-support quadratic phase states on $A$, normalized so $\tau_l(0) = 1$:
$$\tau_l(x) = i^{\ell_l(x)}(-1)^{q_l(x)}, \qquad \tau_l(x+y) = \tau_l(x)\tau_l(y)(-1)^{B_l(x,y)}, \qquad B_l(x,y) := B_{q_l}(x,y) \oplus \ell_l(x)\ell_l(y).$$
For each $l \in \{1, \dots, M\}$ and $y \in \mathbb{F}_2^d$, define the signed Pauli stabilizer operator $(P_{l,y} f)(x) := \tau_l(y)^{-1}(-1)^{B_l(x,y)}f(x+y)$. Then:

1. **(Diagonal Stabilizer Action & Pairwise Code Merging):** $H_{\tau_l} := \{P_{l,y} : y \in \mathbb{F}_2^d\} \cong \mathbb{F}_2^d$ fixes $\tau_l$ pointwise, preserves $S(V)$ and $L_S(V)$, and acts diagonally on every $\tau_j$:
   $$(P_{l,y}\tau_j)(x) = \frac{\tau_j(y)}{\tau_l(y)}(-1)^{(B_j - B_l)(x,y)}\tau_j(x).$$
   The pairwise stabilizer intersection $H_{\tau_l} \cap H_{\tau_j}$ corresponds to the subgroup $U_{\{l,j\}} = \{y \in \ker(B_j - B_l) : \tau_j(y) = \tau_l(y)\} \le \mathbb{F}_2^d$ of codimension $\mathrm{rank}(B_j - B_l) + \epsilon_{j,l}$ ($\epsilon_{j,l} \in \{0,1,2\}$).
2. **(Subgroup-Sum Gauss Valuation Formula):** For any $\mathbb{F}_2$-subspace $U \le \mathbb{F}_2^d$ of dimension $k$, the subgroup-sum operator $S_{l,U} := \sum_{y \in U} P_{l,y}$ satisfies $S_{l,U}\tau_l = 2^k \tau_l$, and for every $j \in \{1, \dots, M\}$ either $S_{l,U}\tau_j = 0$ or
   $$S_{l,U}\tau_j = u_{j,l} \varpi^{2k - d_{j,l}(U)} \phi_{j,l},$$
   where $u_{j,l} \in \{\pm 1, \pm i\}$, $\phi_{j,l} \in S(V)$ is a single subflat stabilizer state supported on a translate $F_{j,l}(U)$ of $U \cap \mathrm{rad}((B_j - B_l)|_{U \times U})^\perp$, and $d_{j,l}(U) = \dim U - \dim(U \cap \mathrm{rad}((B_j - B_l)|_{U \times U})) + \delta_{j,l}(U) \in \{0, 1, \dots, k\}$.
3. **(Zero-Loss $r_{12} = 0$ Hyperplane Split):** If $B_1 = B_2$ on $\mathbb{F}_2^d$, so $\tau_2(x) = \zeta(-1)^{\ell(x)}\tau_1(x)$ ($\zeta \in \{\pm 1, \pm i\}$, $0 \ne \ell \in (\mathbb{F}_2^d)^*$), and $\tau_1, \tau_3, \dots, \tau_M$ are linearly independent on at least one of the two hyperplanes $H_b = \{\ell(x) = b\}$ ($b \in \{0,1\}$), then
   $$a_{\max}(V) \le \bar{e}_B(M-1).$$
4. **($\pm i$ Shift-Difference Elimination):** If there exists $y \in \ker(B_2 - B_1)$ with $\tau_2(y)/\tau_1(y) = \pm i$, then $(I - P_{1,y})\tau_1 = 0$, $(I - P_{1,y})\tau_2 = (1 \mp i)\tau_2 = u \varpi \tau_2$, and $(I - P_{1,y})L_V \subset L_S(V) + \mathrm{span}(\tau_2, \dots, \tau_M)$.

## Proof

1. Using $\tau_j(x+y) = \tau_j(x)\tau_j(y)(-1)^{B_j(x,y)}$, direct substitution gives $(P_{l,y}\tau_j)(x) = \tau_l(y)^{-1}(-1)^{B_l(x,y)}\tau_j(x)\tau_j(y)(-1)^{B_j(x,y)} = \frac{\tau_j(y)}{\tau_l(y)}(-1)^{(B_j - B_l)(x,y)}\tau_j(x)$. In particular, $P_{l,y}\tau_j = \tau_j$ if and only if $(B_j - B_l)(x,y) = 0$ for all $x \in \mathbb{F}_2^d$ (i.e. $y \in \ker(B_j - B_l)$) and $\tau_j(y) = \tau_l(y)$. On $\ker(B_j - B_l)$, the ratio $y \mapsto \tau_j(y)/\tau_l(y)$ has trivial bilinear form $B_j - B_l = 0$, hence is a group homomorphism $\ker(B_j - B_l) \to \{\pm 1, \pm i\}$ whose kernel has codimension $\epsilon_{j,l} \in \{0,1,2\}$.
2. Summing over $y \in U$ gives $(S_{l,U}\tau_j)(x) = \tau_j(x) \sum_{y \in U} \frac{\tau_j(y)}{\tau_l(y)}(-1)^{(B_j - B_l)(x,y)}$. The summand is a quadratic phase function on $U$ with bilinear form $(B_j - B_l)|_{U \times U}$. By the binary quadratic Gauss sum evaluation (`S0500`), the sum vanishes unless the radical character on $R_{j,l}(U) := \mathrm{rad}((B_j - B_l)|_{U \times U})$ equals $1$ (which defines an affine flat $F_{j,l}(U)$ of $x \in \mathbb{F}_2^d$), and on $F_{j,l}(U)$ its $\varpi$-adic valuation is $2\dim R_{j,l}(U) + \mathrm{rank}((B_j - B_l)|_{U \times U}) - \delta_{j,l}(U) = 2k - d_{j,l}(U)$ times a single quadratic phase state $\phi_{j,l} \in S(V)$ supported on $F_{j,l}(U)$.
3. Suppose $\tau_1, \tau_3, \dots, \tau_M$ are linearly independent on $H_0 = \{\ell = 0\}$ (the case $H_1$ is identical). For any $t = \sum_{l=1}^M c_l \tau_l \in L_V$, since $\tau_2|_{H_0} = \zeta \tau_1|_{H_0}$, restricting to $H_0$ gives $(c_1 + \zeta c_2)\tau_1|_{H_0} + \sum_{l=3}^M c_l \tau_l|_{H_0} \in R^{H_0}$. By definition of $\bar{e}_B(M-1)$, $\varpi^{\bar{e}_B(M-1)}(c_1 + \zeta c_2) \in R$ and $\varpi^{\bar{e}_B(M-1)} c_l \in R$ for all $l \ge 3$. Subtracting $(c_1 + \zeta c_2)\varpi^{\bar{e}_B(M-1)}\tau_1 + \sum_{l=3}^M (\varpi^{\bar{e}_B(M-1)} c_l)\tau_l \in L_S(V)$ leaves $\varpi^{\bar{e}_B(M-1)} c_2 (\tau_2 - \zeta \tau_1) = -2\zeta \varpi^{\bar{e}_B(M-1)} c_2 \mathbf{1}_{H_1}\tau_1 \in R^{A}$. Since $\phi_1 := \mathbf{1}_{H_1}\tau_1 = \frac{1}{2}(\tau_1 - \zeta^{-1}\tau_2) \in S(V)$ is a unit-valued stabilizer state on $H_1$, this remainder is an $R$-multiple of $\phi_1 \in S(V)$, so $\varpi^{\bar{e}_B(M-1)} t \in L_S(V)$.
4. Immediate from (1) with $y \in \ker(B_2 - B_1)$ and $\tau_2(y)/\tau_1(y) = \pm i$. $\blacksquare$

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R02.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R02.md`): Wrong. $P_{l,y}$ does not preserve $V$: for $\tau_1=1$, $\tau_2=(-1)^{x_1x_2}$, $P_{1,e_1}\tau_2\notin V$. Clause 1 "preserves $S(V)$, $L_S(V)$" and clause 2 "$\phi\in S(V)$" are false. Clause 3 holds. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: clauses 1, 2 fail, $P_{l,y}$ does not preserve $V$; S3785 gives exact valuation $2k-r$; clause 3 is S3786; clause 4 vacuous; Evidence in attacks/round35-repair/referee-R02.md.
