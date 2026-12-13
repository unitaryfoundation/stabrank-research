---
id: S47908
aliases: [S47908]
kind: theorem
title: "Quantitative planar stability gives approximate T rank 2^(0.01455 m) at every error o(2^(-0.0254375 m)/m), hence TE (S41583) and E_2 (S44741)"
status: refereed
priority: normal
date: 2026-12-13
round: attacks/auto-S41800-projector-chain
uses: [S0001, S0040, S47906, S47907, S4550]
assumes: [S47901]
concludes: [S41583, S44741]
related: [S47825, S47911, S41584]
proofs: [attacks/auto-S41800-projector-chain/projector-paper.tex, attacks/auto-S41800-projector-chain/README.md]
referees: [attacks/auto-S41800-projector-chain/referees.md#05-referee-s47908, attacks/auto-S41800-projector-chain/referees.md#06-referee-s47908]
superseded_by:
tags: [approximate-rank, asymptotic-spectrum, T-state, lower-bound, reduction, planar-stability]
statement_sha: 2a37f13943f69d38
---

## Statement

Assume a positive answer to [[S47901]]. Let $\delta_m\ge0$ be a sequence with $\delta_m=o(2^{-0.0254375m}/m)$. Then
$$\liminf_{m\to\infty}\frac{\log_2\chi_{\delta_m}(T^{\otimes m})}{m}\ \ge\ 0.01455 .$$
In particular [[S41583]] and [[S44741]] hold.

## Description

The $T$ part of the manuscript's first theorem. With $M=\lfloor m/4\rfloor$, [[S47907]] gives $\chi_{\delta_m}(T^{\otimes m})\ge\chi_{\delta_m}(c_M)$. Put $\epsilon_k=\max\{\delta_m:4k\le m\le4k+3\}$; then $\epsilon_k=o(2^{-0.10175k}/k)$ because $0.10175k\le0.0254375m$ and $k\le m/4$ for these $m$, so [[S47906]] applies to the sequence $\epsilon_k$ and $\chi_{\delta_m}(c_M)\ge\chi_{\epsilon_M}(c_M)$; the rate is $0.0582/4$. The errors $2^{-m/6}$, $2^{-m}$, $2^{-2m}$ and $2^{-m^2}$ are all admissible.

[[S41583]]: take $B=2$. For $m\ge m_0$ the rate gives $\chi_{2^{-2m}}(T^{\otimes m})\ge2^{m/69}$. For every $m\ge1$ the squared distance from $T^{\otimes m}$ to a stabilizer line is $1-\cos^{2m}(\pi/8)>2^{-4m}$ by [[S4550]] at $\ell=m$, so $\chi_{2^{-2m}}(T^{\otimes m})\ge2$; any $c'\le\min(1/69,1/m_0)$ then works for every $m$. [[S44741]]: $\chi_{2^{-m^2}}(T^{\otimes m})\ge\chi_{2^{-m}}(T^{\otimes m})\ge2^{m/69}\ge m^3$ for large $m$.

Compared with [[S47825]]: rate $0.01455$ against $1/448\approx0.0022$, and error $2^{-0.0255m}$ against $2^{-m}$, from the stronger input. The superpolynomial fixed-error consequence through [[S41584]] follows from the conclusion [[S41583]] as it does there; the exponential fixed-error bound is [[S47911]].

## Evidence

`attacks/auto-S41800-projector-chain/projector-paper.tex`, first theorem and the first part of Section 4. The finite-prefix step is the one of `attacks/S44741-arithmetic-tensor-geometry/README.md`, Section 5; `attacks/auto-S41800-projector-chain/README.md`, Section 1, records where each part is proved.

## History

- 2026-12-13 carded from the projector version.
- 2026-12-13 refereed twice by fresh-context referees, both Correct (`attacks/auto-S41800-projector-chain/referees.md#05-referee-s47908`, `attacks/auto-S41800-projector-chain/referees.md#06-referee-s47908`), with [[S47906]] taken as stated. Both checked [[S41583]] literally ($B=2$, $c'=\min(1/69,1/m_0)$, every $m\ge1$) and [[S44741]]. The sequence $\epsilon_k$ was added to the Description at their remark. The implication is refereed; the hypothesis [[S47901]] is open.
