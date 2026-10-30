---
id: S3205
slug: fixed-k-ov3-ov4-elimination-master-slicing-k3-k5-k7
title: Master Point-Anchored Grassmannian Slicing and Ov3/Ov4 Elimination Table for Fixed k in {3, 5, 7}
kind: theorem
status: refuted
priority: high
tags: [round-31, wave-3, fixed-k, k3, k5, k7, ov3-elimination, ov4-elimination, grassmannian-slicing, layer-cell-hull]
uses: [S0001, S0004, S0052, S0065, S2240, S2422, S2760, S2761, S2780, S2781, S2782, S2783, S2784, S2801, S2821, S2824, S2842, S3200, S3201, S3202, S3203, S3204]
related: [S0045, S0622, S2149, S3206]
proofs: [attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md]
scripts: [scripts/r31_46_grassmannian_ov4_elimination_verify.py]
created: 2026-10-22
date: 2026-10-22
superseded_by: S4024
statement_sha: 2eda9cf6bcc06da6
---

## Statement

Let $n \ge 5$ and let $A$ be a gap-free canonical hyperplane realization over $\mathbb{Q}(\zeta_8)$ with active exponent bound $k \in \{3, 5, 7\}$ (`S0052`). For every realized deep cell $T \subseteq H_{\mathrm{deep}}$ ($1 \le |T| \le 4$, $\Omega_T^\circ \ne \emptyset$) and every anchor $x_0 \in \Omega_T^\circ$:

1. **(Explicit Slicing Thresholds for $k \in \{3, 5, 7\}$).** The effective non-vanishing degree $b_{\mathrm{deep}}^*(T)$, the $k$-independent point-indicator slicing threshold $d_{0,\mathrm{deep}}^*(T) = b_{\mathrm{deep}}^*(T) + 1$ on $E_*^{(0)}(x_0)$ and $E_{\ker}^{(0)}(x_0)$ (`S3200`), the hull dimension threshold $d_{\mathrm{hull}}^*(T; k) := (k - r_1) + d_{0,\mathrm{deep}}^*(T)$ guaranteeing $\dim E_*^{(0)}(x_0) \ge d_{0,\mathrm{deep}}^*(T)$, and the unconditional hull threshold $d_{\mathrm{tr}}^*(k; b_{\mathrm{deep}}^*(T))$ on $F_*(T)$ (`S3201`) are given by:

   | Deep Cell $T \subseteq H_{\mathrm{deep}}$ | $b_{\mathrm{deep}}^*(T)$ | $d_{0,\mathrm{deep}}^*(T)$ on $E_*^{(0)}(x_0)$ | $d_{\mathrm{hull}}^*(T; k)$ ($r_1 \ge 1$) for $k=3, 5, 7$ | $d_{\mathrm{tr}}^*(k; b_{\mathrm{deep}}^*(T))$ on $F_*(T)$ for $k=3, 5, 7$ |
   | :--- | :---: | :---: | :---: | :---: |
   | $\|T\| = 1$ | $0$ | $1$ | $3,\; 5,\; 7$ | $4,\; 6,\; 8$ |
   | $\|T\| = 2$ | $2$ | $3$ | $5,\; 7,\; 9$ | $5,\; 7,\; 9$ |
   | $\|T\| = 3$ ($\delta = 1$) | $3$ | $4$ | $6,\; 8,\; 10$ | $6,\; 8,\; 10$ |
   | $\|T\| = 3$ ($\delta \ge 2$) | $2$ | $3$ | $5,\; 7,\; 9$ | $5,\; 7,\; 9$ |
   | $\|T\| = 4$ (general deep) | $6$ | $7$ | $9,\; 11,\; 13$ | $7,\; 9,\; 11$ |
   | $\|T\| = 4$ ($e_1 - e_3 \ge 2$) | $5$ | $6$ | $8,\; 10,\; 12$ | $7,\; 9,\; 11$ |
   | $\|T\| = 4$ ($4+0,\, e_1=1,\, e_{\mathrm{sh}}=0$) | $0$ | $1$ | $3,\; 5,\; 7$ | $4,\; 6,\; 8$ |

2. **(Multiplicity-Kraft Forcing of Deeper Overlaps $\mathrm{Ov}_{|T|+1}(H)$).** Whenever $\dim E_*^{(0)}(x_0) \ge d_{0,\mathrm{deep}}^*(T)$ (or whenever $d_*(T) \ge \min(d_{\mathrm{hull}}^*(T; k),\, d_{\mathrm{tr}}^*(k; b_{\mathrm{deep}}^*(T)))$):
   - Every subflat $W = x_0 + U \subseteq E_*^{(0)}(x_0)$ of dimension $d_{0,\mathrm{deep}}^*(T)$ (and every subflat $W = x_0 + U \subseteq F_*(T)$ of dimension $d_{\mathrm{tr}}^*(k; b_{\mathrm{deep}}^*(T))$) intersects an active deeper hyperplane $A_l$ ($l \in \mathcal{L}_{\mathrm{act}}^*(T)$), forcing $\mathrm{Ov}_{|T|+1}(H) \ne \emptyset$.
   - The active deeper punctures satisfy both the codimension-$\ge 2$ hull Kraft bound $\sum_{l \in \mathcal{L}_{\mathrm{act}}^*(T),\, 2 \le c^*_l \le d_{\mathrm{tr}}^*} 2^{-c^*_l} > 2^{-d_{\mathrm{tr}}^*}$ on $F_*(T)$ and the $k$-independent Kraft bound $\sum_{l \in \mathcal{L}_{\mathrm{act}}(E_*^{(0)}),\, c_l \le d_{0,\mathrm{deep}}^*} 2^{-c_l} > 2^{-d_{0,\mathrm{deep}}^*}$ on $E_*^{(0)}(x_0)$, as well as the outside-$\Lambda_k$ pivot subflat Kraft bound $\sum_{l \in \mathcal{L}_{\mathrm{act}}(F_{I_+})} 2^{-\mathrm{codim}(F_{I_+} \cap A_l)} \ge 2^{-b_{\mathrm{deep}}^*(T)}$ on $F_{I_+}(F_*(T)) \subseteq F_*(T) \setminus \Lambda_k$.

3. **(Explicit Terminal Cell Caps When $\mathrm{Ov}_{|T|+1}(H_{\mathrm{deep}}) = \emptyset$ and $H_{\mathrm{sh}}$ Acts Trivially on $F_*(T)$).** Under the hypotheses of Item 2, if a deep cell $T \in \binom{H_{\mathrm{deep}}}{\mu_0}$ ($\mu_0 \in \{3, 4\}$) has no active deeper punctures on $F_*(T)$, then $\dim E_*^{(0)}(x_0) \le b_{\mathrm{deep}}^*(T)$ and $d_*(T) \le \min(k - r_1 + b_{\mathrm{deep}}^*(T),\, d_{\mathrm{tr}}^*(k; b_{\mathrm{deep}}^*(T)) - 1)$, giving:
   - For **$\mu_0 = 3$ (deep 3-cells)**:
     - **$k = 3$ ($r_1 \ge 1$):** $d_*(T) \le 5$ ($\delta = 1$) and $d_*(T) \le 4$ ($\delta \ge 2$), capping $|\Omega_T^\circ| \le 32$ ($\delta=1$) and $|\Omega_T^\circ| \le 16$ ($\delta \ge 2$).
     - **$k = 5$ ($r_1 \ge 1$):** $d_*(T) \le 7$ ($\delta = 1$, $|\Omega_T^\circ| \le 114$) and $d_*(T) \le 6$ ($\delta \ge 2$, $|\Omega_T^\circ| \le 57$).
     - **$k = 7$ ($r_1 \ge 1$):** $d_*(T) \le 9$ ($\delta = 1$) and $d_*(T) \le 8$ ($\delta \ge 2$).
   - For **$\mu_0 = 4$ (deep 4-cells)**:
     - **$k = 3$:** $d_*(T) \le 6$ ($|\Omega_T^\circ| \le 64$, and $d_*(T) \le 2, |\Omega_T^\circ| \le 4$ when $e_1 = e_4 = 1, e_{\mathrm{sh}} = 0$).
     - **$k = 5$:** $d_*(T) \le 8$ ($|\Omega_T^\circ| \le 256$).
     - **$k = 7$:** $d_*(T) \le 10$ ($|\Omega_T^\circ| \le 1024$).

## Proof

See Section 6 (Theorem 6.1) of `attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md`. Verified in `scripts/r31_46_grassmannian_ov4_elimination_verify.py` (Suite 5).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R20.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R20.md`): Wrong. Clause 2: 2-cell on $\mathrm{Odd}(\mathbb{F}_2^6)\times\{0\}$, $k=3$, $d_*=5=d_{\mathrm{tr}}$, $r_1=0$, $g=e_2$, unpunctured. Theorem 6.1 is a different theorem; $d_{\mathrm{tr}}$ undefined anywhere. 
- 2026-10-30 attacks/round35-repair/W2-L-report.md: a different theorem from route Thm 6.1, clause 2 false, $d_{\mathrm{tr}}$ undefined; successors S4024, S4025, (2)(c) is in S4013, (1) is S3879.
