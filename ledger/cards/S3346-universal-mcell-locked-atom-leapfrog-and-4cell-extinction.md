---
id: S3346
title: Universal m-Cell Locked-Atom Leapfrog and 4-Cell Extinction Theorem
kind: theorem
status: refereed
priority: archived
tags: [gaussian-integers, coefficient-locking, leapfrog-cascade, 4-overlap, 5-overlap, valuation-stratification]
uses: [S2400, S2240]
related: [S0023, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
referees: [attacks/round36-referee/referee-N87.md]
statement_sha: 5f1640284684239b
---

## Statement

Let $m \ge 2$ and let $T_m = \{l_1, \dots, l_m\} \in \binom{H_{\mathrm{deep}}}{m}$ be an $m$-tuple of deep indices on which a joint phase atom $Q_{T_m}(\boldsymbol{\zeta}) \subseteq A_{T_m}$ is defined by fixing the relative unit phases $u_{l_j}(x) = \zeta_j u_{l_1}(x) \pmod{\varpi^{e_j - e_{\mathrm{sh}}}}$ for $1 \le j \le m$ (with $\zeta_1 = 1$). Suppose the coefficient tuple $(c_{l_1}, \dots, c_{l_m})$ satisfies the **$m$-term coefficient lock** for $\boldsymbol{\zeta}$:
$$
\sum_{j=1}^m \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R.
$$
Then for **every** point $x \in \Omega \cap Q_{T_m}(\boldsymbol{\zeta})$:

1. **Self-Cancellation of the $m$-Tuple Contribution:** The partial deep sum over $T_m$ vanishes modulo the shallow floor:
   $$
   S_{T_m}(x) := \sum_{j=1}^m c_{l_j} u_{l_j}(x) = u_{l_1}(x) \sum_{j=1}^m \zeta_j c_{l_j} + \sum_{j=1}^m c_{l_j} (u_{l_j}(x) - \zeta_j u_{l_1}(x)) \in \varpi^{-e_{\mathrm{sh}}} R.
   $$

2. **Residual Leader-Parity Obstruction:** Consequently, the residual active deep set $T'(x) := T_{\mathrm{deep}}(x) \setminus T_m$ must independently satisfy the deep/shallow balance congruence
   $$
   \sum_{l \in T'(x)} c_l u_l(x) = - S_{\mathrm{sh}}(x) - S_{T_m}(x) \in \varpi^{-e_{\mathrm{sh}}} R.
   $$
   If $T'(x) \neq \emptyset$, let $e_{\max}(T'(x)) := \max_{l \in T'(x)} e_l \ge e_{\mathrm{sh}} + 1$. Then the top valuation tier of $T'(x)$,
   $$
   L_{\max}(T'(x)) := \{ l \in T'(x) : e_l = e_{\max}(T'(x)) \},
   $$
   must have **even** cardinality $|L_{\max}(T'(x))| \ge 2$; in particular, $|T'(x)| \neq 1$.

3. **Universal $(m+1)$-Cell Extinction and Leapfrog to $\mathrm{Ov}_{m+2}$:** Every pure $(m+1)$-cell $\Omega_{T_m \cup \{l_{m+1}\}}^\circ$ ($l_{m+1} \in H_{\mathrm{deep}} \setminus T_m$) has **strictly empty** intersection with the locked atom $Q_{T_m}(\boldsymbol{\zeta})$:
   $$
   Q_{T_m}(\boldsymbol{\zeta}) \cap \bigcup_{l_{m+1} \in H_{\mathrm{deep}} \setminus T_m} \Omega_{T_m \cup \{l_{m+1}\}}^\circ = \emptyset.
   $$
   Therefore, every point of $\Omega \cap Q_{T_m}(\boldsymbol{\zeta})$ that is not a pure $m$-cell (or covered by $U_{\le m-1}$) **leapfrogs $(m+1)$-cells completely** and lands directly in $\mathrm{Ov}_{m+2}(H_{\mathrm{deep}})$:
   $$
   \Omega \cap Q_{T_m}(\boldsymbol{\zeta}) \subseteq \Omega_{T_m}^\circ \cup U_{\le m-1} \cup \mathrm{Ov}_{m+2}(H_{\mathrm{deep}}).
   $$

4. **Specializations ($m = 2, 3, 4$):**
   - **$m = 2$ (Pair-to-$4$-Overlap Leapfrog):** On any $2$-cell quadric atom $Q_{12}(\zeta_2)$ whose coefficients satisfy $c_{l_1} + \zeta_2 c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ (which holds automatically whenever $\Omega_{\{l_1, l_2\}}^\circ \cap Q_{12}(\zeta_2) \neq \emptyset$), **no pure $3$-cell $\Omega_{\{l_1, l_2, l_3\}}^\circ$ can intersect $Q_{12}(\zeta_2)$**, and any residual point on $Q_{12}(\zeta_2) \setminus \Omega_{\{l_1, l_2\}}^\circ$ must belong to $\mathrm{Ov}_4(H_{\mathrm{deep}})$ with two tied subleaders $e_3 = e_4$.
   - **$m = 3$ (Triple-to-$5$-Overlap Leapfrog, resolving Open Problem 1 of Report 33):** On any $3$-cell phase atom $Q_{123}(\zeta_2, \zeta_3)$ whose coefficients satisfy $c_{l_1} + \zeta_2 c_{l_2} + \zeta_3 c_{l_3} \in \varpi^{-e_{\mathrm{sh}}} R$ (which holds automatically whenever $\Omega_{\{l_1, l_2, l_3\}}^\circ \cap Q_{123}(\zeta_2, \zeta_3) \neq \emptyset$), **no pure $4$-cell $\Omega_{\{l_1, l_2, l_3, l_4\}}^\circ$ can intersect $Q_{123}(\zeta_2, \zeta_3)$**, and every residual point on $Q_{123}(\zeta_2, \zeta_3) \setminus \Omega_{\{l_1, l_2, l_3\}}^\circ$ lands directly in $\mathrm{Ov}_5(H_{\mathrm{deep}})$ with at least two tied residual leaders $e_4 = e_5$.
   - **$m = 4$ ($4$-Cell-to-$6$-Overlap Leapfrog):** On any $4$-cell phase atom $Q_{1234}(\boldsymbol{\zeta})$ with $\sum_{j=1}^4 \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$, **no pure $5$-cell $\Omega_{T_4 \cup \{l_5\}}^\circ$ can intersect $Q_{1234}(\boldsymbol{\zeta})$**, and every residual point on $Q_{1234}(\boldsymbol{\zeta}) \setminus \Omega_{T_4}^\circ$ lands directly in $\mathrm{Ov}_6(H_{\mathrm{deep}})$.

## Proof Summary

On $Q_{T_m}(\boldsymbol{\zeta})$, $u_{l_j}(x) - \zeta_j u_{l_1}(x) \in \varpi^{e_j - e_{\mathrm{sh}}} R$ and $c_{l_j} \in \varpi^{-e_j} R^\times$, so $c_{l_j}(u_{l_j}(x) - \zeta_j u_{l_1}(x)) \in \varpi^{-e_{\mathrm{sh}}} R$. Together with $\sum_{j=1}^m \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$, this forces $S_{T_m}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Subtracting $S_{T_m}(x)$ from the total deep/shallow balance shows that $\sum_{l \in T'(x)} c_l u_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$. If $T'(x) \neq \emptyset$, multiplying by $\varpi^{e_{\max}(T'(x))}$ and reducing modulo $\varpi$ leaves $\sum_{l \in L_{\max}(T'(x))} 1 \equiv 0 \pmod 2$, so $|L_{\max}(T'(x))| \ge 2$ is even. Thus $|T'(x)| \neq 1$, ruling out all pure $(m+1)$-cells on $Q_{T_m}(\boldsymbol{\zeta})$ and forcing $|T_{\mathrm{deep}}(x)| \ge m + 2$.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): verdict Minor: every step checked; S2400, S2240 missing from uses; $\Omega$, $U_{\le m-1}$ undefined Status unchanged.
- 2026-10-29 `uses` extended by S2400, S2240 (referee review: cited in the proof but missing).
- 2026-10-30 attacks/round35-repair/succ-05a-report.md: invokes no clause of S3341 and not S3345; proof is S2240(1) plus S2400(1) at every depth, so `uses` becomes [S2240, S2400].
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2955 in uses with no mention in the text, likely drop.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: S3060 entry dropped; proof is elementary and never invokes S3060 or S3061.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N87.md`): Minor. All clauses follow from $\varpi$-residue parity on $T'(x)$. $\Omega$, $S_{\mathrm{sh}}$, $U_{\le m-1}$, $u_l$ are undefined; the pointer's reading (note) repairs them. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
