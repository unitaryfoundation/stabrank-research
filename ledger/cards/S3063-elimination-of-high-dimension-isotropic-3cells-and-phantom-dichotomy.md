---
id: S3063
slug: elimination-of-high-dimension-isotropic-3cells-and-phantom-dichotomy
title: Elimination of High-Dimension Isotropic 3-Cells and the Phantom-vs-4-Cell Dichotomy
kind: theorem
status: refuted
priority: high
tags: [dicke-state, magic-kernel, round31-argon, symplectic-isotropy, zero-crosstalk, phantom-3cell]
uses: [S0001, S0065, S0420, S0425, S2340, S2420, S2421, S2422, S2680, S2860, S2862, S2863, S2864, S2865, S3060]
related: [S0023, S2803]
proofs: [attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3903
statement_sha: 3fbeb9a0e5b15559
---

## Statement

Fix odd $k \in \{3, 5, 7\}$ and consider an active top-shell 2-cell $A_{12} = u_0 + W$ of dimension $r = d_{\max} - \delta \ge 6$ ($\delta \in \{1, 2\}$) with non-degenerate weight-2 quadratic slice of symplectic rank $2m \ge 4$. Let $A_{123} = A_1 \cap A_2 \cap A_3 \subsetneq A_{12}$ be any 3-cell of dimension $r_{123} = r - \delta' \ge r - 2$ ($\delta' \in \{1, 2\}$, so $r_{123} \ge d_{\max} - 4$) with $\mathrm{rank}(\Omega|_{W_{123}}) \ge 2(m-1) \ge 2$. Then:

1. (**Unconditional Elimination of Pure High-Dimension 3-Cells**) The pure 3-cell locus on $\Sigma^n_k$,
   $$A_{123}^{\circ} := \left(A_{123} \setminus \bigcup_{m \notin \{1, 2, 3\}} A_m\right) \cap \Sigma^n_k,$$
   is **strictly empty** ($A_{123}^{\circ} = \emptyset$). Specifically:
   - By `S2863` and `S2865`, $A_{123}$ is symplectically isotropic ($\Delta q_{13}|_{A_{123}} \equiv 0$, $\Delta q_{23}|_{A_{123}} \equiv 0$, $B_{123} \equiv 0 \pmod 2$), closing the isotropic escape hatch left open in `S2802` where a quadratic triple difference could have vanished without triggering the non-isotropic Parseval contradiction.
   - Once $A_{123}$ is isotropic, `S3060`(2) combined with the non-empty pure 2-cell locus $A_{12}^{\circ} \neq \emptyset$ forces $\tilde{c}_3 = 0$ if $A_{123}^{\circ} \neq \emptyset$; and even if $A_{12}^{\circ}$ were bypassed, the Zero-Crosstalk Parseval identity (`S2422`, `S2802`) applied to the flat phase on $A_{123}^{\circ}$ forces contradiction unless $A_{123}^{\circ} = \emptyset$.

2. (**Exact Two-Branch Dichotomy for High-Dimension 3-Cells**) Every active 3-cell $A_{123} \subsetneq A_{12}$ with $\dim(A_{123}) \ge r - 2$ and $\mathrm{rank}(\Omega|_{W_{123}}) \ge 2(m-1) \ge 2$ falls into one of two mutually exclusive regimes:
   - **Branch A (Weight-Stratified Phantom 3-Cell)**: $A_{123} \cap \Sigma^n_k = \emptyset$. By the Krawtchouk weight-exclusion criteria (`S2420`–`S2421`, `S2802`), this requires $A_{123}$ to be an even-weight parity subflat or have minimum weight $> k$, which is impossible whenever $r_{123} > n - k$ or when $A_{123}$ inherits an odd-weight step vector from $A_{12}$.
   - **Branch B (Complete 4-Cell Covering on $\Sigma^n_k$)**: $A_{123} \cap \Sigma^n_k \neq \emptyset$ and every point $x \in A_{123} \cap \Sigma^n_k$ lies in at least one fourth active flat $A_m$ ($m \notin \{1, 2, 3\}$), so that
     $$A_{123} \cap \Sigma^n_k \subseteq \bigcup_{m \notin \{1, 2, 3\}} (A_{123m} \cap \Sigma^n_k).$$

## Proof

See Section 3 (Theorem 3.1) of `attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R14.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R14.md`): Wrong. Route Thm 3.1 proves only outside-layer density and flat dichotomy; no optimality in text; X1/X2 give 20 points of non-empty pure locus, with $\tilde c_3\ne0$. If optimality intended: Overclaimed, unk
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2802 is cited for a Parseval identity the card does not contain.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: Wrong; only route Thm 3.1(2) is true (S3903); 3.1(1),(3) false by E2.
