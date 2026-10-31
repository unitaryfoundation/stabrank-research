---
id: S2488
aliases: [S2488]
kind: theorem
title: Pattern-complete and Kraft-slicable cells reduce L2 bound S2108 to single-flat law S2107
status: stated
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S0710, S2100, S2101, S2160, S2480, S2481, S3805, S3807]
assumes: []
concludes: []
related: [S1908, S2107, S2108, S2109, S2260, S2485, S4241, S4244, S4420]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: []
superseded_by:
tags: [cells, reduction, pattern-complete, kraft-slicing, single-flat, S2107, S2108, S1908, round31]
statement_sha: b9196c6d31513815
---

## Statement

Let $B = \{s_l = \tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ be a stabilizer basis of $V \subseteq \mathbb{Q}(i)^{2^n}$ of multiplicity $\mu \ge 1$. For each realised cell $T \in \mathcal{I}(B)$, let $F_* = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T) \subseteq A_T$ be the affine hull of $\Omega_T$, and let $K_0(F_*) \le \mathrm{dir}(F_*)$ be the joint translation radical of $\{\tau_j|_{F_*}\}_{j \in T}$ (`S2160`), of quotient dimension $d_{\mathrm{pat}}(T) := \dim F_* - \dim K_0(F_*)$.
1. **(Kraft Pattern-Completeness Criterion on $F_*$):** Any affine translate $W = x_0 + U \subseteq F_*$ whose direction subspace $U \le \mathrm{dir}(F_*)$ projects surjectively onto $\mathrm{dir}(F_*) / K_0(F_*)$ ($\dim U = d_{\mathrm{pat}}(T)$) satisfies $\mathcal{P}(W) = \mathcal{P}(F_*)$. If $F \subseteq F_*$ is a point-anchored coset avoiding $S_{\mathrm{low}}$ (`S2483`) with $\mathrm{dir}(F) + K_0(F_*) = \mathrm{dir}(F_*)$ and $\sum_{l \in S_{\mathrm{high}}} 2^{-c^*_l(F)} < 2^{-d_{\mathrm{pat}}(T)}$, then $\Omega_T$ contains an unpunctured $d_{\mathrm{pat}}(T)$-dimensional affine flat $W \subseteq \Omega_T$ with $\mathcal{P}(W) = \mathcal{P}(F_*)$, so $\mathcal{P}(\Omega_T) = \mathcal{P}(F_*)$.
2. **(Zero-Overhead Reduction to Single-Flat Law `S2107`):** Whenever a realised non-flat cell $T$ satisfies $\mathcal{P}(\Omega_T) = \mathcal{P}(A_T)$ (or $\mathcal{P}(\Omega_T) = \mathcal{P}(F_*)$ on the affine-hull cell closure where $A_T$ is replaced by $F_* = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T)$), every $t \in L_V$ has $g_T = \sum_{j \in T} c_j \tau_j \mathbf{1}_{F_*} \in L_{V_{F_*}}$ globally integral on the unpunctured flat $F_*$, so the single-flat law `S2107` on $V_{F_*}$ gives $\varpi^{2\lceil\log_2 \rho_T\rceil} g_T \in L_S(V_{F_*})$ with zero puncture overhead.
3. **(Combined Global Consequence):** If `S2107` holds, then for every stabilizer basis $B$ of multiplicity $\mu$ in which every realised non-flat cell $T$ with $|T| \ge 6$ ($\mu_4$ phases) or $|T| \ge 7$ (real phases) satisfies either the Kraft isotropic slicing hypothesis of `S2481`(2)–(3) or the pattern-completeness hypothesis of (1)–(2), we have
   $$r(V, V^{\mathrm{cell}}) \le 2\lceil\log_2 \mu\rceil.$$

## Description

Shows that whenever a non-flat cell $\Omega_T$ contains an unpunctured $d_{\mathrm{pat}}(T)$-dimensional section $W \subseteq \Omega_T$ of the pattern quotient $F_* / K_0(F_*)$ (which holds automatically by `S2480` and `S2483` whenever the high-codimension punctures satisfy $\sum_{l \in S_{\mathrm{high}}} 2^{-c^*_l(F)} < 2^{-d_{\mathrm{pat}}(T)}$), every phase tuple occurring on $F_*$ already occurs on $W \subseteq \Omega_T$, forcing the cell sum $g_T$ to be globally integral on the unpunctured flat $F_*$ and reducing the cell directly to the single-flat law `S2107` (`L1`) with zero puncture overhead.

## Evidence

- Proved in `attacks/round31-argon/10-punctured-cell-l2-kraft.md` Section 5.3 (Theorem 5.3).

## History

- 2026-10-22: Created in Round 31 (Branch `argon`) by Agent 10.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: uses only the definition of $F_*$, no codimension or rank fact; point-anchored coset and slicing inside $F_*$ come from S3805, S3807.
- 2026-10-31 Clause (3) lacks a bound on non-flat $|T|=5$ cells at $\mu\in\{6,7,8\}$: S2161 covers flat cells only. Clauses (1), (2) stand; attacks/round36-referee/Y8-report.md.
- 2026-10-31 Clauses 1, 2 proved and clause 3 narrowed in S4420; open: $|T|=5$ at $\mu\in\{6,7,8\}$, hull-only cells, even branch of S2481(3); see attacks/round38-prove/P11-report.md.
