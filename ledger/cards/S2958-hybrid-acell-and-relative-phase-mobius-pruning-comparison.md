---
id: S2958
aliases: [S2958]
slug: hybrid-acell-and-relative-phase-mobius-pruning-comparison
kind: proposition
title: Hybrid comparison of 2-adic zero-crosstalk pruning and valuation-free parity-hull Boolean Mobius pruning
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0047, S2140, S2423, S2620, S2621, S2940, S3840, S3841, S4114]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: [attacks/round35-repair/referee-R09.md]
tags: [boolean-mobius-pruning, valuation-free, parity-hull, degree-2m-minus-2, hybrid-comparison, round31, wave3]
statement_sha: baf01ae02bae4e47
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$, and fix any $\mu_0 \ge 3$.

1. (**Valuation-free parity-hull Boolean Möbius pruning at $T_0^{\mathrm{par}}(\mu_0) = 2(\mu_0 - 1) + k + a_N$**) On each relative affine-phase subflat $A_{T,a}$ ($1 \le |T| \le \mu_0$, $a \in W_T$), by `S2945`(1), the non-zero indicator $P_{T,a}^{\ne 0} := P_T^{\ne 0}|_{A_{T,a}}$ has $\mathbb{F}_2$-polynomial degree $\le 2(|T| - 1) \le 2(\mu_0 - 1)$ for arbitrary complex coefficients $c_l \in \mathbb{C} \setminus \{0\}$ and arbitrary $\mu_0 \ge 1$. Performing the Boolean Möbius inversion of `S2623`(2) on the parity-subflat poset $\{A_{T,a}\}$ using `S2940`(3) yields Möbius polynomials $\widetilde{\Psi}_{T', a'}(x) := \sum_{\emptyset \ne T \subseteq T'} \widetilde{B}_{T, a'|_T}(x) \pmod 2$ on $A_{T', a'}$ of degree $\le 2(\mu_0 - 1)$, lowering the valuation-free global pruning threshold of `S2623`(2) from $3(\mu_0 - 1) + k + a_N$ to
   $$T_0^{\mathrm{par}}(\mu_0) := 2(\mu_0 - 1) + k + a_N, \qquad a_N := \left\lceil\log_2\binom{n}{k}\right\rceil.$$

2. (**Complementary regime comparison with 2-adic zero-crosstalk pruning `S2942`**)
   - **2-adic zero-crosstalk pruning (`S2942`, $\mu_0 \le 8$):** Uses threshold $T_*(\mu_0) = a_{N_{\mathrm{eff}}} - 1 + \lceil\frac{k}{2}(\bar{e}_{\mathrm{acell}}(\mu_0) + 3)\rceil$ and eliminates 100% of high-dimension $m$-cells ($\dim F_*(T,a) > T_*(\mu_0)$) with zero low-flat creation; only realized low-dimension parity hulls ($\dim F_*(T,a) \le T_*(\mu_0)$) enter $\mathcal{F}_{\mathrm{lo, act}}^{\max}$.
   - **Valuation-free parity-hull Möbius pruning (`S2958`(1), all $\mu_0 \ge 1$):** Requires no 2-adic tower cutoff (using $a_N = \lceil\log_2\binom{n}{k}\rceil$ directly) at threshold $T_0^{\mathrm{par}}(\mu_0) = 2(\mu_0 - 1) + k + a_N$, eliminating all high-dimension subflats $\dim A_{T',a'} > T_0^{\mathrm{par}}(\mu_0)$ while retaining only low-dimension intersection subflats $\dim A_{T',a'} \le T_0^{\mathrm{par}}(\mu_0)$ with $\widetilde{\Psi}_{T',a'} \not\equiv 0$.

## Description

Combines `S2623`(2) with `S2940`(3) and `S2945`(1) to lower the valuation-free Boolean Möbius pruning threshold from $3(\mu_0 - 1) + k + a_N$ to $2(\mu_0 - 1) + k + a_N$ on the parity-subflat poset $\{A_{T,a}\}$ for all $\mu_0 \ge 1$, and compares it directly with the 2-adic zero-crosstalk high-cell elimination threshold $T_*(\mu_0)$ of `S2942`.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 7, Proposition 7.5).

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R09.md`): Minor. Route 17's proof of `S2623`(2) reruns on parity subflats via `S2945`(1), `S2940`(3). Clause 2 matches `S2942` only at $e_{\mathrm{sh}}=0$, $a_{N_{\mathrm{eff}}}=a_N$. |
- 2026-10-30 attacks/round35-repair/W2-D-report.md: S2942, S2945 re-pointed; clause 1 needs S2945(1) only, clause 2 is a comparison, at $\mu_0=7,8$ read the S3840 ceiling.
- 2026-10-30 attacks/round36-referee/Z2-report.md: route 33 Proposition 7.5 never cites S2420 and the card has no layer count; edge dropped.
- 2026-10-30 attacks/round36-referee/Z4-report.md: clause 1 reruns S2623(2), which stands in full as S4114(2).
- 2026-10-30 Clause 1 is valuation-free and clause 2 a comparison; route 33 section 7 cites neither; attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
