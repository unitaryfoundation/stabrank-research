---
id: S2803
slug: leader-pair-flat-decomposition-high-pair-kraft-exclusion
title: Leader-pair flat decomposition and Kraft exclusion of low 3-cells on high-dimension pair flats
kind: theorem
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
tags: [k-general, carry, 2-adic, pair-web, kraft-inequality, ov3, leader-pair]
uses: [S0052, S0065, S2241, S2343, S2346, S2401, S2802]
related: [S2108]
proofs: [attacks/round31-argon/26-point-anchored-hyperplane-ov3.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3874
statement_sha: 2c00da99cc2e9806
---

## Statement

Let $f = \sum_{l=1}^M c_l \phi_l$ satisfy $f|_{\Lambda_k} = \delta_{0^n}$ in the setting of `S2346` and `S2802`, and group all realized deep 3-cells $\Omega_T^\circ$ ($T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ with $e_1 = e_2 > e_3$) by their unique deepest leader pair $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lead}}$, where $A_{12} := B_{l_1} \cap B_{l_2}$, $d_{12} := \dim A_{12}$, and $\mathcal{T}_3(l_1, l_2) := \{l_3 \in H_{\mathrm{deep}} : e_{l_3} < e_1,\; \Omega_{\{l_1,l_2,l_3\}}^\circ \ne \emptyset\}$. Fix a codimension cutoff $c_* \ge 1$ and define the pair-flat dimension threshold $d_2^* := T_* + c_* + 1$.

1. (**Medium-dimension leader-pair absorption ($d_{12} \le d_2^*$)**: $\binom{M}{3} \to \binom{M}{2}$ reduction) For every leader pair $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lead}}$ with $d_{12} \le d_2^*$, the entire union of 3-cells over all third states $l_3 \in \mathcal{T}_3(l_1, l_2)$ is contained in the single pair flat $A_{12}$:
   $$\bigcup_{l_3 \in \mathcal{T}_3(l_1, l_2)} \Omega_{\{l_1,l_2,l_3\}}^\circ \;\subseteq\; A_{12} \cap (\Lambda_k \setminus \{0^n\}), \qquad |A_{12} \cap \Lambda_k| \le D_k(d_{12}) \le D_k(d_2^*).$$
   Thus all $|\mathcal{T}_3(l_1, l_2)| \le M$ third-state branches under $\{l_1, l_2\}$ collapse into a single flat $A_{12}$ of bounded layer capacity $D_k(T_* + c_* + 1)$.

2. (**High-dimension leader-pair Kraft exclusion ($d_{12} > d_2^*$)**: codimension barrier) For every leader pair $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lead}}$ with $d_{12} > d_2^* = T_* + c_* + 1$, every realized 3-cell $T = \{l_1, l_2, l_3\}$ has $\dim F_*(T) \le T_* + 1$ by `S2802(2)` (and if $\dim A_{123} \le T_* + 1$, then $A_{123} = A_{12} \cap B_{l_3}$ itself has dimension $\le T_* + 1$). Consequently, every such 3-cell sub-hull $F_*(T)$ (or triple flat $A_{123}$ with $\dim A_{123} \le T_* + 1$) has codimension in $A_{12}$ satisfying
   $$\mathrm{codim}_{A_{12}}(F_*(T)) = d_{12} - \dim F_*(T) \ge d_{12} - (T_* + 1) \ge c_* + 1.$$
   Therefore, on the zero-locus $Z_{12} \subseteq A_{12}$ of the leader pair $c_{l_1}\phi_{l_1} + c_{l_2}\phi_{l_2}$ (which is an affine union of subflats of codimension $\le 3$ in $A_{12}$, having density $\ge 2^{-3} = \frac{1}{8}$ whenever $Z_{12} \ne \emptyset$), if $c_* \ge \lceil \log_2 |\mathcal{T}_3(l_1, l_2)| \rceil + 3$, then the Kraft weight of all low-dimension 3-cells inside $A_{12}$ satisfies
   $$\sum_{l_3 \in \mathcal{T}_3(l_1, l_2)} \frac{|F_*(\{l_1,l_2,l_3\})|}{|A_{12}|} \le |\mathcal{T}_3(l_1, l_2)| \cdot 2^{-(c_* + 1)} \le 2^{-4} = \frac{1}{16} < \frac{|Z_{12}|}{|A_{12}|},$$
   leaving at least $\frac{1}{2}|Z_{12}| \ge 2^{d_{12}-4}$ points of $Z_{12}$ uncovered by all 3-cells $\bigcup_{l_3} F_*(\{l_1,l_2,l_3\})$.

## Proof Sketch

(1) Since $\Omega_{\{l_1,l_2,l_3\}}^\circ \subseteq A_{123} = A_{12} \cap B_{l_3} \subseteq A_{12}$, taking the union over $l_3 \in \mathcal{T}_3(l_1, l_2)$ stays inside $A_{12}$, whose intersection with $\Lambda_k$ has size at most $D_k(d_{12}) \le D_k(d_2^*)$ (`S0065`).
(2) By `S2802(2)`, every realized deep 3-cell $T = \{l_1, l_2, l_3\}$ has $\dim F_*(T) \le T_* + 1$. When $d_{12} \ge T_* + c_* + 2$, the ratio $|F_*(T)|/|A_{12}| = 2^{\dim F_*(T) - d_{12}} \le 2^{-(c_* + 1)}$. Summing over $l_3 \in \mathcal{T}_3(l_1, l_2)$ gives total measure at most $|\mathcal{T}_3(l_1, l_2)| 2^{-(c_*+1)} |A_{12}| \le 2^{-4}|A_{12}|$, whereas on $A_{12}$ the two-term leader sum $c_{l_1}\phi_{l_1} + c_{l_2}\phi_{l_2}$ vanishes on a subflat (or pair of subflats) $Z_{12}$ of codimension $\le 3$ (`S2241`). Full details in `attacks/round31-argon/26-point-anchored-hyperplane-ov3.md`, Section 4.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X1.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X1.md`): Wrong. Clause 2 quotes S2802(2); example A gives $\mathrm{codim}_{A_{12}}F_*(T)\le2$ and Kraft weight $\ge\frac14>\frac1{16}$. Clause 1 is a containment and holds. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: strong form S2803(2) falls to the S2802 example; S2803(1) is true but unused alone; successor S3874.
