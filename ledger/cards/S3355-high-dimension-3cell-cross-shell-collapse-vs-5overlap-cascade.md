---
id: S3355
title: High-Dimension 3-Cell Cross-Shell Collapse vs 5-Overlap Cascade
kind: theorem
status: refuted
referees: []
priority: high
tags: [gaussian-integers, symplectic-geometry, 3-overlap, 4-overlap, 5-overlap, leapfrog-cascade]
uses: [S2680, S2683, S2860, S2941, S3346, S3353, S3681, S3683, S3840, S3904, S3905]
related: [S0023, S0045, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 72a9b7427c005977
---

## Statement

Let $T_3 = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ be a high-dimension $3$-tuple with $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$ and $\mathrm{codim}_{A_{12}}(A_{123}) = 1$, where $\beta_{12}$ has symplectic rank $2r_{12} \ge 2$ on $L_{12} \subseteq A_{12}$. By Theorem `S3342` ($m = 3$), on $\Omega_{T_3}^\circ$ the active points lie inside the single quadric/parity slice
$$
Q_{T_3}^{\mathrm{act}} = \begin{cases}
\{x \in A_{123} : \ell_{12}(x) = 1,\ \beta_{12}(x) \oplus \ell_{13}(x) = 0\} & \text{if } e_3 = e_1 - 1, \\
\{x \in A_{123} : \ell_{12}(x) = 0,\ \beta_{12}(x) = \mathbf{1}_{e_3 \le e_1 - 3}\} & \text{if } e_3 \le e_1 - 2.
\end{cases}
$$
Then $T_3$ obeys the following exact dichotomy:

1. **Un-Locked Coefficients ($c_{l_1} + \zeta_2 c_{l_2} + \zeta_3 c_{l_3} \notin \varpi^{-e_{\mathrm{sh}}} R$ on $Q_{T_3}^{\mathrm{act}}$): Phantom $3$-Cell.**
   The pure $3$-cell $\Omega_{T_3}^\circ$ is **strictly empty** ($\Omega_{T_3}^\circ = \emptyset$), requiring **zero** $1$-flats, and $100\%$ of $\Omega \cap A_{123}$ is pushed into $U_{\le 2} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$.

2. **Locked Coefficients ($c_{l_1} + \zeta_2 c_{l_2} + \zeta_3 c_{l_3} \in \varpi^{-e_{\mathrm{sh}}} R$ on $Q_{T_3}^{\mathrm{act}}$): Zero-Crosstalk Pairwise Collapse + Leapfrog to $\mathrm{Ov}_5$ on $Q_{T_3}^{\mathrm{act}}$, and Forced $\mathrm{Ov}_5$ Cascade on $A_{123} \setminus Q_{T_3}^{\mathrm{act}}$.**
   - **On the active slice $Q_{T_3}^{\mathrm{act}}$:** By Theorem `S3346`(4) ($m = 3$), **every pure $4$-cell $\Omega_{\{l_1, l_2, l_3, l_4\}}^\circ$ is $100\%$ extinct on $Q_{T_3}^{\mathrm{act}}$**, and every point of $(\Omega \cap Q_{T_3}^{\mathrm{act}}) \setminus \Omega_{T_3}^\circ$ leapfrogs directly into $\mathrm{Ov}_5(H_{\mathrm{deep}})$. Moreover, by Theorem `S3351`(3) ($m = 3$), the deep sum $\sum_{j=1}^3 c_{l_j} u_{l_j}(x)$ on $Q_{T_3}^{\mathrm{act}}$ is absorbed modulo $\varpi^{-e_{\mathrm{sh}}} R$ by the pairwise $2$-cell slices $B_{l_1 l_2}(\zeta_2)$ and $B_{l_1 l_3}(\zeta_3)$ without needing any $3$-way flat on $A_{123}$!
   - **On the forbidden slice $A_{123} \setminus Q_{T_3}^{\mathrm{act}}$:** Every point $x \in \Omega \cap (A_{123} \setminus Q_{T_3}^{\mathrm{act}})$ lies outside $\Omega_{T_3}^\circ$ and therefore belongs to $U_{\le 2} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$. Furthermore, for any fourth flat $A_{l_4}$ intersecting $A_{123}$ with $\mathrm{codim}_{A_{12}}(A_{1234}) < r_{12}$, Theorem `S3353` (Regime I) forces at least $\frac{1}{4}|A_{1234}|$ directly into $U_{\le 3} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$!

## Proof Summary

By `S3345` applied to $m=3$, $\Omega_{T_3}^\circ \neq \emptyset$ requires $c_{l_1} + \zeta_2 c_{l_2} + \zeta_3 c_{l_3} \in \varpi^{-e_{\mathrm{sh}}} R$ on $Q_{T_3}^{\mathrm{act}}$; if this fails, $\Omega_{T_3}^\circ = \emptyset$, proving (1). When the 3-term lock holds, `S3346`(4) ($m=3$) guarantees $\Omega_{\{l_1, l_2, l_3, l_4\}}^\circ \cap Q_{T_3}^{\mathrm{act}} = \emptyset$ for every $l_4$, so all residual points on $Q_{T_3}^{\mathrm{act}}$ leapfrog to $\mathrm{Ov}_5(H_{\mathrm{deep}})$, while `S3351`(3) absorbs the 3-term sum via the pairwise flats $B_{l_1 l_2}(\zeta_2)$ and $B_{l_1 l_3}(\zeta_3)$ with zero 3-way flat cost. On the complement $A_{123} \setminus Q_{T_3}^{\mathrm{act}}$, any 4-way intersection $A_{1234}$ with $\mathrm{codim}_{A_{12}}(A_{1234}) < r_{12}$ falls into Regime I of `S3353`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05a-report.md`, under this card.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): verdict Overclaimed: absorption rests on S3351; codim-1 hypothesis never used
- 2026-10-30 attacks/round35-repair/succ-05a-report.md: preamble and forbidden-slice bullet false at $e_1=e_{\mathrm{sh}}+2$: S3689 $m=3$ has codimension 1, $\Omega^\circ$ fills $A_{123}$ and leaves $Q^{\mathrm{act}}$ on $\{q=1\}$.
- 2026-10-30 attacks/round35-repair/succ-05b-report.md: clause 2 absorption with no 3-way flat is S3351(3), false; the use of S3343 through S3353 Regime I cites S3683 at $m=4$ directly.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: S3064 re-pointed to S3904, S3905; S3065 entry dropped, nothing new survives.
