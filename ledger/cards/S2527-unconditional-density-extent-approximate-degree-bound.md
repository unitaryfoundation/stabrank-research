---
id: S2527
aliases: [S2527]
kind: proposition
title: unconditional density-extent approximate degree bound via Sinha-Lovitz rank-extent inequality
status: refereed
priority: normal
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S1700]
assumes: []
concludes: []
related: [S1421, S1425, S1483, S1702, S1703, S1704, S2526]
proofs: [attacks/round31-argon/12-approx-degree-feature-clustering.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)"]
referees: [attacks/round37-referee/referee-R26.md]
superseded_by:
tags: [approximate-degree, extent, coefficients, Sinha-Lovitz, round31]
lean:
statement_sha: f4884f4fa1f08fd3
---

## Statement

Let $f:\mathbb F_2^n\to\{0,1\}$ have stabilizer rank $\chi(f)=k\ge1$ and density $\delta(f)=|f^{-1}(1)|2^{-n}$, and let $L_\mu(f)$ be the infimum of $\sum_i|\alpha_i|2^{-\mathrm{codim}(A_i)/2}$ over all decompositions $f=\sum_i\alpha_i s_i$ into unnormalised stabilizer states $s_i=\mathbf 1_{A_i}\tau_i$. Then
$$L_\mu(f)\le\sqrt{\delta(f)}\,2^{6\sqrt{k\log_2(2k)}},$$
and for every $\epsilon\in(0,1/2)$,
$$\deg_\epsilon(f)\le\frac{404 L_\mu(f)}{\epsilon}\left(2\log_2\frac{101 L_\mu(f)}{\epsilon}+1\right).$$

## Description

Direct substitution of the Sinha-Lovitz stabilizer rank-extent inequality $\xi(\hat f)\le 2^{12\sqrt{k\log_2(2k)}}$ (arXiv:2610.06819, Corollary 3.6) into the identity $L_\mu(f)=2^{-n/2}\Lambda_S(|f\rangle)=\sqrt{\delta(f)\xi(\hat f)}$ and the measure-weighted coefficient-mass law [[S1700]]. Because [[S1700]] depends only on $L_\mu$ and not on the number of stabilizer terms $M\le(2k)^{4r}2^{\lfloor k/r\rfloor+1}$ in the extent-attaining decomposition, the substitution is valid unconditionally. For constant-density targets such as $\mathrm{MOD}_3$ ($t^{(n)}_{3,0}$), the resulting degree bound $2^{O(\sqrt{k\log k})}$ is weaker than [[S1421]]'s $O(k\log k)$, because by [[S1702]] $L_\mu(t^{(n)}_{3,0})\ge\delta_0(\sqrt6-\sqrt2)^n$ is genuinely exponential in $n$ (and combining $L_\mu(f)\le\sqrt{\delta(f)}2^{6\sqrt{k\log_2(2k)}}$ with [[S1702]] directly yields $\chi(t^{(n)}_{3,0})=\Omega(n^2/\log n)$ without Smolensky).

## Evidence

`attacks/round31-argon/12-approx-degree-feature-clustering.md` Section 1, Proposition 1.1.

## History

- 2026-10-22 created in round 31 by agent 12.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R26.md`): Minor. Corollary 3.6 gives the mass bound, S1700 the degree bound. Negative right side at tiny density needs $\deg0=-\infty$. S2301 is missing from `uses`. |
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
