---
id: S2950
aliases: [S2950]
slug: single-flat-and-punctured-cell-mu8-integration-into-zero-crosstalk
kind: theorem
title: Integration of S2902-S2905 single-flat and punctured-cell mu0=8 ceilings into zero-crosstalk m-cell pruning
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0052, S0100, S0425, S2161, S2162, S2165, S2220, S2221, S2260, S2343, S2465, S2485, S2900, S2901, S2902, S2903, S2904, S2905, S2906, S2940, S2942]
assumes: []
concludes: []
related: [S1908, S2107, S2108, S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: []
tags: [single-flat-mu8, punctured-cell, zero-crosstalk, cell-closure, m7, m8, round31, wave3]
superseded_by: S3840
statement_sha: 846e84ddd6bb578a
---

## Statement

Let $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$ and $T \in \binom{H_{\mathrm{deep}}}{m}$ ($3 \le m \le \mu_0$) be a realized deep $m$-cell off $U_{\le T_*}$ with full cell affine hull $F_*(T) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \subseteq A_T$.

1. (**Single-hull zero-crosstalk replacement under `S2902`/`S2904`/`S2905`**) Suppose that on $F_*(T)$, either:
   - **(a)** $F_*(T) \cap \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}) = \emptyset$ and $F_*(T) \cap U_{\le T_*} = \emptyset$ (unpunctured cell hull, which holds automatically at $m = \mu_0$ off $\mathrm{Ov}_{\mu_0+1} \cup U_{\le T_*}$), or
   - **(b)** the punctures of $\Omega_T^\circ$ inside $F_*(T)$ consist of at most $1$ subflat ($k = 1$), or have Kraft sum $K < 1$ with a full-rank unpunctured slice (`S2905`(2)), or at $m = 7$ puncture a separating 3-flat in at most 1 point (`S2905`(3)).
   Then by `S2161` ($m \le 5$), `S2465` ($m = 6$), and `S2902`–`S2905` ($m \in \{7, 8\}$), the true deep sum $t_{\mathrm{deep}}|_{\Omega_T^\circ} \in (\varpi^{-e_{\mathrm{sh}}} R)^{\Omega_T^\circ}$ extends directly to a stabilizer combination on $F_*(T)$ (or $A_T$) with coefficients in
   $$\varpi^{-\big(e_{\mathrm{sh}} + 2\lceil\log_2 m\rceil\big)} R \subseteq \varpi^{-(e_{\mathrm{sh}} + 6)} R \qquad (\forall m \le 8),$$
   requiring only $1$ affine flat $F_*(T)$ per $m$-cell $T$ (instead of $2^{r_\lambda(T)}$ parity hulls $F_*(T,a)$) whenever $\dim F_*(T) > T_*(\mu_0) + 3$.

2. (**Hybrid full-hull and parity-hull zero-crosstalk web through $\mu_0 = 8$**) For any $m \in \{3, \dots, 8\}$ and $T \in \binom{H_{\mathrm{deep}}}{m}$, using $F_*(T)$ whenever $T$ satisfies (1) and falling back to the parity hulls $\{F_*(T,a)\}_{a \in W_T^{\mathrm{act}}}$ (`S2942`) otherwise, every high-dimension cell ($\dim F_*(T) > T_*(\mu_0) + 3$ or $\dim F_*(T,a) > T_*(\mu_0)$) is eliminated at zero closure cost at depth $e_*(\mu_0) \le e_{\mathrm{sh}} + 6$ for all $\mu_0 \le 6$ (and for $\mu_0 \in \{7, 8\}$ when $m = 7$ cells satisfy (1)), and at depth $e_*(\mu_0) \le e_{\mathrm{sh}} + 8$ unconditionally for all $\mu_0 \le 8$ (`S2221`(3)).

## Description

Integrates the $M = 7, 8$ single-flat Log Law (`S2902`, `S2904`) and punctured-cell Kraft thresholds (`S2905`) into the zero-crosstalk $m$-cell pruning cascade (`S2942`). Whenever a realized $m$-cell $T$ ($m \le 8$) is unpunctured or Kraft-subcritical on its full affine hull $F_*(T)$, `S2902`–`S2905` replace $t_{\mathrm{deep}}|_{\Omega_T^\circ}$ directly on $F_*(T)$ at depth $\le e_{\mathrm{sh}} + 6$ without splitting into $2^{r_\lambda(T)}$ parity fibres.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 6, Theorem 6.1).

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R09.md`): Overclaimed. At $m \in \{7,8\}$ the hypotheses omit the `S2902`/`S2904` regime (`S2107` open); "unconditional" depth $e_{\mathrm{sh}}+8$ misses punctured 8-cells ($s_{\mathbb{R}}(8)=10$); hybrid telescoping and co
- 2026-10-30 attacks/round35-repair/W2-B-report.md: not cited in route 33 Theorem 6.1, Kraft input is S2905; R09 faults stand separately.
- 2026-10-30 attacks/round35-repair/W2-D-report.md: Overclaimed; hybrid web and 1 flat claim have no proof, no fix in reach; S3840 carries the parity-hull branch at depth $e_{\mathrm{sh}}+8$, $e_{\mathrm{sh}}+10$ for $\mu_0=7,8$.
