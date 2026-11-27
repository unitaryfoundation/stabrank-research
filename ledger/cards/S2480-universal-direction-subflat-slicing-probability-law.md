---
id: S2480
aliases: [S2480]
kind: lemma
title: Universal direction subflat-slicing probability law and Kraft subcritical threshold
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S2100]
assumes: []
concludes: []
related: [S2108, S2165, S2220, S2240, S2481, S2483, S2484]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: [attacks/round35-repair/referee-R03.md]
superseded_by:
tags: [cells, punctured-flat, kraft-inequality, subflat-slicing, round31]
statement_sha: 6c8fda570e5ff61f
---

## Statement

Let $A_T \cong \mathbb{F}_2^d$ be a $d$-dimensional affine flat over $\mathbb{F}_2$ ($d \ge 1$) with direction subspace $V_T = \mathrm{dir}(A_T)$, let $B_1, \dots, B_m \subsetneq A_T$ be proper affine subflats of codimensions $c_l = \mathrm{codim}_{A_T}(B_l) = d - \dim B_l \ge 1$ ($l \in [m]$), and let $\Omega_T = A_T \setminus \bigcup_{l=1}^m B_l$. Fix any integer working dimension $1 \le d_0 \le d$ and any $d_0$-dimensional linear subspace $U \le V_T$. Then:
1. **(Exact Single-Puncture Hitting Probability for Arbitrary $U$):** For each $l \in [m]$, let $s_l(U) = \dim(U \cap \mathrm{dir}(B_l)) \ge 0$. For $x_0 \in A_T$, the intersection $(x_0 + U) \cap B_l$ is either empty or an affine flat of dimension $s_l(U)$ (in particular, it has size at most $1$ whenever $U \cap \mathrm{dir}(B_l) = \{0\}$). Over a uniformly random $x_0 \in A_T$, the exact probability that $(x_0 + U) \cap B_l \ne \emptyset$ is
   $$\Pr_{x_0 \in A_T}\big[(x_0 + U) \cap B_l \ne \emptyset\big] = \min\Big(1,\, 2^{d_0 - c_l - s_l(U)}\Big) \le 2^{d_0 - c_l - s_l(U)} \le 2^{d_0 - c_l}.$$
2. **(Union Bound and Kraft Subcritical Existence):** For every $d_0$-dimensional linear subspace $U \le V_T$,
   $$\Pr_{x_0 \in A_T}\left[(x_0 + U) \cap \bigcup_{l=1}^m B_l \ne \emptyset\right] \le 2^{d_0} \sum_{l=1}^m 2^{-c_l - s_l(U)} \le 2^{d_0} \sum_{l=1}^m 2^{-c_l}.$$
   Consequently, whenever $\sum_{l=1}^m 2^{-c_l} < 2^{-d_0}$ (in particular, whenever $c_l \ge d_0 + \lceil\log_2 m\rceil + 1$ for all $l \in [m]$), every $d_0$-dimensional linear subspace $U \le V_T$ admits at least $2^{d - d_0}(1 - 2^{d_0}\sum_{l=1}^m 2^{-c_l}) \ge 1$ unpunctured $d_0$-dimensional affine translates $W = x_0 + U \subseteq \Omega_T$.
3. **(Few-Puncture Expectation Bound):** For every $d_0$-dimensional subspace $U \le V_T$ and any integer $K \ge 1$, if $2^{d_0}\sum_{l=1}^m 2^{-c_l} < K$, then there exists an affine translate $W = x_0 + U \subseteq A_T$ that intersects at most $K - 1$ of the subflats $B_1, \dots, B_m$ and contains at most $K - 1$ puncture points $|W \setminus \Omega_T| \le K - 1$.

## Description

Establishes the exact coset-avoidance probability law for slicing an unpunctured $d_0$-dimensional affine subflat $W = x_0 + U \subseteq \Omega_T$ out of a punctured flat $\Omega_T = A_T \setminus \bigcup_{l=1}^m B_l$. Crucially, the upper bound $\Pr_{x_0}[(x_0 + U) \cap B_l \ne \emptyset] \le 2^{d_0 - c_l}$ holds for *every* $d_0$-dimensional subspace $U \le \mathrm{dir}(A_T)$ without requiring $U$ to be in general position relative to $\mathrm{dir}(B_l)$: if $s_l(U) = \dim(U \cap \mathrm{dir}(B_l)) \ge 1$, the points of $B_l$ clump into $2^{s_l(U)}$-point cosets inside fewer cosets of $U$, reducing the hitting probability by $2^{-s_l(U)}$. This allows $U$ to be chosen first to separate the stabilizer phases on $A_T$, after which a random translate $x_0 + U$ avoids all punctures whenever $\sum_{l=1}^m 2^{-c_l} < 2^{-d_0}$.

## Evidence

- Proved in `attacks/round31-argon/10-punctured-cell-l2-kraft.md` Section 1.1 (Lemma 1.1).
- Verified computationally across $180$ random subspace/subflat configurations in `scripts/r31_10_kraft_slicing_verify.py`.

## History

- 2026-10-22: Created in Round 31 (Branch `argon`) by Agent 10.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R03.md`): Minor. Clauses 1-2 correct. Route gets clause 3 for one variable at a time; sealed text wants one $W$ for both. Repair: $X(W)=\sum_l|W\cap B_l|$ dominates both and has mean $<K$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
