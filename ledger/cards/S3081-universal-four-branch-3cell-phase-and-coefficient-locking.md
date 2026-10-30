---
id: S3081
title: "Universal Four-Branch 3-Cell Phase and Coefficient Locking Law"
kind: theorem
status: refuted
priority: high
tags: [dicke-state, stabilizer-rank, 3-cells, phase-locking, coefficient-locking, four-branch-decomposition]
uses: [S0001, S0041, S0164, S2342, S2343, S2401, S2402, S2681, S2682, S2683, S3921, S3922]
related: [S0023, S0351, S0622]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Prove the universal four-branch 3-cell phase and coefficient locking law across all four branches b in {1, 2, 3, 4} for deep 3-cells with e_1 = e_2 > e_3 >= e_sh + 3."}
superseded_by: S3750
statement_sha: 7624d02cde3e400c
---

## Statement

Let $T = \{l_1, l_2, l_3\} \subset L$ be a 3-cell with non-empty pure core $\Omega_T^\circ = (A_{l_1} \cap A_{l_2} \cap A_{l_3}) \setminus \bigcup_{l \notin T} A_l \ne \varnothing$, ordered by $\varpi$-adic depth $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 3$ (with $\delta := e_1 - e_3 \ge 1$ and $e_{\mathrm{sh}} \ge 0$), where each non-Targeted layer satisfies $\mathbf{1}_{\Lambda_k}(x) \in \{0, 1\} \subset \varpi^{-e_{\mathrm{sh}}} R$. Write $c_{l_j} = \varpi^{-e_j} u_j$ with odd Gaussian units $u_j \in R^\times$.

By the Four-Branch Decomposition (`S2401`, `S2402`, `S2641`), every point $x \in \Omega_T^\circ \setminus \Lambda_k$ lies in one of the four branch loci $\Omega_{T, b}^\circ$ ($b \in \{1, 2, 3, 4\}$) determined by $(\delta, \Phi_{l_1, l_2}(x))$:
- **Branch $b = 1$ ($\delta \ge 2$, $\Phi_{l_1, l_2}(x) = -\bar{\zeta}_{12}$):** set $\zeta_1 := -\bar{\zeta}_{12}$, where $u_1 + \zeta_{12} u_2 \equiv 0 \pmod{\varpi^2}$;
- **Branch $b = 2$ ($\delta = 1$, $\Phi_{l_1, l_2}(x) = +\bar{\zeta}_{12}$):** set $\zeta_2 := +\bar{\zeta}_{12}$;
- **Branch $b = 3$ ($\delta = 1$, $\Phi_{l_1, l_2}(x) = +i\bar{\zeta}_{12}$):** set $\zeta_3 := +i\bar{\zeta}_{12}$;
- **Branch $b = 4$ ($\delta = 1$, $\Phi_{l_1, l_2}(x) = -i\bar{\zeta}_{12}$):** set $\zeta_4 := -i\bar{\zeta}_{12}$.

Whenever $\Omega_{T, b}^\circ \setminus \Lambda_k \ne \varnothing$, the following hold across the entire branch locus $\Omega_{T, b}^\circ = \{x \in \Omega_T^\circ : \Phi_{l_1, l_2}(x) = \zeta_b\}$ (including on $\Omega_{T, b}^\circ \cap \Lambda_k$):

1. **Constant Branch-Relative Third-Piece Phase:** The relative phase $\Phi_{l_1, l_3}(x) = \tau_{l_3}(x)\overline{\tau_{l_1}(x)}$ is constant on $\Omega_{T, b}^\circ$: there exists $\eta_b = \eta_b(l_1, l_2, l_3) \in \mu_4$ such that for all $x \in \Omega_{T, b}^\circ$,
   $$\tau_{l_2}(x) = \zeta_b \tau_{l_1}(x), \qquad \tau_{l_3}(x) = \eta_b \tau_{l_1}(x).$$
2. **Intrinsic Leader-Pair Phase Functional:** Under the canonical normalization $u_j \equiv 1 \pmod{\varpi^2}$ (`S2343`, so $\zeta_{12} = 1$), the unit $\eta_b \in \mu_4$ depends **only** on the leader pair $(l_1, l_2)$ and the branch index $b \in \{1, 2, 3, 4\}$ (and is independent of $l_3$):
   $$\eta_1(l_1, l_2) = (-1)^{q_{12} + \varepsilon_1 + 1} i^{s_{12} - 1}, \qquad \eta_2(l_1, l_2) = (-1)^{q_{12}} i^{s_{12} - 1},$$
   $$\eta_3(l_1, l_2) = -(-1)^{\varepsilon_1} i^{s_{12}}, \qquad \eta_4(l_1, l_2) = (-1)^{\varepsilon_1} i^{s_{12} - 1},$$
   where $u_1 - u_2 \equiv \varpi^2(1 + i)^{s_{12}} (-1)^{q_{12}} \pmod{\varpi^{4+s_{12}}}$ and $u_1 = 1 + 2\varepsilon_1 \pmod{\varpi^4}$.
3. **Exact Locked Third-Piece Coefficient:** Define the branch-locked residual coefficient
   $$\tilde{c}_{l_3}^{(b)}(l_1, l_2) := c_{l_3} + \overline{\eta_b}\big(c_{l_1} + \zeta_b c_{l_2}\big).$$
   Then $\tilde{c}_{l_3}^{(b)}(l_1, l_2) \in \varpi^{-e_{\mathrm{sh}}} R$, i.e., $v_\varpi\big(\tilde{c}_{l_3}^{(b)}(l_1, l_2)\big) \ge -e_{\mathrm{sh}}$, which Equivalently locks the residue of $c_{l_3}$ modulo $\varpi^{-e_{\mathrm{sh}}} R$:
   $$c_{l_3} \equiv -\overline{\eta_b}\big(c_{l_1} + \zeta_b c_{l_2}\big) \pmod{\varpi^{-e_{\mathrm{sh}}} R}.$$
4. **Collapsed Single-Piece Sum on $\Omega_{T, b}^\circ$:** For every $x \in \Omega_{T, b}^\circ$ (both on $\Lambda_k$ and off $\Lambda_k$),
   $$c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) + c_{l_3}\tau_{l_3}(x) = \tilde{c}_{l_3}^{(b)}(l_1, l_2)\,\tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R.$$

## Proof Sketch

On $\Omega_{T, b}^\circ$, substituting $\tau_{l_2}(x) = \zeta_b\tau_{l_1}(x)$ into the 3-piece sum gives $\tau_{l_1}(x)((c_{l_1} + \zeta_b c_{l_2}) + c_{l_3}\Phi_{l_1, l_3}(x))$. At any $x_0 \in \Omega_{T, b}^\circ \setminus \Lambda_k$, this sum equals $0$ (`S0041`), which forces both $v_\varpi(c_{l_1} + \zeta_b c_{l_2}) = -e_3$ and $\Phi_{l_1, l_3}(x_0) = -(c_{l_1} + \zeta_b c_{l_2})/c_{l_3}$ up to a higher-order unit; since $e_3 \ge e_{\mathrm{sh}} + 3 \ge 3$ and $\Phi_{l_1, l_3}(x) \in \mu_4$ is separated by $\varpi^2$ between distinct fourth roots of unity, $\Phi_{l_1, l_3}(x) = \eta_b$ is constant across $\Omega_{T, b}^\circ$ (`S2681`, `S2682`, `S2683`). Evaluating the identity at $x_0 \notin \Lambda_k$ gives $\tilde{c}_{l_3}^{(b)}(l_1, l_2)\tau_{l_3}(x_0) = 0 \in \varpi^{-e_{\mathrm{sh}}} R$ (and even if $\mathbf{1}_{\Lambda_k}(x_0) \in \varpi^{-e_{\mathrm{sh}}} R$ in a shifted frame, $\tilde{c}_{l_3}^{(b)}(l_1, l_2) \in \varpi^{-e_{\mathrm{sh}}} R$), and substituting $\tau_{l_1}(x) = \overline{\eta_b}\tau_{l_3}(x)$ yields (4) identically across all of $\Omega_{T, b}^\circ$.

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Theorem S3081).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R14.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R14.md`): Wrong. Clause 2: $u=(1,-1+2i,1)$ has $\eta_3=+1$, card says $-i$; branch table misses $\delta=2$, $\Phi=+1$. Clauses 1, 3, 4 hold; route Thm 2.1 is the correct form. |
- 2026-10-30 attacks/round35-repair/W2-H-report.md: Wrong; clauses 1, 3, 4 are S3750; false table replaced by S3923 under $\varpi^3$ normalization; S3080 mapped to S3921, S3922.
- 2026-10-30 attacks/round35-repair/W2-L-report.md: the branch list is S2401, so S2641 leaves `uses`.
