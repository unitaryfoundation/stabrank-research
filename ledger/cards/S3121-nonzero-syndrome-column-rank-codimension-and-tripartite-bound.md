---
id: S3121
aliases: [S3121]
kind: theorem
title: "Non-zero syndrome column-rank codimension law and tripartite outside-layer coverage bounds on sunflower subflats"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
agent: 42
uses: [S0001, S2240, S2822, S2841, S2842, S3120]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2108, S2149]
proofs: [attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-21]
referees: []
tags: [Dicke, sunflower-subflat, syndrome-rank, codimension-2-law, tripartite-bound, round31]
superseded_by: S3951
statement_sha: 9f4b5d68bfecd942
---

## Statement

In the setting of `S3120`, let $A_{l'} = \{y \in \mathbb{F}_2^n : M_{l'} y = b_{l'}\}$ ($l' \in [M] \setminus T$, $M_{l'} \in \mathbb{F}_2^{c_{l'} \times n}$) be any external affine flat. Define $w_i := M_{l'} v_i$ ($1 \le i \le p$), $w_0 := M_{l'} v_0 + b_{l'}$, and the petal syndrome vectors $u_i := w_i + w_0 = M_{l'} x_i + b_{l'} \in \mathbb{F}_2^{c_{l'}}$ ($1 \le i \le p$). Let $U_{l'} := \mathrm{span}_{\mathbb{F}_2}(u_1, \dots, u_p)$ have dimension $\rho_{l'} := \mathrm{rank}_{\mathbb{F}_2}(u_1, \dots, u_p) \ge 1$, and let $\Delta U_{l'} := \mathrm{span}_{\mathbb{F}_2}\{u_i + u_1 : 2 \le i \le p\} \subseteq U_{l'}$.
1. **(Non-Zero Column Law and Homogeneous Syndrome Equation on $\mathrm{Odd}(\mathbb{F}_2^p)$):** Because $x_i \in \Omega_T^\circ \implies x_i \notin A_{l'}$, every syndrome vector $u_i$ is non-zero ($u_i \ne 0$ for all $1 \le i \le p$), and the pullback puncture $W_{l'} = \iota^{-1}(F_p \cap A_{l'})$ satisfies
   $$W_{l'} = \left\{c \in \mathrm{Odd}(\mathbb{F}_2^p) : \sum_{i=1}^p c_i u_i = 0\right\}.$$
2. **(Rank-1 Total Emptiness and Exact Column-Rank Codimension Identity):** If $\rho_{l'} = 1$, then $u_1 = \dots = u_p = u \ne 0$, so $\sum_{i=1}^p c_i u_i = u \ne 0$ on $\mathrm{Odd}(\mathbb{F}_2^p)$ and $F_p \cap A_{l'} = \emptyset$. In general, $F_p \cap A_{l'} \ne \emptyset \iff u_1 \in \Delta U_{l'} \iff \dim \Delta U_{l'} = \rho_{l'} \ge 2$, and whenever $F_p \cap A_{l'} \ne \emptyset$, its codimension in $F_p$ is identically equal to $\rho_{l'}$:
   $$\mathrm{codim}_{F_p}(F_p \cap A_{l'}) = \mathrm{codim}_{\mathrm{Odd}(\mathbb{F}_2^p)}(W_{l'}) = \rho_{l'} = \mathrm{rank}_{\mathbb{F}_2}(u_1, \dots, u_p) \ge 2, \qquad \big|F_p \cap A_{l'}\big| = 2^{p - 1 - \rho_{l'}} \le \min\!\big(2^{p-3},\; 2^{\dim A_{l'}}\big).$$
3. **(Unique-Pair Outside-Subflat Cap and Weight-3 Tripartite Coverage Bound):** For every external flat $A_{l'}$ ($l' \notin T$):
   - For $p \ge 4$, $A_{l'} \cap F_p$ can contain **at most one** of the $\binom{p}{2}$ codimension-2 outside subflats $F_p^{\{i_1, i_2\}}$ ($1 \le i_1 < i_2 \le p$);
   - On the weight-3 shell $Y_3(F_p) := \{x_{i_1} + x_{i_2} + x_{i_3} : 1 \le i_1 < i_2 < i_3 \le p\} = \iota(\Lambda_3(\mathbb{F}_2^p)) \subseteq F_p \cap \Lambda_{3k - 2r}$ ($|Y_3(F_p)| = \binom{p}{3}$), $x_{i_1} + x_{i_2} + x_{i_3} \in A_{l'} \iff u_{i_1} + u_{i_2} + u_{i_3} = 0$, which requires $u_{i_1}, u_{i_2}, u_{i_3}$ to be three distinct non-zero vectors spanning a plane $\mathbb{F}_2^2$, forcing
     $$\big|A_{l'} \cap Y_3(F_p)\big| \le \max_{\substack{a + b + c = p \\ a, b, c \in \mathbb{Z}_{\ge 0}}} a b c \le \left(\frac{p}{3}\right)^3 < \binom{p}{3}.$$

## Description

Characterizes the exact algebraic intersection of any external flat $A_{l'}$ ($l' \notin T$) with a $p$-sunflower subflat $F_p \cong \mathrm{Odd}(\mathbb{F}_2^p)$ in terms of the non-zero petal syndrome vectors $u_i = M_{l'} x_i + b_{l'} \ne 0$. Proves that $F_p \cap A_{l'} \ne \emptyset$ iff $u_1 \in \mathrm{span}\{u_i + u_1\}$ of rank $\rho_{l'} = \mathrm{rank}(u_1, \dots, u_p) \ge 2$, in which case $\mathrm{codim}_{F_p}(F_p \cap A_{l'}) = \rho_{l'} \ge 2$ identically, at most one outside subflat $F_p^{\{i_1, i_2\}}$ can be covered ($p \ge 4$), and at most $\max_{a+b+c=p} abc \le (p/3)^3$ of the $\binom{p}{3}$ weight-3 points can lie in $A_{l'}$.

## Evidence

Proved in `attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md` Section 2 (Theorem 2.1) and verified in `scripts/r31_42_sunflower_collapse_check.py`.

## History

- 2026-10-22: Created in Round 31 Wave 3 (branch `argon`) by Agent 42.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R16.md`): Overclaimed. $u_i\ne0$ fails for shallow $l'$ on the deep branch; strict $<\binom p3$ fails at $p=3$. $C_T^H$ branch true; route's tripartite proof unjustified, repaired here. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: not in route 42; $\rho_{l'}\ge2$ comes from S2842.
- 2026-10-30 attacks/round35-repair/W2-I-report.md: law restated for any flat missing the petals; tripartite proof replaced; $p \ge 4$ for strictness; successors S3951, S3952.
