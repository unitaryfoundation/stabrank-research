---
id: S2906
kind: theorem
title: "Affine-phase-cell closure and general-mu0 high-deep layer slicing through mu0=8"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0004, S0041, S0100, S0620, S1620, S2100, S2101, S2102, S2103, S2104, S2106, S2109, S2221, S2465, S2580, S2902, S2904, S2905]
assumes: []
concludes: []
related: [S1908, S2105, S2107, S2108]
proofs: [attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [cell-closure, affine-phase-cell, layer-slicing, multiplicity-8]
superseded_by: S4104
statement_sha: a2d019035c09cea5
---

## Statement

1. **(Affine-Phase-Cell Closure $V^{\mathrm{acell}}$ and Cell Closure $V^{\mathrm{cell}}$ up to $\mu_0 = 8$):**
   - For every $\mu_4$ stabilizer basis $B$ of multiplicity $\mu_0 \le 8$, the affine-phase-cell closure $V^{\mathrm{acell}}$ (`S2103`, `S2221`) satisfies unconditionally
     $$r(V, V^{\mathrm{acell}}) \le 2\lceil\log_2 \mu_0\rceil \le 6 \qquad (\forall \mu_0 \le 8)$$
     at $n$-free dimension $\dim V^{\mathrm{acell}} \le \mu_0 2^{\mu_0} N$.
   - For standard cell closure $V^{\mathrm{cell}}$ (`S2109`), `S1908` holds unconditionally for all real bases of multiplicity $\mu_0 \le 8$ (`S2221`), for all general $\mu_4$ bases of multiplicity $\mu_0 \le 6$ (`S2465`), and for all general $\mu_4$ bases of multiplicity $\mu_0 \in \{7, 8\}$ whose flat cells satisfy `S2902`/`S2904` and whose non-flat cells of size $|T| \in \{6, 7\}$ satisfy the punctured-cell criteria of `S2905`.
2. **(General-$\mu_0$ High-Deep Layer Slicing `S2580` with Unconditional $V^{\mathrm{acell}}$ Closure through $\mu_0 = 8$):**
   For any decomposition of $\mathbf{1}_{\Lambda_k^n}$ into $M$ independent stabilizer states with high-deep locus $H_{\mu_0} = \{x \in \Lambda_k^n : |T_{\mathrm{deep}}(x)| \ge \mu_0 + 1\}$ and $\mu_0 \le 8$, replacing truncated standard cell closure $V^{\mathrm{cell}}$ in `S2102` / `S2580` by truncated affine-phase-cell closure $V^{\mathrm{acell}}$ (`S2103`, `S2221`) yields the unconditional layer rank bound: either $|H_{\mu_0}| > M \cdot 2^{d_*}$ (so $\chi(\mathbf{1}_{\Lambda_k^n}) \ge \lceil |H_{\mu_0}| / 2^{d_*} \rceil$), or
   $$\left(\frac{n - k + 1}{k\bigl(\log_2 n + (2\lceil\log_2 \mu_0\rceil + 5)/2\bigr)}\right)^k \le M\left(1 + 2^{d_*}\right) + \mu_0 2^{\mu_0} \sum_{j=1}^{\mu_0} \binom{M}{j},$$
   which preserves the exact polynomial degree $O(M^{\mu_0})$, the layer threshold $k > 2\mu_0$, and the superquadratic exponent $n^{2 + 1/(3\mu_0)}$ of `S2106` for all $\mu_0 \le 8$ without requiring `S2108` on general $\mu_4$ non-flat cells.

## Proof

1. Follows directly from `S2103`, `S2221`, `S2109`, `S2465`, `S2902`, `S2904`, and `S2905`.
2. In `S2102` and `S2580`, each nonempty intersection flat $A_T$ ($|T| \le \mu_0$) contributes $|T|$ generators to $V^{\mathrm{cell}}$ and at most $|T| \cdot |\mathrm{im}(\Lambda_T)| \le \mu_0 2^{\mu_0}$ real phase-cell generators to $V^{\mathrm{acell}}$ (`S2103`). By `S2221`, every realised flat or non-flat phase-cell $(T, a)$ with $|T| \le 8$ has real Smith/single-flat exponent at most $2\lceil\log_2 \mu_0\rceil \le 6$ (since non-flat phase-cells have $|T| \le 7$ and $s_{\mathbb{R}}(7) = 8$, or $\le 6$ for $|T| \le 6$ and flat $|T| \le 8$). Substituting this $n$-free generator count into `S2104`, `S2106`, and `S2580` proves (2). $\blacksquare$

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X3.md`, under this card.

Refuted in round 36: the counterexample is in `attacks/round36-referee/Z3-report.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X3.md`): Wrong. (2) parenthesis: $|H|>M2^{d_*}$ gives $\chi\le M<|H|2^{-d_*}$, the opposite of the claimed bound ($n=4$, $k=2$). (1) at $\mu_0=8$ and the display at $\mu_0=7,8$ are unproved. |
- 2026-10-30 attacks/round35-repair/W3-E-report.md: true display is S2580(3) with exponent $s_{\mathbb R}(\mu_0)$; closure bounds are S2103, S2163, S2221(3); parenthesis of (2) false (attacks/round35-repair/referee-X3.md).
- 2026-10-30 Refuted card; its true display moves from S2580(3) to S4104(3). See attacks/round36-referee/Z3-report.md.
