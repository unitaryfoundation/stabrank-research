---
id: S2363
kind: theorem
title: "Subflat 2-adic Closure and Telescoping Coset Tree on Dicke Targets"
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S0420, S0425, S0543, S0713, S0740, S0744, S1120, S1121, S2360]
assumes: []
concludes: []
related: [S2140, S2149, S2240, S2244, S2361, S2362, S2364, S0712, S0745, S1124]
proofs: [attacks/round31-argon/04-telescoping-block-elimination-dicke.md]
referees: []
tags: [dicke-states, 2-adic, affine-flats, telescoping-tree, stabilizer-rank]
superseded_by: S3783
statement_sha: 3d80a0a81c61e721
---

## Statement

Let $R = \mathbb{Z}[\zeta_8]$, $\varpi = 1 - \zeta_8$, and let $\sum_{l=1}^r c_l \phi_l = \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)}$ be an exact stabilizer decomposition (`S0420`) with $\phi_l = \tau_l \mathbf{1}_{A_l}$, deepest $2$-adic denominator depth $E = \max_l e_l$ ($e_l = -\min(0, v_\varpi(c_l))$), and active deep layer $L_E = \{l : e_l = E\}$. Let $F = x_0 + W \subseteq \mathbb{F}_2^n$ be any affine subflat of codimension $t = n - \dim W \ge 0$ (such as a node in the telescoping flat-complement coset tree of `S0543` and `S2360(1)`). Then:

1. **(Subflat-Restricted Per-Piece $2$-adic Closure Without Codimension Loss).** Suppose $E \ge 1$. On the restricted decomposition $\sum_{l : A_l \cap F \ne \emptyset} c_l \tau_l \mathbf{1}_{A_l \cap F} = \mathbf{1}_{\Lambda_k \cap F}$ inside $\mathbb{Z}[\zeta_8]^{F}$, define for each $l \in L_E(F) := \{l \in L_E : A_l \cap F \ne \emptyset\}$ its subflat-restricted support $A'_l := A_l \cap F = x'_l + V'_l$ ($V'_l = V_l \cap W$) and subflat-restricted neighbor family $\mathcal{N}_F(l) := \{m \in L_E(F) \setminus \{l\} : A'_m \cap A'_l \ne \emptyset\}$. Then for every $l \in L_E(F)$,
   $$\dim V'_l \le 2|\mathcal{N}_F(l)| + 2.$$
   Moreover, if the pieces in $L_E(F)$ are pairwise phase-reduced on $F$ (so no pair $m \in \mathcal{N}_F(l)$ with $A'_m = A'_l$ has a constant or affine-split phase ratio on $A'_l$, cf. `S0425`), then every $m \in \mathcal{N}_F(l)$ intersects $A'_l$ in a subflat of codimension $c'_m := \dim A'_l - \dim(A'_l \cap A'_m) \ge 1$ (either directly or after replacing same-flat bent-difference pairs by their anisotropic quadratic-form radical of codimension $\ge 2$), and the sharp Kraft--polynomial covering bound (`S1120`) holds directly on $F$:
   $$\sum_{m \in \mathcal{N}_F(l)} 2^{-c'_m} \ge 1, \qquad |\mathcal{N}_F(l)| \ge \max\left\{2,\ \left\lceil \sqrt{2(\dim A'_l - 1)} \right\rceil\right\} \quad (\text{whenever } \dim A'_l \ge 1).$$
   In particular, restricting to the subflat $F$ via the $0/1$ indicator projector $\mathbf{1}_F$ incurs zero $2$-adic division loss and zero $2^{\operatorname{codim}(F)}$ fiber-averaging loss.

2. **(Polynomial-in-Codimension Leaf Bound for Telescoping Coset Trees).** Consider any telescoping flat-complement elimination tree (`S0543`, `S2360(1)`) starting at the root $F_\emptyset = \mathbb{F}_2^n$ with $M_0 = r$ stabilizer pieces. At each internal node $F$ with $M(F)$ surviving pieces ($M(F) > I_*$), suppose we select $r_{\mathrm{node}} \ge 1$ pieces $\phi_{l_1}, \dots, \phi_{l_{r_{\mathrm{node}}}}$ on $F$ whose intersected supports $A'_{l_i} = A_{l_i} \cap F$ lie inside an affine subflat $A_{\mathcal{C}} \subseteq F$ of relative codimension $m_{\mathrm{node}} = \dim F - \dim A_{\mathcal{C}} \le m_*$ and contains at most $I(A_{\mathcal{C}}) \le I_*$ surviving pieces in total (`S0712`, `S0713`, `S0745`). Branching $F$ via the telescoping partition
   $$F = A_{\mathcal{C}} \sqcup \bigsqcup_{j=1}^{m_{\mathrm{node}}} F_j$$
   of `S2360(1)` eliminates at least $r_{\mathrm{node}}$ pieces on every complement child $F_1, \dots, F_{m_{\mathrm{node}}}$ ($M(F_j) \le M(F) - r_{\mathrm{node}}$) and leaves $M(A_{\mathcal{C}}) \le I_*$ pieces on the code child $A_{\mathcal{C}}$. Then the total number of leaves $L_{\mathrm{leaves}}$, the total piece-sum across all leaves, and the maximum codimension depth $t_{\max}$ satisfy:
   $$L_{\mathrm{leaves}} \le (m_* + 1)^{\lceil (M_0 - I_*)/r_{\min} \rceil}, \qquad \sum_{\text{leaves } L} M(L) \le I_* (m_* + 1)^{\lceil (M_0 - I_*)/r_{\min} \rceil}, \qquad t_{\max} \le m_* \left\lceil \frac{M_0 - I_*}{r_{\min}} \right\rceil,$$
   where $r_{\min} = \min_{\text{nodes}} r_{\mathrm{node}}$.

## Proof

1. Since $\mathbf{1}_F$ is a $0/1$ diagonal projection, multiplying $\sum_{l=1}^r c_l \tau_l \mathbf{1}_{A_l} = \mathbf{1}_{\Lambda_k}$ by $\mathbf{1}_F$ simply restricts every function to $F \cong \mathbb{F}_2^{\dim W}$ without dividing by any power of $2$ or $\varpi$. Multiplying by $\varpi^E$ and reducing modulo $\varpi$ in $R / \varpi R \cong \mathbb{F}_2$ (`S0420`) yields the pointwise parity identity on $F$:
   $$\sum_{l \in L_E(F)} \mathbf{1}_{A'_l}(x) \equiv 0 \pmod 2 \qquad (\forall x \in F).$$
   Fixing $l \in L_E(F)$ and restricting to $A'_l = A_l \cap F \cong \mathbb{F}_2^{\dim V'_l}$, the indicator $\mathbf{1}_{A'_l}$ is identically $1$, while each $m \in \mathcal{N}_F(l)$ restricts to $\mathbf{1}_{A'_l \cap A'_m}$, giving $1 + \sum_{m \in \mathcal{N}_F(l)} \mathbf{1}_{A'_l \cap A'_m}(x) \equiv 0 \pmod 2$ on $A'_l$. Furthermore, if no other piece $m \in \mathcal{N}_F(l)$ has $A'_m = A'_l$, then each $A'_l \cap A'_m$ is a proper affine subflat of $A'_l$ of codimension $c'_m \ge 1$; by the subflat covering and polynomial degree bounds of `S0740` and `S1120` applied inside the ambient space $A'_l \cong \mathbb{F}_2^{\dim V'_l}$, we obtain $\sum_{m \in \mathcal{N}_F(l)} 2^{-c'_m} \ge 1$, $\dim V'_l \le \sum_{m \in \mathcal{N}_F(l)} c'_m$, and $|\mathcal{N}_F(l)| \ge \lceil \sqrt{2(\dim V'_l - 1)} \rceil$. Even when multiplicity $A'_m = A'_l$ occurs at top depth, the multi-depth Walsh--Hadamard congruence of `S0740` applied directly on the intrinsic flat $A'_l$ (whose indicator has Walsh divisor $\operatorname{ord}_2(|A'_l|) = \dim V'_l$ inside $A'_l$) gives $\dim V'_l \le 2|\mathcal{N}_F(l)| + 2$ without any $2^{\operatorname{codim}(F)}$ dilution.

2. Define the potential function $\Phi(F) := (m_* + 1)^{\max(0, \lceil (M(F) - I_*)/r_{\min} \rceil)}$ on the nodes of the telescoping tree. At any leaf $L$, $M(L) \le I_*$ so $\Phi(L) = 1$. At any internal node $F$ with $M(F) > I_*$, the code child $A_{\mathcal{C}}$ has $M(A_{\mathcal{C}}) \le I_*$, so $\Phi(A_{\mathcal{C}}) = 1$, while each of the $m_{\mathrm{node}} \le m_*$ complement children $F_1, \dots, F_{m_{\mathrm{node}}}$ has $M(F_j) \le M(F) - r_{\min}$, so $\lceil (M(F_j) - I_*)/r_{\min} \rceil \le \lceil (M(F) - I_*)/r_{\min} \rceil - 1$. Thus
   $$\Phi(A_{\mathcal{C}}) + \sum_{j=1}^{m_{\mathrm{node}}} \Phi(F_j) \le 1 + m_* (m_* + 1)^{\lceil (M(F) - I_*)/r_{\min} \rceil - 1} \le (m_* + 1)^{\lceil (M(F) - I_*)/r_{\min} \rceil} = \Phi(F).$$
   By induction over the tree, the number of leaves is at most $\Phi(F_\emptyset) = (m_* + 1)^{\lceil (M_0 - I_*)/r_{\min} \rceil}$. Each leaf has at most $I_*$ pieces, and along any root-to-leaf path there are at most $\lceil (M_0 - I_*)/r_{\min} \rceil$ complement steps, each increasing the codimension in $\mathbb{F}_2^n$ by at most $m_*$.

## Notes

- Part (1) resolves the `S0745` Fiber Dilution Obstruction for $2$-adic closure (`S0740`, `S1120`): while the global polynomial method (`S0712`) loses $k$ degree units per hyperplane cut unless variables are eliminated by $0$-fixing (`S0023`), the $2$-adic congruence $\sum_{l \in L_E(F)} \mathbf{1}_{A_l \cap F} \equiv 0 \pmod 2$ is purely pointwise and holds intrinsically on any subflat $F$ of any codimension.
- Part (2) shows that replacing the $2^{m_*}$ overlapping Pauli branches of Sinha--Lovitz Theorem 3.5 by the $m_* + 1$ disjoint telescoping flat branches of `S2360(1)` reduces the per-step branching factor from exponential ($2^{m_*}$) to linear ($m_* + 1$) in the code codimension $m_*$.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R01.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R01.md`): Wrong. Part 1 false: $n=7$, $k=2$, $\frac12u-\frac12v-\sum_{\vert x\vert=6}\vert x\rangle$ has $\dim6>4$; sieve pair refutes "Moreover". Route never proves Part 1. Part 2 holds for $M_0>I_*$. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: Part 1 false and not in the route; S3783 is route Theorem 4.1(1) with an exceptional set, S3784 is Part 2 with $M_0>I_*$; Evidence in attacks/round35-repair/referee-R01.md.
