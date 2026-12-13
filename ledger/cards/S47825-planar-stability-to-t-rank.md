---
id: S47825
aliases: [S47825]
kind: theorem
title: "Planar stability gives exponential T rank at error 2^(-m) and superpolynomial fixed-error rank"
status: refereed
priority: normal
date: 2026-12-13
round: attacks/S44741-arithmetic-tensor-geometry
uses: [S0001, S0040, S47824, S41577, S4550, S41581, S41584]
assumes: [S47823]
concludes: [S41583, S44741, S41800, S43620]
related: [S47827, S47908]
proofs: [attacks/S44741-arithmetic-tensor-geometry/README.md, attacks/S44741-arithmetic-tensor-geometry/README.md#sources]
referees: [attacks/auto-S41800-projector-chain/referees.md#01-referee-s47825, attacks/auto-S41800-projector-chain/referees.md#02-referee-s47825]
tags: [approximate-rank, asymptotic-spectrum, T-state, lower-bound, reduction]
statement_sha: d2a23073c26df300
---

## Statement

Assume [[S47823]]. Then
$$\liminf_{m\to\infty} m^{-1}\log_2\chi_{2^{-m}}(T^{\otimes m})\ge1/448.$$
For every $K>0$ and $0<\delta\le1/4$, $\chi_\delta(T^{\otimes m})\ge m^K$ for all sufficiently large $m$. In particular [[S41583]], [[S44741]], [[S41800]] and [[S43620]] follow.

## Description

Section 5. Use the seven-T CCZ circuit with [[S41577]] to transfer [[S47824]]. The finite prefix in [[S41583]] follows from [[S4550]] with $B=2$. Apply [[S41584]] for the fixed-error conclusion. This implication is independent of Liu's December error reduction.

## Evidence

[Proof and source references](../../attacks/S44741-arithmetic-tensor-geometry/README.md)

## History

- 2026-12-13 Author proof of the implication. Independent review pending.
- 2026-12-13 refereed twice by fresh-context referees, both Correct (`attacks/auto-S41800-projector-chain/referees.md#01-referee-s47825`, `attacks/auto-S41800-projector-chain/referees.md#02-referee-s47825`), as the rule for a card that concludes [[S41800]] requires. Each checked every card in `concludes` literally: [[S41583]] with $B=2$ and $c'=\min(1/449,1/m_0)$ ($B=1$ would fail at $m=1$), [[S44741]], [[S41800]] at $\delta=\frac14$, [[S43620]]. The implication is refereed; the hypothesis [[S47823]] is open.
