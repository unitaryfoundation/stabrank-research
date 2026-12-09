---
id: S47421
aliases: [S47421]
kind: theorem
title: Mixed LOWCAP for tails mixing concentration bases - a span of near-symmetric stabilizer states of any length plus a list split into X-, Y- and Z-concentrated groups of total support dimension at most delta n < 0.1023 n each, with 12 sqrt(w log2 2w) <= (beta - delta - eta) n, captures at most 2^6 2^(-min(0.1023 - delta, eta) n) of T^n
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-mixed-concentration
uses: [S46460, S46464, S47420]
assumes: []
concludes: []
related: [S46465, S47381, S44260, S46463]
proofs: [attacks/auto-S46463-mixed-concentration/README.md#02-proof-mixed-concentration]
referees: [attacks/auto-S46463-mixed-concentration/referees.md#03-referee-s47420-s47421]
superseded_by:
tags: [capture, T-state, lower-bound, uncertainty-principle, NORM-BASED]
lean:
statement_sha: ed687298f9f11530
---

## Statement

Let $F=\cos^2(\pi/8)$, $\beta=\log_2(1/F)$, $t_n=|T\rangle^{\otimes n}$, $\mathrm{cap}_V=\|P_Vt_n\|^2$, and let the defect be as in [[S46460]]. Let $\ell_\sigma$ be as in [[S47420]]. Let $n\ge300$, $0<\delta<0.1023$ and $\eta>0$. Let $V_1$ be spanned by any number of stabilizer states of defect at most $\lfloor n/240\rfloor$. Let $V_2$ be spanned by a nonempty finite list of stabilizer states partitioned into groups $L_X,L_Y,L_Z$ with $\sum_{s\in L_\sigma}\ell_\sigma(s)\le\delta n$ for each $\sigma$, and with $12\sqrt{w\log_2(2w)}\le(\beta-\delta-\eta)n$, where $w=\sum_\sigma\sum_{s\in L_\sigma}2^{\ell_\sigma(s)}$. Then
$$\mathrm{cap}_{V_1+V_2}\ \le\ 2^6\cdot2^{-\min(0.1023-\delta,\,\eta)\,n}.$$

## Description

A case of mixed LOWCAP ([[S46465]]): near-symmetric spans of any length plus a tail whose terms each have small support in one of the three Pauli bases, in any mixture. This extends [[S47381]] (one basis).

Proof: [[S46464]] at $J=\lfloor n/240\rfloor$, $r=8J\le n/30$, whose hypotheses hold for $n\ge300$, with $D(\frac1{30}\|1-F)=0.102375>0.1023$. The gap is $\mu\ge2^{-\delta n-1}$ by [[S47420]], since $\mathcal B(w)\le2^{0.23n}$ and $w\le n^2\le2^{0.1n}$ make its error terms at most $2^{6-0.2795n}\le2^{-\delta n-1}$. And $\mathcal S(k)\le\mathcal B(w)\le2^{(\beta-\delta-\eta)n}$ since the list length $k$ is at most $w$. NORM-BASED.

The $\eta$ of this Statement is the free margin (called $\eta'$ in the proof file), not the $\eta=6(\kappa^2+\sqrt\theta+\theta)$ of [[S47420]]. The constant $2^6$ is in fact $36$.

## History

- 2026-12-09 created by the S46463 mixed-concentration claim, run 133 (PR 218, stacked on PR 217).
- 2026-12-09 refereed: Correct (fresh-context referee, `03-referee-s47420-s47421.md`); the note on $\eta$ added. Status set to refereed.
