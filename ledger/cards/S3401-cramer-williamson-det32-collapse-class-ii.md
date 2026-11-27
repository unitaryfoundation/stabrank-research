---
id: S3401
title: "Cramer-Williamson det = +-32 Collapse Theorem for Class II Corank-1 Fibres at M = 7"
kind: theorem
status: refereed
priority: archived
tags: [single-flat-log-law, mod-2-fibres, cramer-rule, hadamard-determinant, smith-normal-form, M7]
uses: [S2462]
related: [S1908, S2107, S0100]
proofs: [attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md]
date: 2026-10-26
round: attacks/round32-krypton
referees: [attacks/round36-referee/referee-N107.md]
statement_sha: 6d2f06ddb828503e
---

## Statement

Let $M_0 \in (\{1\} \times \{\pm 1\}^6)^{6 \times 7}$ be a $6 \times 7$ rank-6 submatrix of $N_{F_0}^{\mathbb{R}}$ with primitive integer nullvector $w_0 \in \mathbb{Z}^7$. For each $l \in \{1, \dots, 7\}$, let $M_{0, -l} \in \{\pm 1\}^{6 \times 6}$ denote the $6 \times 6$ submatrix obtained by deleting column $l$, and let $m_l := (-1)^{l-1} \det(M_{0, -l})$. Then:

1. Every $6 \times 6$ $\{\pm 1\}$-matrix $B = M_{0, -l}$ satisfies $32 \mid \det(B)$ and $|\det(B)| \le 160$, so $|m_l| \in \{0, 32, 64, 96, 128, 160\}$.
2. By Cramer's rule, $(m_1, \dots, m_7) = \pm 32 k w_0$ for a positive integer $k \ge 1$ satisfying
   $$32 k \max_{1 \le l \le 7} |(w_0)_l| = \max_{1 \le l \le 7} |m_l| \le 160 \implies k \max_{1 \le l \le 7} |(w_0)_l| \le 5.$$
3. Whenever $\max_l |(w_0)_l| \ge 3$ (which holds for 14 of the 15 Class II profiles in `S3400`), $3 k \le 5$ forces $\mathbf{k = 1}$ analytically; for the remaining Class II profile `(1,1,1,1,2,2,2)`, direct inspection over $|Q_{w_0}| = 12$ also gives $k = 1$ universally.
4. Whenever $k = 1$, choosing any coordinate $l_* \in \{1, \dots, 7\}$ with $|(w_0)_{l_*}| = 1$ gives $|\det(M_{0, -l_*})| = 32$. Since every $5 \times 5$ minor of a $\{\pm 1\}$-matrix is divisible by $16$, its inverse satisfies
   $$2 (M_{0, -l_*})^{-1} \in \mathbb{Z}^{6 \times 6} \quad \text{and} \quad \mathrm{snf}_2(M_{0, -l_*}) = (0, 1, 1, 1, 1, 1).$$
   Consequently, for every Class II profile and any $t = \sum_{l=1}^7 c_l \tau_l \in L_V$, setting $c' := c - (w_0)_{l_*}^{-1} c_{l_*} w_0$ ($c'_{l_*} = 0$) yields
   $$2 c' \in R^7 \iff \varpi^2 c' \in R^7 \qquad (\epsilon_0 = 1).$$

## Proof Sketch

Subtracting column 1 from columns $2, \dots, n$ in an $n \times n$ $\{\pm 1\}$-matrix shows $2^{n-1} \mid \det$. At $n = 6$, Williamson's bound gives $|\det(B)| \le 160 = 5 \cdot 32$. By Cramer's rule, $m_l = \pm 32 k (w_0)_l$, so $k \max_l |(w_0)_l| \le 5$. Since $5 \times 5$ cofactors are multiples of $16$, $|\det(B)| = 32$ implies $2 B^{-1} = \frac{2}{32}\mathrm{adj}(B) \in \mathbb{Z}^{6 \times 6}$. See Theorem 2.1 of `attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md`.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 08, Agent 08): verdict Correct: analytic Class II argument checks ($2^{n-1}\mid\det$, Williamson 160, Cramer); `uses: S3400` will taint it Status unchanged.
- 2026-10-30 attacks/round35-repair/W2-A-report.md: route 08 Theorem 2.1 repeats the argument at $n=6$ and never cites S2464.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N107.md`): Minor. All clauses check. "15 Class II profiles in S3400" is route Table 1; S3400 seals 9. Script for $(1,1,1,1,2,2,2)$ covers only subsets with the all-ones row; repaired, and proved by hand for all subsets. |
- 2026-10-31 Per attacks/round36-referee/referee-N107.md, S0544 is never invoked, since no Smith exponent $s_{\mathbb R}$ is used.
- 2026-10-31 The proof never uses the table of S3400; see `attacks/round38-prove/referee-Q13.md`.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
