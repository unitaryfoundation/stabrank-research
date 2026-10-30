---
id: S2951
aliases: [S2951]
slug: zero-crosstalk-icell-isotropic-coset-pruning-arbitrary-mu0
kind: theorem
title: Zero-crosstalk isotropic-coset high-cell pruning achieving depth e_sh + 2 ceil(log2 mu0) for all mu0
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0052, S0100, S0423, S0424, S2165, S2260, S2262, S2343, S2345, S2940, S2942]
assumes: []
concludes: []
related: [S1908, S2107, S2108, S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: []
tags: [isotropic-coset, zero-crosstalk, arbitrary-mu0, log-ceiling, high-cell-pruning, round31, wave3]
superseded_by: S3847
statement_sha: 6029e7846849274e
---

## Statement

For any integer $\mu_0 \ge 3$ and any realized $m$-cell parity fibre $\Omega_{T,a}^\circ$ ($3 \le |T| = m \le \mu_0$), let $U_{T,a} \le \mathrm{dir}(F_*(T,a))$ be a maximal common isotropic subspace for the polar bilinear forms $\{B_{q_l}\}_{l \in T}$ on $F_*(T,a)$, of codimension $c_{\mathrm{iso}}(T,a) := \dim F_*(T,a) - \dim U_{T,a}$. Partition $\Omega_{T,a}^\circ = \bigsqcup_{\beta \in F_*(T,a)/U_{T,a}} \Omega_{T,a,\beta}^\circ$ along the $2^{c_{\mathrm{iso}}(T,a)}$ affine cosets of $U_{T,a}$, and let $F_*(T,a,\beta) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a,\beta}^\circ) \subseteq A_{T,a,\beta}$. Then:

1. (**Universal $2\lceil\log_2 m\rceil$ depth on unpunctured or single-point-punctured isotropic coset hulls for arbitrary $m$**) On each $F_*(T,a,\beta)$, all restricted phases $\{\tau_l|_{F_*(T,a,\beta)}\}_{l \in T}$ are affine $\mathbb{F}_2$-characters up to a common unit phase $\tau_{l_1}$ and $\mu_4$ constants (`S2262`(1)). Consequently, by `S0424` and `S2262`(1), whenever $F_*(T,a,\beta)$ contains an unpunctured separating subflat of dimension $\le \lceil\log_2 m\rceil$ (or a single-point-punctured separating subflat for odd $m$ by `S2165`), $t_{\mathrm{deep}}|_{\Omega_{T,a,\beta}^\circ}$ is represented on $F_*(T,a,\beta)$ by $\sum_{l \in T} f_{l,T,a,\beta}\tau_l$ with
   $$f_{l,T,a,\beta} \in \varpi^{-\big(e_{\mathrm{sh}} + 2\lceil\log_2 m\rceil\big)} R \qquad \forall m \ge 3.$$

2. (**Zero crosstalk of isotropic coset hulls outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$**) Because distinct cosets $\beta \ne \beta'$ of $U_{T,a}$ in $F_*(T,a)$ are disjoint ($F_*(T,a,\beta) \cap F_*(T,a,\beta') = \emptyset$), the isotropic coset hulls $\{F_*(T,a,\beta)\}_{|T|=m, a, \beta}$ have strictly disjoint supports outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$, and every high-dimension isotropic coset hull ($\dim F_*(T,a,\beta) > T_*^{\mathrm{icell}}(\mu_0) := a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 2\lceil\log_2 \mu_0\rceil + 3)\rceil$) is pruned at zero closure cost.

## Description

Combines the truncated isotropic-coset closure $V_\mu^{\mathrm{icell}}$ (`S2262`(1)) with zero-crosstalk high-cell elimination (`S2940`, `S2942`). Partitioning each parity hull $F_*(T,a)$ into affine cosets of a maximal common isotropic subspace $U_{T,a}$ linearizes all quadratic phases on each coset hull $F_*(T,a,\beta)$, achieving the exact logarithmic depth ceiling $e_{\mathrm{sh}} + 2\lceil\log_2 \mu_0\rceil$ for arbitrary $\mu_0 \ge 3$ while preserving strict zero crosstalk outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 6, Theorem 6.2).

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R09.md`): Overclaimed. Clause 1 correct. Clause 2 prunes every high coset hull, but the depth is shown only under clause 1's separating-subflat hypothesis, and $U_{T,a}$ are not compatible across levels, so no telescoping. 
- 2026-10-30 attacks/round35-repair/W2-D-report.md: Overclaimed; clause 1 true (S3847), pruned at zero closure cost unproved, no cross-level compatibility of $U_{T,a}$; cross-level isotropic web left open.
