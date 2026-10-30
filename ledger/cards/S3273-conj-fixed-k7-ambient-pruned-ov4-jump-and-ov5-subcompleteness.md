---
id: S3273
title: Fixed k=7 Ambient-Pruned Jump-Ov_4 and Ov_5 Subcompleteness Conjecture
kind: conjecture
status: deprecated
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [dicke, k7, conjecture, ambient-subflat, jump-4cells, ov5-subcompleteness]
uses: [S0620, S3101, S3102, S3260, S3264, S3266, S3267, S3271]
related: [S0023, S0622, S3103, S3274]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S3627
statement_sha: 6a4c3e2ae936b2b0
---

## Statement

For fixed $k = 7$ and $M = |H_{\ge 3}| \le n^{7/3} / (\log n)^C$ ($C > 0$ a sufficiently large universal constant), on any balanced Dicke witness decomposition with $a_N \le O(\log n)$ and triple-hub cutoff $d_3^* = \Theta(\log n)$, the union of:
1. the surviving ambient-low high-triple jump 4-cells $\Omega_4^{\mathrm{jump},\mathrm{amb}\text{-}\mathrm{lo}}$ (consisting only of punctured 4-cells $\Omega_T^\circ$ with $\dim A_S > d_3^*$ for all four subtriples $S \in \binom{T}{3}$ and $\dim A_{1234} \le T_*^{(4)} + 2 = O(\log n)$), and
2. the 5-deep-hub overlap locus $\mathrm{Ov}_5(H_{\ge 3}) \setminus U_{\le a_N+17}$

cannot cover the complement of the low-triple-hub union $U_{\le d_3^*}^{(3)}$ in $\Lambda_7 \setminus \{0^n\}$:
$$\Bigl|\bigl(\Omega_4^{\mathrm{jump},\mathrm{amb}\text{-}\mathrm{lo}} \cup \mathrm{Ov}_5(H_{\ge 3})\bigr) \cap (\Lambda_7 \setminus U_{\le d_3^*}^{(3)})\Bigr| < \bigl|\Lambda_7 \setminus (U_{\le d_3^*}^{(3)} \cup \{0^n\})\bigr|.$$

## Context and Justification

This conjecture strictly weakens the Round 31 frontier hypothesis `S3103` in three independent ways:
1. Whereas `S3103` required bounding 4-cells whose ambient intersection flat $A_{1234}$ could have arbitrary dimension up to $n$ (as long as their punctured subcube $F_*(T,a)$ had $\dim F_*(T,a) \le a_N + 24$), Theorem `S3271` unconditionally eliminates every 4-cell with $\dim A_{1234} \ge T_*^{(4)} + 3$ (and $\ge T_*^{(3)} + 3$ for all 92/93 non-$H_4$ 4-cells), so every surviving 4-cell in $\Omega_4^{\mathrm{jump},\mathrm{amb}\text{-}\mathrm{lo}}$ is contained in a single affine flat $A_{1234}$ of logarithmic dimension $O(\log n)$ and weight-7 Dicke capacity $\le \binom{O(\log n)}{7} = (\log n)^{O(1)}$.
2. All 4-cells that contain even one subtriple $S \in \binom{T}{3}$ of dimension $\dim A_S \le d_3^* = \Theta(\log n)$ have already been absorbed into $U_{\le d_3^*}^{(3)}$, which has total weight-7 Dicke capacity $\le \binom{M}{3}\binom{d_3^*}{7} = o(\binom{n}{7})$.
3. Every surviving jump 4-cell in $\Omega_4^{\mathrm{jump},\mathrm{amb}\text{-}\mathrm{lo}}$ must simultaneously satisfy $\dim A_S > d_3^*$ on all four subtriples and drop by relative codimension $\ge d_3^* - T_*^{(4)} - 2$ upon adding the fourth hub, which by `S3268` is Kraft-subcritical outside $\mathrm{Ov}_5(H_{\ge 3})$. See Conjecture 7.2 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 note (coordinator): the purely combinatorial jump-cell part of this conjecture cannot be closed by counting. [[S3569]] shows that $O(n^2\log n)$ coordinate subcubes of dimension about $3n/4$ form jump 4-cells (all triples of dimension about $n/4$, every core a single point) whose cores exhaust $\Lambda_7$, far below $n^{7/3}$. Any proof must charge the fourth piece arithmetically (valuation shells, the web condition, protrusion and Kraft rules of S2240, or leader-pair absorption S3106), or show such families cannot be deep-hub supports.
- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Minor: conjecture properly stated, not proved; "balanced", "witness component", $C$ undefined Status unchanged.
- 2026-10-30 attacks/round35-repair/succ-01-report.md: an in-layer point off $E$ contradicts nothing, since closure is not containment; symbols undefined; S3569 excludes support-level proofs.
