---
id: S4047
aliases: [S4047]
kind: theorem
title: Terminal-subcube rank inequality for the adaptive cascade with the full-support sector paid
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3797, S3997, S3999, S4046]
assumes: []
concludes: []
related: [S4007, S3187, S0023, S0045, S0622, S0623]
proofs: [attacks/round35-repair/W3-B-note.md#sec-4, attacks/round35-repair/W2-K-note.md#sec-6]
referees: [attacks/round37-referee/referee-R31.md]
superseded_by:
tags: [Dicke, three-regime-slicing, subcube-cascade, conditional-transfer, round35]
lean:
statement_sha: 24390d7e39f966f4
---

## Statement

In the setting of [[S4046]], let $M\ge3$ and $\delta_0\in(0,1/4]$. Run a cascade of [[S3997]] with this $T_*$, $t=1$ and $s_1(m)=\lfloor\alpha m\rfloor$, $\alpha:=(3\delta_0/M)^{1/k}$, and let it stop at step $R$ on $\mathcal Q_R\cong\mathbb F_2^{n_R}$. Suppose $n_R>T_*$, that $\mathcal Q=\mathcal Q_R$ satisfies the hypotheses of [[S4046]], the classes there being computed in the whole decomposition $[M]$, and that
$$\big|\mathrm{Ov}_3^{\mathrm{shift}}(\mathcal F)\big|+\big|\Delta_3^{\mathrm{in},(\ge2)}\big|+h_{\Delta_3^{\mathrm{out}}}(k)\le(1-2\delta_0)\binom{n_R}k.$$
Then $M\,D_k(T_*)\ge\delta_0\binom{n_R}k$, and
$$M^{R+1}D_k(T_*)\ge\delta_0(3\delta_0)^R\Big(1-\frac{k-1}{n_R}\Big)^k\binom nk,\qquad\text{so}\qquad M\ge\delta_0\,2^{-k/(R+1)}\left(\frac{\binom nk}{D_k(T_*)}\right)^{1/(R+1)}.$$

## Description

Corrected form of S4007. What was wrong with S4007: its first conclusion, $|L(\mathcal Q_R)|D_k(T_*)\ge\delta_0\binom{n_R}k$, is false. At $n=12$, $k=2$, $\delta_0=1/4$ (`attacks/round35-repair/referee-X2.md`, Example E) the cascade stops at $R=0$, as there is no proper piece, and $L(\mathcal Q_0)=\emptyset$. Its rank inequality holds in that example, and with $M$ in place of $|L(\mathcal Q_R)|$ the proof goes through.

The hypothesis $a_{\mathrm{full}}(\mathcal Q_R)\le2$ replaces the threshold in $a_{\mathrm{full}}$. The card stays conditional, as S4007 was: no decomposition is known to meet the hypotheses, and neither the bound on $R$ nor the rest bound is proved. It is a reduction in words only.

Proof: S3999(2) with $\mu=3$, $t=1$, applied to $K=F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal Q_R)$, gives $|\mathrm{Ov}_3^{\mathrm{cone}}(\mathcal F)|\le\delta_0\binom{n_R}k$ and $n_R\ge\alpha^Rn$. Insert this and the hypothesis in S4046, with $|L(\mathcal Q_R)|+\rho\le M$. The size estimates are those of S4007.

## Evidence

- `attacks/round35-repair/W3-B-note.md`, section 4.
- `attacks/round35-repair/W2-K-note.md`, section 6.

## History

- 2026-10-30 created in round 35 by agent W3-B, corrected form of S4007.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R31.md`): Correct. S3999(2) at $\mu=3$, $t=1$ applies to the deep proper family, which lies in the pool; S4046 and $\lvert L\rvert+\rho\le M$ give the first bound; size estimates re-derived, including $T_*\ge2k$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
