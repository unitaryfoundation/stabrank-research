---
id: S3321
title: Injective Linear-Parity Separation of Branches for Type 2+1+1 Deep 4-Cells
kind: theorem
status: refereed
priority: archived
tags: [round32, unit-pivot, 4-cell, type-2plus1plus1, parity-injectivity, affine-subflat]
uses: [S2342, S2680, S2940, S3660, S3661]
related: [S3322, S3325]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md, attacks/round35-repair/succ-04-note.md#sec-2]
date: 2026-10-26
round: attacks/round32-krypton
referees: [attacks/round36-referee/referee-N68.md]
statement_sha: c63dd67a4e3e79ca
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\}$ be a Type $(2+1+1)$ deep 4-cell with $e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 3$. For each realized two-stage branch $b = (b_1, b_2)$ from `S3320`, write $\zeta_{b_1} = i^{a_1(b)}$, $\eta_b = i^{a_2(b)}$, and $\zeta_{34}(b) = i^{a_3(b)}$ with $a_1(b), a_2(b), a_3(b) \in \{0, 1, 2, 3\}$. On $\Omega_{T,b}^\circ$, the relative linear phases satisfy the $\mathbb{F}_2^3$ parity lock
$$
\bigl(\tilde{\lambda}_{l_2}(x) - \tilde{\lambda}_{l_1}(x),\; \tilde{\lambda}_{l_3}(x) - \tilde{\lambda}_{l_1}(x),\; \tilde{\lambda}_{l_4}(x) - \tilde{\lambda}_{l_3}(x)\bigr) \equiv \bigl(a_1(b), a_2(b), a_3(b)\bigr) \pmod 2.
$$
Moreover, the map $b \mapsto a(b) := \bigl(a_1(b), a_2(b), a_3(b)\bigr) \bmod 2 \in \mathbb{F}_2^3$ is **injective** on the set of all realized branches $b$ of $T$. Consequently, if $A_{T,a(b)} \subset \mathbb{F}_2^n$ denotes the ambient codimension-3 (or lower) affine subflat defined by the three linear parity equations above, then:

1. $\Omega_{T,b}^\circ = \Omega_T^\circ \cap A_{T,a(b)}$ for every realized branch $b$;
2. $A_{T,a(b)} \cap \Omega_{T,b'}^\circ = \emptyset$ whenever $b \ne b'$;
3. $A_{T,a(b)} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})\bigr) = \Omega_{T,b}^\circ$.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): verdict Minor: route Thm 1.2 checked; Statement defines branches "from S3320" and cites S3002 instead of S3082/S2240 Status unchanged.
- 2026-10-30 attacks/round35-repair/succ-04-report.md: read branches from S3320 as realized branches of S3660; injectivity holds at every gap, proof in attacks/round35-repair/succ-04-note.md section 2, which invokes none of S3000, S3002, S3081.
- 2026-10-30 attacks/round35-repair/W2-H-report.md: re-pointed as in attacks/round35-repair/succ-04-report.md, uses becomes S2342, S2680, S2940, S3660, S3661; note section 2 replaces S3081(1).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N68.md`): Minor. Parity lock and injectivity re-derived from S3660, S3661 and (F3), (F4). Sealed "from S3320" points at a refuted card; read as the branches of S3660, all clauses hold. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
