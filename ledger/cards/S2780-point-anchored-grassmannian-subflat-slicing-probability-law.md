---
id: S2780
aliases: [S2780]
kind: lemma
title: Point-anchored Grassmannian subflat-slicing probability law and strict Kraft threshold
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: []
assumes: []
concludes: []
related: [S2108, S2149, S2481, S2484, S2545, S2781, S2782]
proofs: [attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N10.md]
superseded_by:
tags: [cells, punctured-flat, grassmannian, point-anchored, kraft-inequality, subflat-slicing, round31]
statement_sha: f82ad705e06b0beb
---

## Statement

Let $A \cong \mathbb{F}_2^d$ be a $d$-dimensional affine flat over $\mathbb{F}_2$ ($d \ge 2$) with direction subspace $V = \mathrm{dir}(A) \cong \mathbb{F}_2^d$, and fix any anchor point $x_0 \in A$. Let $B_1, \dots, B_m \subseteq A \setminus \{x_0\}$ be affine subflats of $A$ not containing $x_0$, of codimensions $c_l = \mathrm{codim}_A(B_l) = d - \dim B_l \ge 1$ ($l \in [m]$), and let $B := \bigcup_{l=1}^m B_l \subseteq A \setminus \{x_0\}$ and $\Omega := A \setminus B$. Fix any integer working dimension $1 \le d_0 < d$, and let $U \in \mathrm{Gr}(d_0, V)$ be a uniformly random $d_0$-dimensional linear subspace of $V$. Set $W := x_0 + U \subseteq A$. Then:
1. **(Deterministic Anchor Containment and Exact Linear-Span Intersection Formula):** For every $U \in \mathrm{Gr}(d_0, V)$, $x_0 \in W = x_0 + U$. Shifting the origin to $x_0 = 0$, each puncture $B_l = v_l + W_l$ ($W_l = \mathrm{dir}(B_l) \le V$, $\dim W_l = d - c_l$, $v_l \in V \setminus W_l$) spans $\widetilde{W}_l := W_l \oplus \mathbb{F}_2 v_l \le V$ of dimension $d - c_l + 1$, and $(x_0 + U) \cap B_l = (U \cap \widetilde{W}_l) \setminus (U \cap W_l)$ is non-empty if and only if $\dim(U \cap \widetilde{W}_l) = \dim(U \cap W_l) + 1$, in which case it is an affine flat of dimension $s_l(U) := \dim(U \cap W_l)$ and cardinality $2^{s_l(U)}$.
2. **(Exact First-Moment Identity and Strict Single-Puncture Kraft Bound):** For every $l \in [m]$,
   $$\Pr_{U \in \mathrm{Gr}(d_0, V)}\big[(x_0 + U) \cap B_l \ne \emptyset\big] = \sum_{s=0}^{d_0 - 1} 2^{-s}\,\mathbb{E}_U\big[|(x_0 + U) \cap B_l|\cdot \mathbf{1}_{s_l(U) = s}\big] \le \mathbb{E}_{U \in \mathrm{Gr}(d_0, V)}\big[|(x_0 + U) \cap B_l|\big] = 2^{d - c_l}\frac{2^{d_0} - 1}{2^d - 1} < 2^{d_0 - c_l}.$$
3. **(Exact Union Expectation and Point-Anchored Kraft Subcritical Existence):** For any subset $B \subseteq A \setminus \{x_0\}$ (in particular $B = \bigcup_{l=1}^m B_l$),
   $$\Pr_{U \in \mathrm{Gr}(d_0, V)}\big[(x_0 + U) \cap B \ne \emptyset\big] \le \mathbb{E}_{U \in \mathrm{Gr}(d_0, V)}\big[|(x_0 + U) \cap B|\big] = |B|\frac{2^{d_0} - 1}{2^d - 1} < 2^{d_0}\frac{|B|}{2^d} \le 2^{d_0}\sum_{l=1}^m 2^{-c_l}.$$
   Consequently, whenever $|B| < \frac{2^d - 1}{2^{d_0} - 1}$ (in particular, whenever $|B| \le 2^{d - d_0}$ or $\sum_{l=1}^m 2^{-c_l} \le 2^{-d_0}$), there exists a $d_0$-dimensional linear subspace $U \in \mathrm{Gr}(d_0, V)$ such that $W = x_0 + U$ satisfies both $x_0 \in W$ and $W \subseteq \Omega = A \setminus B$.

## Description

Establishes the point-anchored counterpart of `S2480`: instead of fixing a direction subspace $U$ and randomizing the translate $x_0 + U$ (which almost always misses a sparse target set such as $A_T \cap \Lambda_k$), we fix an anchor point $x_0 \in \Omega \cap \Lambda_k$ and randomize $U \in \mathrm{Gr}(d_0, \mathrm{dir}(A))$ through $x_0$. Because $x_0 \notin B_l$ for all $l$, every puncture point $y \in B$ has $y - x_0 \ne 0$ and lies in a uniformly random $d_0$-subspace $U$ with exact probability $(2^{d_0} - 1)/(2^d - 1) < 2^{d_0 - d}$, guaranteeing an unpunctured $d_0$-flat $W = x_0 + U \subseteq \Omega$ containing $x_0 \in \Lambda_k$ whenever $\sum_{l=1}^m 2^{-c_l} \le 2^{-d_0}$.

## Evidence

- Proved in `attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md` Section 1 (Lemma 1.1).
- Verified by exact Grassmannian enumeration in `scripts/r31_25_local_sl_kraft_slicing_verify.py`.

## History

- 2026-10-22: Created in Round 31 Wave 2 (Branch `argon`) by Agent 25.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: no invocation of S2483 in the proofs.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N10.md`): Minor. Clauses 1, 2 and the existence criterion check. In clause 3 the final $\le$ needs $B\subseteq\bigcup_lB_l$ and the strict $<$ needs $B\ne\emptyset$. |
- 2026-10-30 attacks/round36-referee/Z7-report.md: listed, never invoked (attacks/round36-referee/referee-N10.md); S2480 is a comparison only.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
