---
id: S42082
aliases: [S42082]
kind: proposition
title: converse dictionary - chi_delta(T^n) <= n^beta for large n gives chi_(2^(-Ak))(T^k) <= 2^(kappa sqrt k) for every kappa > beta sqrt(2 A log2 15)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41583-oai26-price-robustness
uses: [S0001, S0040, S41581]
assumes: []
concludes: []
related: [S42080, S42081, S41583]
proofs: [attacks/auto-S41583-oai26-price-robustness/01-wte-dictionary.md]
referees: [attacks/auto-S41583-oai26-price-robustness/05-referee-S42082.md]
superseded_by:
tags: [T-state, approximate-rank, error-reduction, barrier, auto-S41583]
lean:
statement_sha: cf644ed3fbf2c5ea
---

## Statement

Let $A>0$, $\beta\ge0$ and $0<\delta\le\frac14$, and suppose that $\chi_\delta(T^{\otimes n})\le n^\beta$ for all sufficiently large $n$. Then for every $\kappa>\beta\sqrt{2A\log_215}$ there is $k_0$ with $\chi_{2^{-Ak}}(T^{\otimes k})\le2^{\kappa\sqrt k}$ for all $k\ge k_0$.

## Description

Proof (Theorem B of the proof file). For $k\ge2$ take $\ell=\lceil\sqrt{2(Ak+1)/\log_215}\,\rceil$. Then the error of [[S41581]] satisfies $\delta_\ell<2^{1-\frac12\ell^2\log_215}\le2^{-Ak}$, so $\chi_{2^{-Ak}}(T^{\otimes k})\le\chi_{\delta_\ell}(T^{\otimes k})\le2\chi_\delta(T^{\otimes15^\ell k})\le2(15^\ell k)^\beta$, and $\log_2(15^\ell k)=\sqrt{2A\log_215\,k}\,(1+o(1))$.

Together with [[S42081]] it says that the polynomial exponent of $\chi_\delta(T^{\otimes n})$ at constant error and the square-root rate of $\chi_{2^{-Ak}}(T^{\otimes k})$ determine each other up to the factor $\sqrt{2A\log_215}$: with $\beta^\pm$ the lower and upper exponents and $\kappa_A^\pm$ the lower and upper rates, $\beta^-\ge\kappa_A^-/\sqrt{2A\log_215}$ and $\kappa_A^+\le\sqrt{2A\log_215}\,\beta^+$. It is the quantitative form of the contrapositive noted in the Description of [[S41581]].

Use as a barrier: if $\chi_\delta(T^{\otimes n})=n^{2+o(1)}$, then no lower bound of the form $2^{c\sqrt{Ak}}$ with $c>2\sqrt{2\log_215}$ holds at error $2^{-Ak}$, so the threshold in [[S42080]] cannot be lowered while it still implies [[S41800]] through [[S41581]].

## Evidence

`attacks/auto-S41583-oai26-price-robustness/01-wte-dictionary.md`, Theorem B.

## History

- 2026-12-02 created and proved by agent B (pull request 18). Not refereed.
- 2026-12-02 referee (`attacks/auto-S41583-oai26-price-robustness/05-referee-S42082.md`, fresh-context subagent): Correct. Status set to refereed.
