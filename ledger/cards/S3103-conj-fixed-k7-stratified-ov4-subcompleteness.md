---
id: S3103
aliases: [S3103]
kind: conjecture
title: "Fixed-k = 7 stratified 4-overlap subcompleteness conjecture"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0052, S2343, S2643, S2669, S3101, S3102]
assumes: []
concludes: []
related: [S0622, S0023, S0623]
proofs: [attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md]
tags: [conjecture, dicke-layer, k-7, 4-overlap, super-quadratic]
superseded_by: S3910
statement_sha: a693c5e2d0f0bcd1
---

## Statement

There exist absolute constants $\delta \in (0, 1)$, $C > 0$, and $n_0 \ge 14$ such that for all $n \ge n_0$, every exact stabilizer decomposition of the weight-7 Dicke state $\mathbf{1}_{\Lambda_7}$ on $\mathbb{F}_2^n$ of minimum rank $\chi(D^n_7)$ can be modified by adding or replacing at most $C n^2$ stabilizer pieces so that at the polylogarithmic threshold $T_* = \lceil \log_2 \binom{n}{7} \rceil + 17$ (or $T_*^{(2)} = \lceil \log_2 \binom{n}{7} \rceil + 24$), the shell-stratified 4-overlap locus
$$\mathcal{E}_4^{\mathrm{strat}}(H) = \big(\mathrm{Ov}_2(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})\big) \setminus U_{\le T_*} \qquad \Big(\text{or } \mathcal{E}_4^{\mathrm{cut}}(H) = \big(\mathrm{Ov}_3(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})\big) \setminus U_{\le T_*^{(2)}}\Big)$$
covers at most a $(1 - \delta)$ fraction of $\Lambda_7$:
$$h_{\mathcal{E}_4^{\mathrm{strat}}(H)}(7) := \big|\mathcal{E}_4^{\mathrm{strat}}(H) \cap \Lambda_7\big| \le (1 - \delta)\binom{n}{7}.$$

## Description

Formulates the single remaining geometric obstruction at $k = 7$ after all 1-cells, 2-cells, and 3-cells (both high-dimension and low-dimension) are unconditionally controlled below $M = n^{7/3}/\log^{7/3} n$ by `S3101` and `S3102`. Unlike $k \in \{3, 5\}$, no bound on $\mathrm{Ov}_3$ or on low-dimension 3-cell counts is required at $k = 7$.

## Evidence

Stated in `attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md` (Section 5, Conjecture 5.1).

## History

- 2026-10-29 note (coordinator): the purely combinatorial jump-cell part of this conjecture cannot be closed by counting. [[S3569]] shows that $O(n^2\log n)$ coordinate subcubes of dimension about $3n/4$ form jump 4-cells (all triples of dimension about $n/4$, every core a single point) whose cores exhaust $\Lambda_7$, far below $n^{7/3}$. Any proof must charge the fourth piece arithmetically (valuation shells, the web condition, protrusion and Kraft rules of S2240, or leader-pair absorption S3106), or show such families cannot be deep-hub supports.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2802 entry unclear in the text.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: stated, gap source; layer count does not feed closure (S3909); S3910 restates it with $h$ of S0047 on $\mathcal E^{\ge7}$ and implies it.
