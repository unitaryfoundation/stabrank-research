---
id: S2946
aliases: [S2946]
slug: parity-hull-active-cell-kraft-and-sharpened-downward-induction
kind: theorem
title: Parity-hull active-cell Kraft inequality and 2(m-1)-step downward induction for arbitrary mu0
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S2140, S2240, S2420, S2620, S2621, S2622, S2940, S2944, S2945]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: []
tags: [downward-induction, active-cell-kraft, parity-hull, degree-2m-minus-2, arbitrary-mu0, round31, wave3]
superseded_by: S3843
statement_sha: 9f2dc11ae0530658
---

## Statement

In the full-web setting of `S2621`–`S2622` ($e_{\mathrm{sh}} = 0$, $H = \{l \in [M] : \dim A_l > T_*\}$):

1. (**Fundamental parity-hull active-cell Reed–Muller and Kraft inequality**) Let $T \subseteq H$ ($|T| = m \ge 2$) and $a \in W_T$ have a non-empty in-layer parity fibre $\Omega_{T,a}^{\circ, \Lambda} := (C_T^H \setminus U_{\le T_*}) \cap A_{T,a} \cap \Lambda_k \ne \emptyset$, with affine hull $F := F_*(T,a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^{\circ, \Lambda})$ of dimension $d := \dim F_*(T,a)$. Then $P_T^{\ne 0}|_F \not\equiv 0$, and
   $$2^{d - 2(m-1)} \le 2^{d - 2(\rho_T(F) - 1)} \le \big|\mathrm{supp}_F(P_T^{\ne 0})\big| \le D_k(d) + \big|F \cap U_{\le T_*}\big| + \Big|\bigcup_{l \in H \setminus T} (F \cap A_l)\Big|,$$
   where every non-empty puncture $F \cap A_l$ ($l \in H \setminus T$) satisfies $F \cap A_l \subseteq \mathrm{Ov}_{m+1}(H)$ and $\mathrm{codim}_F(F \cap A_l) \ge 2$ (`S2944`(1)). In particular, if $d \ge T_* + 2(m-1) + \lceil\log_2(4|L|)\rceil$ and $2^{d - 2(m-1) - 2} > D_k(d)$, then
   $$\sum_{l \in H \setminus T : F \cap A_l \ne \emptyset} 2^{-\mathrm{codim}_F(F \cap A_l)} > 2^{-2(m-1) - 1},$$
   forcing the existence of a partner $l \in H \setminus T$ whose puncture $F \cap A_l \subseteq A_{T \cup \{l\}}$ has relative codimension
   $$2 \le \mathrm{codim}_{F_*(T,a)}\big(F_*(T,a) \cap A_l\big) \le 2(m-1) + \lceil\log_2(|H \setminus T|)\rceil + 1.$$

2. (**Sharpened $2(m-1)$-step downward induction for arbitrary $\mu_0 \ge 2$**) For any integer $\mu_0 \ge 2$, define recursively from $m = \mu_0 + 1$ down to $m = 2$:
   $$d_{\mathrm{cut}}^{\mathrm{par}}(\mu_0 + 1) := T_*, \qquad d_{\mathrm{cut}}^{\mathrm{par}}(m) := d_{\mathrm{cut}}^{\mathrm{par}}(m+1) + 2(m-1) + \lceil\log_2 M\rceil + 2 \quad (2 \le m \le \mu_0),$$
   so $d_{\mathrm{cut}}^{\mathrm{par}}(m) = T_* + (\mu_0 - m)(\mu_0 + m - 1) + (\mu_0 - m + 1)(\lceil\log_2 M\rceil + 2)$. Assuming $2^{T_* - 2} > D_k(d_{\mathrm{cut}}^{\mathrm{par}}(2) + 1)$, every realized parity hull $F_*(T,a)$ ($2 \le |T| = m \le \mu_0$) whose deep punctures $F_*(T,a) \cap A_l$ ($l \in H \setminus T$) have dimension $\le d_{\mathrm{cut}}^{\mathrm{par}}(m+1)$ satisfies
   $$\dim F_*(T,a) \le d_{\mathrm{cut}}^{\mathrm{par}}(m).$$

## Description

Sharpens the arbitrary-$\mu_0$ active-cell Kraft inequality and downward induction of `S2622` by working on the parity-fibre affine hulls $F_*(T,a)$ instead of $A_T$. By `S2945`, the Reed–Muller degree drops from $3(m-1)$ to $2(m-1)$ on $F_*(T,a)$, reducing the cumulative dimension cutoff $d_{\mathrm{cut}}^{\mathrm{par}}(m)$ by $\frac{1}{2}(\mu_0 - m)(\mu_0 + m - 1)$ while simultaneously guaranteeing $\mathrm{codim}_{F_*(T,a)}(F_*(T,a) \cap A_l) \ge 2$ on every puncture (`S2944`).

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 4, Theorem 4.3).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R08.md`, under this card.

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R08.md`): Wrong. Closed form for $d_{\mathrm{cut}}^{\mathrm{par}}(m)$ is false: at $\mu_0=m=2$ recursion gives $T_*+\lceil\log_2M\rceil+4$, closed form $T_*+\lceil\log_2M\rceil+2$. (1) and the recursive bound are prov
- 2026-10-30 attacks/round35-repair/W2-D-report.md: Wrong; false closed form corrected to $(\mu_0-m+1)(\mu_0+m-2)$, successors S3842, S3843; recursion and Kraft clause were sound.
