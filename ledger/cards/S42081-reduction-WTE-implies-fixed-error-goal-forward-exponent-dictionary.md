---
id: S42081
aliases: [S42081]
kind: theorem
title: reduction - a square-root rate kappa at error 2^(-Ak) gives chi_delta(T^n) >= n^gamma for every gamma < kappa / sqrt(2 A log2 15), so WTE (S42080) implies S41800
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41583-oai26-price-robustness
uses: [S0001, S0040, S41577, S41581]
assumes: [S42080]
concludes: [S41800]
related: [S41583, S41584, S42082, S42083]
proofs: [attacks/auto-S41583-oai26-price-robustness/01-wte-dictionary.md]
referees: [attacks/auto-S41583-oai26-price-robustness/02-referee-S42081.md, attacks/auto-S41583-oai26-price-robustness/04-referee-S42081.md]
superseded_by:
tags: [reduction, T-state, lower-bound, approximate-rank, error-reduction, auto-S41583]
lean:
statement_sha: 7232ffc9cb63e395
---

## Statement

Let $A>0$, $\kappa\ge0$ and $0<\delta\le\frac14$, and suppose that $\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{\kappa\sqrt k}$ for all sufficiently large $k$. Then for every $\gamma<\kappa/\sqrt{2A\log_215}$ there is $n_0$ with $\chi_\delta(T^{\otimes n})\ge n^\gamma$ for all $n\ge n_0$. In particular [[S42080]] implies [[S41800]], at every $\delta\le\frac14$.

## Description

Proof (Theorem A of the proof file). For $\ell\ge1$ let $k_\ell=\lfloor(\frac12\ell^2\log_215-1)/A\rfloor$. Given $n$, take the largest $\ell$ with $15^\ell k_\ell\le n$ and put $k=k_\ell$. Monotonicity in the number of qubits ([[S41577]]), the error reduction [[S41581]] on $15^\ell k$ qubits, and the bound $\delta_\ell<2^{1-\frac12\ell^2\log_215}\le2^{-Ak}$ (valid for $k\ge2$) give $\chi_\delta(T^{\otimes n})\ge\frac12\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{\kappa\sqrt k-1}$. Maximality of $\ell$ gives $\log_2n\le\ell\log_215\,(1+o(1))$, while $\sqrt k\ge\ell\sqrt{\log_215/(2A)}\,(1-o(1))$.

It sharpens [[S41584]]: there TE's exponential rank at error $2^{-Bm}$ gives every polynomial; here rank $2^{C\sqrt k}$ already gives the exponent $C/\sqrt{2A\log_215}$, and the converse [[S42082]] shows that the constant cannot be improved through [[S41581]].

Not a new lower bound: no known result gives a positive square-root rate at exponentially small error.

## Evidence

`attacks/auto-S41583-oai26-price-robustness/01-wte-dictionary.md`, Lemma 1 and Theorem A.

## History

- 2026-12-02 created and proved by agent B (pull request 18). Not refereed.
- 2026-12-02 two independent fresh-context referees (`02-referee-S42081.md`, `04-referee-S42081.md` in the round directory): both Correct. Minor remark from both: the proof file states Theorem A through the liminf rate, the card with a fixed $\kappa$; the translation is immediate. Status set to refereed.
