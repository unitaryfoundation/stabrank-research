---
id: S47341
aliases: [S47341]
kind: theorem
title: Mixed LOWCAP for spread lists - a span of near-symmetric stabilizer states of any length plus a list of weight w with 12 sqrt(w log2 2w) <= (beta - eta) n captures at most 2^6 2^(-min(0.1023, eta) n) of T^n
status: proved
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-three-basis-uncertainty
uses: [S46460, S46464, S47340]
assumes: []
concludes: []
related: [S44260, S46465, S46463, S46462, S43380]
proofs: [attacks/auto-S46463-three-basis-uncertainty/02-proof-spread-floor.md]
referees: []
superseded_by:
tags: [capture, T-state, lower-bound, uncertainty-principle, NORM-BASED]
lean:
statement_sha: f9a09ea2ef0af902
---

## Statement

Let $F=\cos^2(\pi/8)$, $\beta=\log_2(1/F)$, $t_n=|T\rangle^{\otimes n}$, $\mathrm{cap}_V=\|P_Vt_n\|^2$, and let the defect be as in [[S46460]]. Let $w(\mathcal L)$ be as in [[S47340]]. Let $n\ge300$ and $0<\eta<\beta$. Let $V_1$ be spanned by any number of stabilizer states of defect at most $\lfloor n/240\rfloor$. Let $V_2$ be spanned by a nonempty list $\mathcal L$ of stabilizer states with $12\sqrt{w(\mathcal L)\log_2(2w(\mathcal L))}\le(\beta-\eta)n$. Then
$$\mathrm{cap}_{V_1+V_2}\ \le\ 2^6\cdot2^{-\min(0.1023,\,\eta)\,n}.$$

## Description

A positive answer to mixed LOWCAP ([[S46465]]) for spread lists. These are lists in which every term has small support codimension in each of the $X$, $Y$ and $Z$ bases, weighted by $2^{c_\sigma}$, up to $w=\Theta(n^2/\log n)$. Since $V_1$ may have any length, this proves LOWCAP ([[S44260]]) on a class of lists of unbounded length: near-symmetric terms plus a spread tail. The previous results were near-symmetric lists ([[S46460]]) and near-symmetric lists plus one arbitrary term ([[S46462]]).

Proof: [[S46464]] at $J=\lfloor n/240\rfloor$, $r=8J\le n/30$ gives $\mathrm{cap}_{V_1+V_2}\le\big(2^4\cdot2^{-D(\rho\|1-F)n}+2\mathcal S(k)F^n\big)/\mu(U_r,V_2)$. The entropy term has $D(\rho\|1-F)\ge D(\frac1{30}\|1-F)>0.10238$. The list term has $\mathcal S(k)\le\mathcal S(w)\le2^{(\beta-\eta)n}$, since $k\le w$. And $\mu\ge\frac12$ by [[S47340]]. The binding constraint is the rank-extent factor $\mathcal S(k)$ of S46464, not the gap. NORM-BASED.

## History

- 2026-12-09 created by the S46463 claim, run 129 (PR 216).
