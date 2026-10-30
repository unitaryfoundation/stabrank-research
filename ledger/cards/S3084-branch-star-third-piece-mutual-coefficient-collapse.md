---
id: S3084
title: "Branch-Star Third-Piece Mutual Coefficient Collapse"
kind: proposition
status: refuted
priority: high
tags: [dicke-state, stabilizer-rank, 3-cells, branch-star, coefficient-collapse, component-collapse]
uses: [S0001, S0041, S0164, S2401, S2402, S2643, S2681, S2682, S2683, S3750, S3923]
related: [S0023, S0351, S0622]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Prove that all third pieces l_3 in the same branch star S_b(l_1, l_2) of a leader pair (l_1, l_2) are mutually coefficient-locked modulo varpi^{-e_sh} R."}
superseded_by: S3926
statement_sha: 8c994c686a87ac0e
---

## Statement

Fix a leader pair $(l_1, l_2)$ at common depth $e_1 = e_2$ and a branch index $b \in \{1, 2, 3, 4\}$. Define the **branch-$b$ third-piece star** of $(l_1, l_2)$ at cutoff $e_{\mathrm{sh}}$ to be
$$\mathcal{S}_b(l_1, l_2) := \left\{ l_3 \in L \setminus \{l_1, l_2\} : e_{l_3} \ge e_{\mathrm{sh}} + 3 \text{ and } \Omega_{\{l_1, l_2, l_3\}, b}^\circ \setminus \Lambda_k \ne \varnothing \right\}.$$
Then for any two third pieces $l_3, l'_3 \in \mathcal{S}_b(l_1, l_2)$ (even if their depths $e_{l_3}, e_{l'_3}$ appear a priori distinct before locking, or their supports $A_{l_3}, A_{l'_3}$ are disjoint), their coefficients satisfy:

1. **Equal Depth:** $e_{l_3} = e_{l'_3} = -v_\varpi(c_{l_1} + \zeta_b c_{l_2})$.
2. **Mutual Coefficient Congruence Modulo $\varpi^{-e_{\mathrm{sh}}} R$:**
   $$c_{l_3} - c_{l'_3} = \tilde{c}_{l_3}^{(b)}(l_1, l_2) - \tilde{c}_{l'_3}^{(b)}(l_1, l_2) \in \varpi^{-e_{\mathrm{sh}}} R.$$
3. **2-Cell Type Collapsibility Inside $\mathcal{S}_b(l_1, l_2)$:** Under any root shift $d_{l_0}$ applied to a single pivot piece $l_0 \in \mathcal{S}_b(l_1, l_2)$ (namely $d_{l_0} := -\overline{\eta_b(l_1, l_2)}(d_{l_1} + \zeta_b d_{l_2})$), assigning the identical shift $d_{l_3} := d_{l_0}$ to every $l_3 \in \mathcal{S}_b(l_1, l_2)$ simultaneously collapses the shifted coefficients of the entire star $\mathcal{S}_b(l_1, l_2)$ into $\varpi^{-e_{\mathrm{sh}}} R$.

## Proof Sketch

By Theorem `S3081`(2), the phase unit $\eta_b(l_1, l_2) \in \mu_4$ is an intrinsic function of $(l_1, l_2, b)$ alone, independent of which third piece $l_3 \in \mathcal{S}_b(l_1, l_2)$ is chosen. Applying Theorem `S3081`(3) to $l_3$ and $l'_3 \in \mathcal{S}_b(l_1, l_2)$ gives $c_{l_3} = -\overline{\eta_b(l_1, l_2)}(c_{l_1} + \zeta_b c_{l_2}) + \tilde{c}_{l_3}^{(b)}$ and $c_{l'_3} = -\overline{\eta_b(l_1, l_2)}(c_{l_1} + \zeta_b c_{l_2}) + \tilde{c}_{l'_3}^{(b)}$ with both residuals in $\varpi^{-e_{\mathrm{sh}}} R$. Subtracting cancels $-\overline{\eta_b(l_1, l_2)}(c_{l_1} + \zeta_b c_{l_2})$ identically, yielding $c_{l_3} - c_{l'_3} \in \varpi^{-e_{\mathrm{sh}}} R$.

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Corollary S3084).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R14.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R14.md`): Wrong. Clause 3 "any root shift" false at $d_{l_1}=d_{l_2}=0$; clause 2 false with no $\varpi^3$-normalization ($c'_3=-c_3$). Clause 1 true; route Thm 5.1(1) correct when normalized. |
- 2026-10-30 attacks/round35-repair/W2-H-report.md: Wrong; clause 1, and clause 2 with all pieces normalized, are S3926; clause 3 false, its true form is S3085(1).
