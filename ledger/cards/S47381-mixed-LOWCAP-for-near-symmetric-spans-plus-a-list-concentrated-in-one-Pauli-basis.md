---
id: S47381
aliases: [S47381]
kind: theorem
title: Mixed LOWCAP for a tail concentrated in one Pauli basis - a span of near-symmetric stabilizer states of any length plus a list with total Z-support dimension at most delta n < 0.1023 n and 12 sqrt(w log2 2w) <= (beta - delta - eta) n captures at most 2^6 2^(-min(0.1023 - delta, eta) n) of T^n
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-concentrated-states
uses: [S46460, S46464, S47380]
assumes: []
concludes: []
related: [S46465, S46466, S44260, S46462, S46463]
proofs: [attacks/auto-S46463-concentrated-states/README.md#02-proof-one-basis-concentrated]
referees: [attacks/auto-S46463-concentrated-states/referees.md#03-referee-s47380-s47381]
superseded_by:
tags: [capture, T-state, lower-bound, uncertainty-principle, NORM-BASED]
lean:
statement_sha: ac7a9fac7b02e037
---

## Statement

Let $F=\cos^2(\pi/8)$, $\beta=\log_2(1/F)$, $t_n=|T\rangle^{\otimes n}$, $\mathrm{cap}_V=\|P_Vt_n\|^2$, and let the defect be as in [[S46460]]. Let $\ell_Z$ be as in [[S47380]]. Let $n\ge300$, $0<\delta<0.1023$ and $\eta>0$. Let $V_1$ be spanned by any number of stabilizer states of defect at most $\lfloor n/240\rfloor$. Let $V_2$ be spanned by stabilizer states $s_1,\dots,s_k$, $k\ge1$, with $\sum_j\ell_Z(s_j)\le\delta n$ and $12\sqrt{w\log_2(2w)}\le(\beta-\delta-\eta)n$, where $w=\sum_j2^{\ell_Z(s_j)}$. Then
$$\mathrm{cap}_{V_1+V_2}\ \le\ 2^6\cdot2^{-\min(0.1023-\delta,\,\eta)\,n}.$$
The same holds with $Z$ replaced by $X$ or by $Y$.

## Description

A case of mixed LOWCAP ([[S46465]]): a near-symmetric span of any length plus a tail concentrated in one Pauli basis. [[S46466]](3) proved this only for $V_1\subseteq H^Z_r$. By [[S46460]](1), a near-symmetric span lies in $U_r$ but in general in no single $H^\sigma_r$.

Proof: [[S46464]] at $J=\lfloor n/240\rfloor$, $r=8J\le n/30$. Its hypotheses hold for $n\ge300$, and $D(\frac1{30}\|1-F)>0.1023$. The gap is $\mu\ge2^{-\delta n-1}$ by [[S47380]](2), since $2\theta+2\epsilon_0\le2^{3-0.289n}\le2^{-\delta n-1}$. And $\mathcal S(k)\le\mathcal B(w)\le2^{(\beta-\delta-\eta)n}$ since $k\le w$. So $\mathrm{cap}\le2^{\delta n+1}\big(2^4\cdot2^{-0.1023n}+2\cdot2^{-(\delta+\eta)n}\big)$. NORM-BASED.

## History

- 2026-12-09 created by the S46463 concentrated-states claim, run 131 (PR 217).
- 2026-12-09 refereed Correct by a fresh-context referee (`03-referee-S47380-S47381.md`). The referee recomputed $h(1/30)=0.210843$ and $D(\frac1{30}\|1-F)=0.102375$, checked the S46464 hypotheses at $n\ge300$, and found the constant $36\le2^6$. Its wording fix (cite the value of $D$ directly, not another PR's check) is applied in the proof file.
