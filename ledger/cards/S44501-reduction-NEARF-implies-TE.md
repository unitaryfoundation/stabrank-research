---
id: S44501
aliases: [S44501]
kind: theorem
title: reduction - NEARF (S44500) implies TE (S41583) by a fractional descent with a moving Pauli-projected target
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S41583-fractional-near-descent
uses: [S0040, S43381]
assumes: [S44500]
concludes: [S41583]
related: [S41584, S43380]
proofs: [attacks/auto-S41583-fractional-near-descent/README.md#01-nearf-implies-te]
referees: [attacks/auto-S41583-fractional-near-descent/referees.md#02-referee-s44501]
superseded_by:
tags: [approximate-rank, capture, reduction, T-state]
lean:
statement_sha: 10b1e662cc34512d
---

## Statement

Suppose Conjecture NEARF ([[S44500]]) holds with constants $\alpha,c_0,c_1$. Let $0<c\le c_0$, $\lambda=\log_2\frac1{1-\alpha}$ and $0<c''<\min(c_1,\frac{\lambda c}2)$. Then $\chi_{\delta_m}(T^{\otimes m})\ge2^{c''m}$ for all sufficiently large $m$, where $\delta_m=2^{-cm/2-1}$. Consequently Conjecture TE ([[S41583]]) holds: there are $B,c'>0$ with $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$.

## Description

**Proof** (`attacks/auto-S41583-fractional-near-descent/README.md#01-nearf-implies-te`).

1. Start from a list within $\delta_m$ of $v=T^{\otimes m}$ with at most $2^{c_1m}$ terms, with target $x_0=v$.
2. Each step applies NEARF, sets $x_{j+1}=Q_gx_j$, and projects the list by Lemma 1 of the proof of [[S43381]]. This removes at least a fraction $\alpha$ of the terms.
3. The absolute error never grows, and the target keeps a quarter of its mass per step. So NEARF applies for $\lfloor cm/2\rfloor$ steps and the list stays nonempty.
4. Hence the list had at least $(1-\alpha)^{-\lfloor cm/2\rfloor}$ terms.
5. TE for all $m\ge1$ follows by monotonicity of $\chi_\delta$ in $\delta$ ([[S0040]]). For small $m$ use the positive distance from $T^{\otimes m}$ to single stabilizer states.

With [[S41584]] this gives a chain NEARF $\Rightarrow$ TE $\Rightarrow$ S41800.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent C (claim S41583, PR 140).
- 2026-12-03 refereed: Correct (`02-referee-S44501.md`), with no required fixes. The referee also observed that, by padding, the hypothesis NEARF already implies exponential approximate rank at constant error. This was recorded in [[S44500]] and in the proof file, Remark 3.
