---
id: S3083
title: "Universal Mixed-Layer Extinction for All Pure 3-Cells of Minimum Depth at Least 3"
kind: theorem
status: refuted
priority: high
tags: [dicke-state, stabilizer-rank, 3-cells, mixed-layer-extinction, phase-locking]
uses: [S0001, S0041, S0164, S2342, S2346, S2401, S2402, S2681, S2682, S2683, S3750, S3923]
related: [S0023, S0351, S0622]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Prove that every pure 3-cell core of minimum depth e_3 >= 3 decomposes into branch slices that are individually strictly weight-pure or strictly weight-avoiding, removing the co-locked leaders hypothesis of S2346."}
superseded_by: S3925
statement_sha: 8962afd1a58d4197
---

## Statement

Let $T = \{l_1, l_2, l_3\} \subset L$ be any 3-cell in an exact stabilizer decomposition of $\ket{D_k^n}$ with ordered $\varpi$-adic depths $e_1 = e_2 \ge e_3 \ge 3$. (Equi-depth 3-cells $e_1 = e_2 = e_3 \ge 1$ have $\Omega_T^\circ \subset \Lambda_k$ by Parity Annihilation `S2342`, so assume $e_1 = e_2 > e_3 \ge 3$.)

Let $\Omega_T^H \subset \Omega_T^\circ$ be any connected affine component of the pure 3-cell core (in particular, $\Omega_T^H = \Omega_T^\circ$ whenever $\Omega_T^\circ = A_{l_1} \cap A_{l_2} \cap A_{l_3}$). For each branch $b \in \{1, 2, 3, 4\}$, put $\Omega_{T, b}^H := \{x \in \Omega_T^H : \Phi_{l_1, l_2}(x) = \zeta_b\}$. Then:

1. **Branch-Slice Weight Constancy:** On each branch slice $\Omega_{T, b}^H$, the Dicke indicator $\mathbf{1}_{\Lambda_k}(x)$ is **constant**: either $\Omega_{T, b}^H \subset \Lambda_k$ (weight-pure) or $\Omega_{T, b}^H \cap \Lambda_k = \varnothing$ (weight-avoiding), with constant value
   $$\mathbf{1}_{\Lambda_k}(x) = \left|\tilde{c}_{l_3}^{(b)}(l_1, l_2)\right| \in \{0, 1\} \qquad \forall x \in \Omega_{T, b}^H.$$
2. **Global Pure-Core Dichotomy for $\delta \ge 2$:** When $\delta = e_1 - e_3 \ge 2$, any point $x \in \Omega_T^H \setminus \Lambda_k$ must lie in $\Omega_{T, 1}^H$ ($\Phi_{l_1, l_2}(x) = -\bar{\zeta}_{12}$); on $\Omega_{T, 1}^H$, $\mathbf{1}_{\Lambda_k}(x) = 0$ identically, whereas on $\Omega_T^H \setminus \Omega_{T, 1}^H$, $\mathbf{1}_{\Lambda_k}(x) = 1$ identically (in fact $\Omega_T^H \setminus \Omega_{T, 1}^H = \varnothing$ whenever $e_3 \ge 3$). In particular, if $\Phi_{l_1, l_2}$ is constant on $\Omega_T^H$ (for example when $\Omega_T^H \subset Q_{12}(-\bar{\zeta}_{12})$), then $\Omega_T^H$ is **never** a mixed layer ($\Omega_T^H \subset \Lambda_k$ or $\Omega_T^H \cap \Lambda_k = \varnothing$)—holding **unconditionally without assuming $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$**.

## Proof Sketch

Apply Theorem `S3081` with $e_{\mathrm{sh}} = 0$ ($e_3 \ge 3$). If $\Omega_{T, b}^H \setminus \Lambda_k = \varnothing$, then $\Omega_{T, b}^H \subset \Lambda_k$ is already weight-pure. Otherwise there exists $x_0 \in \Omega_{T, b}^H \setminus \Lambda_k$. By Theorem `S3081`(1) and (4), for every $x \in \Omega_{T, b}^H$ we have $\sum_{j=1}^3 c_{l_j}\tau_{l_j}(x) = \tilde{c}_{l_3}^{(b)}(l_1, l_2)\tau_{l_3}(x)$. Evaluating at $x_0 \notin \Lambda_k$ gives $\tilde{c}_{l_3}^{(b)}(l_1, l_2)\tau_{l_3}(x_0) = 0$, and since $|\tau_{l_3}(x_0)| = 1$ on $A_{l_3} \supset \Omega_{T, b}^H$, we obtain $\tilde{c}_{l_3}^{(b)}(l_1, l_2) = 0$. Consequently $\sum_{j=1}^3 c_{l_j}\tau_{l_j}(x) = 0$ for every $x \in \Omega_{T, b}^H$, so $\Omega_{T, b}^H \cap \Lambda_k = \varnothing$. This upgrades `S2346` by replacing the strong hypothesis $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$ with the exact 3-piece cancellation $\tilde{c}_{l_3}^{(b)}(l_1, l_2) = 0$.

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Theorem S3083).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R14.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R14.md`): Wrong. Clause 1 proved. Clause 2 says outside-layer only at $\delta\ge2$; false: $c=(\varpi^{-6},\varpi^{-6}(1+\varpi^3-\varpi^6),\varpi^{-3})$ gives a pure in-layer point in branch 1. Route keeps that case.
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: clause 1 needs only S3750; the card stays Wrong on clause 2.
- 2026-10-30 attacks/round35-repair/W2-H-report.md: Wrong; clause 2 false by R14's pure in-layer point; S3925 keeps the branchwise dichotomy on the full-web cell $C_T^H$.
