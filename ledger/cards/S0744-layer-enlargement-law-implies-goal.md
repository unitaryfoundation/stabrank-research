---
id: S0744
aliases: [S0744]
kind: theorem
title: reduction - the layer enlargement law S0745 implies the super-quadratic goal S0023
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004, S0740, S0303]
assumes: [S0745]
concludes: [S0023]
related: [S0111, S0587, S0112, S0741, S0747, S0749, S0626]
proofs: [attacks/round29-depth/07-target-lever.md]
referees: [attacks/round29-depth/10-referee-07.md, attacks/round36-referee/referee-N56.md]
superseded_by:
tags: [reduction, exchange, relaxed, Dicke]
statement_sha: 14c333040dab5ece
---

## Statement

If [[S0745]] has a positive answer with parameters $(k,C,\delta)$, $k\delta>3C$, then there is $c=c(k,C,\delta)>0$ with $\chi(D^n_k)\ge c\,n^{k\delta/C-1}$ for all large $n$. Hence for every $\epsilon$ with $0<\epsilon<k\delta/C-3$: $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$, and $\chi(T^{\otimes m})=\Omega(m^{2+\epsilon})$, i.e. [[S0023]].

## Description

Route 07 of round 29, Cor 0.2 and Cor 4.3 (the $(n\chi)^C$ variant, proof in §8). Apply [[S0740]] at $T=T_n$: $(n\chi)^C\ge(\binom nk-D_{k-1}(n))/D_k(T_n)\ge n^{k\delta}/c_k$, since $D_k(T_n)\le(T_n+1)^k$ and $\binom nk-D_{k-1}(n)\ge\frac12(n/k)^k$ for large $n$. Then the transfer at a fixed layer, [[S0303]].

Compared with [[S0111]]/[[S0587]] and route 01's general-$k$ reduction, the hypothesis drops rank-attainment. It allows polynomially many extra low pieces and arbitrarily many extra high pieces. The price is a larger layer, $k>3C/\delta$: the $(n\chi)^C$ form loses one power of $n$ per $C$. The barrier [[S0381]] has a relaxed analogue ([[S0743]](1)). The perturbations behind it cost only $+M$ dimensions, so the relaxed worst case is the relaxed depth of lattice vectors. That quantity is not $A(M)$, and whether it is small is [[S0746]].

## Evidence

`attacks/round29-depth/07-target-lever.md` §0 Corollary 0.2 and Remark (a), §4 Corollary 4.3, §8 proof of S0744.

## History

- 2026-10-10 created in round 29 route 07.
- 2026-10-10 refereed by round 29 route 10 (fixes applied before first build): Statement's $\epsilon$ clause made "for every $\epsilon<k\delta/C-3$"; S0381 sentence corrected.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N56.md`): Minor. S0740 at $T_n$, constants and S0303 all check. S0745 does not say the low coefficients lie in $\mathbb Q(i)$, which S0740 assumes; repaired in one line, since low coefficients never enter. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
