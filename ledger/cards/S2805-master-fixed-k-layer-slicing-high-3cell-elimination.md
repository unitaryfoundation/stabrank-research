---
id: S2805
slug: master-fixed-k-layer-slicing-high-3cell-elimination
title: Master fixed-k layer slicing inequality with zero-cost high-3-cell elimination
kind: theorem
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
tags: [k-general, carry, 2-adic, pair-web, ov3, ov4, layer-slicing, stabilizer-rank]
uses: [S0052, S0065, S2241, S2343, S2346, S2800, S2801, S2802, S2803, S2804]
related: [S0023, S0338, S2108]
proofs: [attacks/round31-argon/26-point-anchored-hyperplane-ov3.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3879
statement_sha: cbc7684cec663a41
---

## Statement

Let $n \ge k \ge 2$ and let $f = \sum_{l=1}^M c_l \phi_l$ satisfy $f|_{\Lambda_k} = \delta_{0^n}$ with deep tower shelf $H_{\mathrm{deep}}$, $M_{\mathrm{deep}} = |H_{\mathrm{deep}}| \le M$, $a_2 = e_{\max}(H_{\mathrm{deep}}^{(2)}) > \lceil 5k/2 \rceil + 3$, and $T_* = a_2 - 1 + \lceil 5k/2 \rceil$.

1. (**Unconditional 3-cell affine-hull capacity bound**) By `S2802(2)`, every realized deep 3-cell $T \in \binom{H_{\mathrm{deep}}}{3}$ has $\dim \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \le T_* + 1$ and decomposes into at most two parity sub-hulls $F_*(T,0), F_*(T,1)$ of dimension $\le T_*$, so that
   $$|\Omega_T^\circ| \le \min\bigl(D_k(T_* + 1),\; 2 D_k(T_*)\bigr) \qquad \forall\, T \in \binom{H_{\mathrm{deep}}}{3}.$$

2. (**Master hybrid pair/triple layer slicing inequality**) For any choice of pair-flat dimension threshold $d_2^* \ge T_* + 1$, let $\mathcal{P}_{\mathrm{lead}}^{\le d_2^*} := \{\{l_1,l_2\} \in \mathcal{P}_{\mathrm{lead}} : \dim A_{12} \le d_2^*\}$ and $\mathcal{P}_{\mathrm{lead}}^{> d_2^*} := \{\{l_1,l_2\} \in \mathcal{P}_{\mathrm{lead}} : \dim A_{12} > d_2^*\}$. Then the global weight-$\le k$ layer $\Lambda_k \setminus \{0^n\}$ satisfies the exact covering inequality
   $$\sum_{j=1}^k \binom{n}{j} = |\Lambda_k \setminus \{0^n\}| \;\le\; M_{\mathrm{deep}} D_k(T_*) + \binom{M_{\mathrm{deep}}}{2} D_k(T_*) + |\mathcal{P}_{\mathrm{lead}}^{\le d_2^*}| D_k(d_2^*) + \sum_{\{l_1,l_2\} \in \mathcal{P}_{\mathrm{lead}}^{> d_2^*}} \sum_{l_3 \in \mathcal{T}_3(l_1,l_2)} 2 D_k(T_*) + |\mathrm{Ov}_4(H_{\mathrm{deep}}) \cap (\Lambda_k \setminus \{0^n\})|.$$
   In particular, taking $d_2^* = T_* + 1$ (or grouping all triples directly via `S2802(3)`), the high-dimension 3-cell obstruction of `S2346(3)` is completely eliminated and replaced by at most $\binom{M_{\mathrm{deep}}}{3} \cdot 2 D_k(T_*)$ (or $|\mathcal{P}_{\mathrm{lead}}| D_k(d_2^*)$ when high-dimension leader pairs have $\mathcal{T}_3(l_1,l_2) = \emptyset$):
   $$\binom{n}{k} \le \left(M + \binom{M}{2} + 2\binom{M}{3}\right) D_k(T_*) + |\mathrm{Ov}_4(H_{\mathrm{deep}}) \cap (\Lambda_k \setminus \{0^n\})|.$$

3. (**Conditional polynomial and near-dimension bounds at $k=3, 5$**) Suppose $f$ is a decomposition on $\Lambda_k$ ($k \ge 3$ odd) with $\mathrm{Ov}_4(H_{\mathrm{deep}}) \cap (\Lambda_k \setminus \{0^n\}) = \emptyset$ and Uniform Deep Tower Cutoff $a_2 \le C_k$:
   - Unconditionally under these two hypotheses, $\binom{n}{k} \le (M + \binom{M}{2} + 2\binom{M}{3}) D_k(C_k - 1 + \lceil 5k/2 \rceil)$, which forces $M = \Omega(n^{k/3})$ (giving $M = \Omega(n)$ at $k=3$ and $M = \Omega(n^{5/3})$ at $k=5$);
   - If in addition every leader pair $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lead}}$ satisfies $\dim A_{12} \le d_2^* = O_k(1)$ (or has $|\mathcal{T}_3(l_1, l_2)| = 0$ for $\dim A_{12} > d_2^*$ via `S2803(2)`), then the $\binom{M}{3}$ term vanishes identically and $\binom{n}{k} \le (M + \binom{M}{2}) D_k(d_2^*)$, yielding $M = \Omega(n^{k/2})$ ($M = \Omega(n^{3/2})$ at $k=3$ and $M = \Omega(n^{5/2})$ at $k=5$).

## Proof Sketch

(1) By `S2802(2)`, $\Omega_T^\circ = \Omega_{T,0}^\circ \cup \Omega_{T,1}^\circ$ where each $\Omega_{T,a}^\circ$ has affine hull $F_*(T,a)$ of dimension $\le T_*$. By `S0065`, $|F_*(T,a) \cap \Lambda_k| \le D_k(T_*)$ and $|F_*(T) \cap \Lambda_k| \le D_k(T_* + 1)$.
(2) Combining `S2346(3)` with `S2802(3)` and partitioning the realized deep 3-cells by their leader pair $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lead}}$ via `S2803(1)`: leader pairs with $\dim A_{12} \le d_2^*$ absorb all their 3-cells into $A_{12} \cap \Lambda_k$ of size $\le D_k(d_2^*)$, while leader pairs with $\dim A_{12} > d_2^*$ contribute at most $2 D_k(T_*)$ per active third state $l_3 \in \mathcal{T}_3(l_1, l_2)$.
(3) Immediate from (2) since $D_k(T_*) = O_k(1)$ when $a_2 \le C_k$. Full details in `attacks/round31-argon/26-point-anchored-hyperplane-ov3.md`, Section 6.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X1.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X1.md`): Wrong. Clause 1 and the first display of 2 fail on example A (no $\lvert L\rvert$ term). In the sealed wording $f\vert_{\Lambda_k}=\delta_{0^n}$, E5 with $M=3$ refutes every clause, 3 included. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: strong form S2805(1)-(2) falls to the S2802 example.
