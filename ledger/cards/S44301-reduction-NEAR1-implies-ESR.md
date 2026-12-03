---
id: S44301
aliases: [S44301]
kind: theorem
title: reduction - NEAR1 (S44300) implies ESR (S43620) by a descent with a moving Pauli-projected target
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43620-symmetric-esr
uses: [S0040, S43381]
assumes: [S44300]
concludes: [S43620]
related: [S43380, S43622]
proofs: [attacks/auto-S43620-symmetric-esr/README.md#02-near-one-descent]
referees: [attacks/auto-S43620-symmetric-esr/referees.md#04-referee-s44301]
superseded_by:
tags: [approximate-rank, capture, reduction, T-state]
lean:
statement_sha: 038b2d5c01578de8
---

## Statement

Suppose Conjecture NEAR1 ([[S44300]]) holds with constants $\epsilon$ and $c_0$. Then for every $0<c\le c_0$, every $0<\epsilon'<\epsilon$ and all sufficiently large $m$, $\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon'}$ with $\delta_m=2^{-cm/2-1}$. In particular Conjecture ESR ([[S43620]]) holds, with $c=\min(c_0,\frac12\log_2(1/\cos^2\frac\pi8))$.

## Description

**Proof** (`attacks/auto-S43620-symmetric-esr/README.md#02-near-one-descent`).

1. Start from a list within $\delta_m$ of $v=T^{\otimes m}$, with target $x_0=v$.
2. Each step applies NEAR1 and replaces the target by $x_{j+1}=Q_gx_j$ and the list by its projection $Q_gL_j$. The projection is Lemma 1 of the proof of [[S43381]]. It removes the $f_g\ge m^{1+\epsilon}$ terms fixed by $g$.
3. The absolute error never grows, because $Q_gP_Vx\in Q_gV$. The target keeps at least a quarter of its mass per step.
4. So the hypothesis of NEAR1 holds for $\lfloor cm/2\rfloor$ steps, and the list is still nonempty after them.
5. The list therefore had more than $(\frac{cm}2-1)m^{1+\epsilon}>m^{2+\epsilon'}$ terms.

The moving target is what separates this from [[S43381]]: there the mass cost depends on the list, here only on $x$ and $g$.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent C (claim S43620, PR 135).
- 2026-12-03 refereed: Correct (`04-referee-S44301.md`), with no required fixes. The referee noted that NEAR1 can hold only with $c_0<\theta$. Taking $g_i=-X_i$ on every qubit gives a projected target captured by one term, with mass $2^{-\theta m}$. That note was added to the remarks file.
