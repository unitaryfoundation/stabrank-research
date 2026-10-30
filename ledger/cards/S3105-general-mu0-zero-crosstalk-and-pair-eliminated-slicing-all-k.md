---
id: S3105
aliases: [S3105]
kind: theorem
title: "General-mu0 pair-eliminated and zero-crosstalk layer slicing for all 3 <= mu0 <= 8 and fixed k > 2 mu0"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0047, S0052, S0065, S0425, S0623, S2102, S2221, S2240, S2260, S2343, S2345, S2580, S2622, S2623, S2624, S2640, S2902, S2904, S2905, S2906, S3100, S3101]
assumes: []
concludes: []
related: [S0622, S0023]
proofs: [attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md]
tags: [dicke-layer, general-mu0, pair-eliminated-slicing, affine-phase-cell, k-9, super-quadratic]
superseded_by: S3913
statement_sha: 7bb0563ae5cd0c19
---

## Statement

Let $k \ge 3$ be any fixed integer and let $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$. By `S2260`, `S2221`, and `S2906`, the affine-phase-cell closure depth ceiling satisfies $\bar{e}_{\mathrm{acell}}(\mu_0) \le 4$ ($\mu_0 \in \{3, 4\}$), $\le 6$ ($\mu_0 \in \{5, 6, 7\}$), and $\le 10$ ($\mu_0 = 8$). Set
$$T_*(\mu_0) := \left\lceil \log_2 \binom{n}{k} \right\rceil - 1 + \left\lceil \frac{k}{2}\big(5 + \bar{e}_{\mathrm{acell}}(\mu_0)\big) \right\rceil = O_{k, \mu_0}(\log n),$$
and $T_0(\mu_0) := 3(\mu_0 - 1) + k + \lceil \log_2 \binom{n}{k} \rceil$, $T_{\max}(\mu_0) := \max(T_*(\mu_0), T_0(\mu_0))$.

1. **Unconditional Shell-Free Pair-Eliminated Slicing for All $k \ge 3$ and $3 \le \mu_0 \le 8$:**
   For every exact stabilizer decomposition of $\mathbf{1}_{\Lambda_k}$ of rank $M = |I|$, with $L = \{l \in I : \dim A_l \le T_*(\mu_0)\}$, $H = I \setminus L$, and $H_{\mathrm{deep}} = \{l \in H : -v_\varpi(c_l) \ge 3\}$,
   $$\binom{n}{k} \le \left(|L| + \sum_{j=3}^{\mu_0} 2^{j-1} \binom{|H_{\mathrm{deep}}|}{j}\right) D_k\big(T_*(\mu_0)\big) + h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}}(k),$$
   and at threshold $T_{\max}(\mu_0)$ (`S2623(1)`),
   $$\binom{n}{k} \le \left(|L| + \sum_{j=3}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j}\right) D_k\big(T_{\max}(\mu_0)\big) + h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_{\max}(\mu_0)}}(k).$$

2. **Super-Quadratic Rank for Every Fixed $k > 2\mu_0$ under $\mathrm{Ov}_{\mu_0+1}$ Subcompleteness:**
   Whenever $h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}}(k) \le (1 - \delta)\binom{n}{k}$,
   $$M \ge \Omega_{k, \mu_0, \delta}\!\left(\frac{n^{k/\mu_0}}{(\log n)^{k/\mu_0}}\right).$$
   For every fixed $k > 2\mu_0$ (and in particular at $k = 2\mu_0 + 1$ for any $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$), this gives $\chi(D^n_k) \ge \Omega(n^{2 + 1/\mu_0} / (\log n)^{2 + 1/\mu_0}) \gg n^2$, settling `S0622` and `S0023`.

3. **Instantiations at $k = 9$:**
   At $k = 9, \mu_0 = 4$, subcompleteness of $\mathrm{Ov}_5(H_{\mathrm{deep}})$ implies $\chi(D^n_9) = \Omega\!\left(n^{9/4} / (\log n)^{9/4}\right) = \tilde{\Omega}(n^{2.25}) \gg n^2$ even if both 3-cells and 4-cells are arbitrary; at $k = 9, \mu_0 = 3$, subcompleteness of $\mathrm{Ov}_4(H_{\mathrm{deep}})$ implies a near-cubic bound $\chi(D^n_9) = \Omega\!\left(n^3 / (\log n)^3\right)$.

## Description

Combines Agent 17's Pair-Eliminated General-$\mu_0$ Slicing (`S2624`) and Direct RREF Cell Cover (`S2623`) with Agent 31's unconditional affine-phase-cell closure through $\mu_0 = 8$ (`S2906`) to give a shell-free slicing theorem valid for all $k \ge 3$ and $3 \le \mu_0 \le 8$, yielding super-quadratic Dicke rank bounds at every fixed $k > 2\mu_0$ under $\mathrm{Ov}_{\mu_0+1}$ subcompleteness.

## Evidence

Proved in `attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md` (Section 6, Theorem 6.1).

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R16.md`): Overclaimed. S2624 at threshold $5+\bar e$ gives $\mathrm{Ov}_{\mu_0+1}(v_\varpi\le-1)$, not $H_{\ge3}$; $\bar e_{\mathrm{acell}}(7)\le6$ contradicts S2260 (8); removing $2^{j-1}$ via S2623(1) is a non sequitur. P
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: Overclaimed; S2624 at $e_{\mathrm{sh}}=2$ gives $7+s_{\mathbb R}(\mu_0)$ with $H_{\ge3}$; second inequality dropped, $\bar e=s_{\mathbb R}(\mu_0)$.
