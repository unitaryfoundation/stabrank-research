---
id: S2484
aliases: [S2484]
kind: theorem
title: Affine-hull codimension-1 puncture elimination and multiplicity-Kraft sum rule
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S2100, S2480, S2483]
assumes: []
concludes: []
related: [S2108, S2165, S2220, S2240, S2481, S2485, S2486, S3800, S3802, S3803, S3804]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: []
superseded_by: S3801
tags: [cells, affine-hull, codimension-1, kraft-sum-rule, multiplicity, S2108, round31]
statement_sha: 46ad85b09a56252d
---

## Statement

Let $B = \{s_l = \tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ be a finite family of unit-entry stabilizer states, and let $T \subseteq [M]$ be a realised cell ($\Omega_T = A_T \setminus \bigcup_{l \notin T} B_l \ne \emptyset$, $B_l = A_T \cap A_l$). Let $F_* := \mathrm{aff}_{\mathbb{F}_2}(\Omega_T) \subseteq A_T$ be the $\mathbb{F}_2$-affine hull of $\Omega_T$.
1. **(Affine-Hull Codimension-1 Puncture Elimination):** We have $\Omega_T \subseteq F_* \subseteq A_T$, $\Omega_T = F_* \setminus \bigcup_{l \notin T} (B_l \cap F_*)$, $\mathrm{rank}_K(N_T|_{F_*}) = \mathrm{rank}_K(N_T|_{\Omega_T}) = \rho_T$, and for every $l \notin T$ with $B_l \cap F_* \ne \emptyset$:
   $$c^*_l := \mathrm{codim}_{F_*}(B_l \cap F_*) \ge 2 \qquad \Big(\text{i.e., } |B_l \cap F_*| \le \frac{1}{4}|F_*|\Big).$$
   In particular, if $\Omega_T = A_T \setminus B_1$ has a single puncture $B_1$ of codimension $1$ in $A_T$, then $\Omega_T = F_* = A_T \setminus B_1$ is an unpunctured affine flat of dimension $\dim A_T - 1$.
2. **(Exact Multiplicity-Kraft Identity and $M$-Free Low-Codimension Cap):** For every affine subflat $F \subseteq A_T$ with $F \cap \Omega_T \ne \emptyset$ (in particular, for $F = A_T$ and for $F = F_*$),
   $$\sum_{l \notin T : B_l \cap F \ne \emptyset} 2^{-\mathrm{codim}_F(B_l \cap F)} = \frac{1}{|F|} \sum_{x \in F \setminus \Omega_T} \big(|T(x)| - |T|\big).$$
   If $\max_{x \in F} |T(x)| \le \mu$ (which holds for all $F \subseteq A_T$ whenever $B$ has multiplicity $\mu$ or $A_T \cap H_\mu(B) = \emptyset$), then independently of $M$ and $n$:
   $$\sum_{l \notin T : B_l \cap F \ne \emptyset} 2^{-\mathrm{codim}_F(B_l \cap F)} \le (\mu - |T|)\Big(1 - \frac{|F \cap \Omega_T|}{|F|}\Big) < \mu - |T|,$$
   and for every codimension cutoff $c_* \ge 1$, the number of punctures of codimension $\le c_*$ in $F$ satisfies $k_{\mathrm{low}}(F, c_*) := \#\{l \notin T : 1 \le \mathrm{codim}_F(B_l \cap F) \le c_*\} < (\mu - |T|) 2^{c_*}$.
3. **(Pairwise Disjointness of Punctures at $|T| = \mu - 1$):** If $|T| = \mu - 1$ and $\max_{x \in A_T} |T(x)| \le \mu$, then the non-empty punctures $\{B_l : l \notin T, B_l \ne \emptyset\}$ are pairwise disjoint in $A_T$ ($B_{l_1} \cap B_{l_2} = \emptyset$ for all $l_1 \ne l_2 \notin T$), every pair satisfies $\mathrm{dir}(B_{l_1}) + \mathrm{dir}(B_{l_2}) \subsetneq \mathrm{dir}(A_T)$, and on $F_* = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T)$:
   $$\sum_{l \notin T : B_l \cap F_* \ne \emptyset} 2^{-c^*_l} = 1 - \frac{|\Omega_T|}{|F_*|} < 1 \qquad \text{with } c^*_l \ge 2 \text{ for all } l \notin T$$
   (so $F_*$ contains zero codimension-1 punctures and at most $3$ codimension-2 punctures).

## Description

Proves two fundamental structural properties of punctured cells over $\mathbb{F}_2$:
1. Because the complement of an affine hyperplane in an $\mathbb{F}_2$-affine flat is the parallel affine hyperplane, any puncture of codimension $1$ in $F_* = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T)$ would force $\Omega_T$ into the complementary hyperplane, contradicting the definition of the affine hull $F_*$. Thus replacing $A_T$ by $F_* = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T)$ preserves 100% of $\Omega_T$ while automatically eliminating all codimension-1 punctures ($c^*_l \ge 2$ for all $l \notin T$).
2. Double-counting $|T(x)| - |T| = \sum_{l \notin T} \mathbf{1}_{B_l}(x)$ over any slice $F \subseteq A_T$ bounds the total Kraft sum $\sum 2^{-\mathrm{codim}_F(B_l \cap F)}$ strictly by $\mu - |T|$, completely independent of the total basis size $M$ and ambient dimension $n$. At the frontier cell size $|T| = \mu - 1$, all punctures are pairwise disjoint and satisfy $\sum 2^{-c^*_l} < 1$ with $c^*_l \ge 2$.

## Evidence

- Proved in `attacks/round31-argon/10-punctured-cell-l2-kraft.md` Section 4.1 (Theorem 4.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R03.md`, under this card.

## History

- 2026-10-22: Created in Round 31 (Branch `argon`) by Agent 10.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R03.md`): Wrong. Rank clause false: $\tau_1=1$, $\tau_2=(-1)^{x_1x_2}$ on a plane punctured at $11$ have rank $1$ on $\Omega_T$, $2$ on $F_*$. Also $<\mu-|T|$ fails at $|T|=\mu$. Other clauses proved. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: rank clause false when $\rho_T<|T|$, unused, no successor; strict bounds need $|T|<\mu$; other clauses are true, one card each: S3801, S3800, S3802, S3803, S3804.
