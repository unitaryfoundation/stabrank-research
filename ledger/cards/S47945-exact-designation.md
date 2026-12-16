---
id: S47945
aliases: [S47945]
kind: lemma
title: "Using all selected marks with a quadratic loss in the band width"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47938, S47939, S47940]
assumes: []
concludes: []
related: [S47941]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/TILTS.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/tilts.json]
referees: []
superseded_by:
tags: [T-state, code, partial-swap, approximate-rank]
statement_sha: 0de27300aa247538
---

## Statement

In the matched code of [[S47938]], suppose $j$ marks are one on each side, $T_0=N-j$ is linear in the code length and $a$ left blocks vanish. On a fixed band $0<l\le25a/T_0\le u<1$ select $\lceil\theta a\rceil$ of those blocks by [[S47939]], with $0<\theta<1$. Designate the partners of all $25\lceil\theta a\rceil$ marks of these blocks. For a nonnegative summand, its conditional expectation given equality is bounded, up to a polynomial, by the expectation under independent designation with probability $e=\theta(l+u)/2$, weighted by
$$
 2^{-ra+rD/(25\theta)+\epsilon T_0},\qquad
 \epsilon=\frac{14427}{10000}
 \frac{\theta^2(u-l)^2}{8\min_{s\in\{l,u\}}\theta s(1-\theta s)}.
$$
Here $D$ counts independent designations and $r$ is any fixed real number. One may use a finite decreasing list of return fractions terminating at zero with the shortfall multipliers in TILTS.md.

## Description

Condition on the exact number of positions. The exponent of the binomial probability is a binary relative entropy, whose first derivative at the band center vanishes. The tilt involving $r$ is bounded on that event. Select the first feasible return level before revealing the remaining bijection. The missed preceding level gives its own counting multiplier as in [[S47940]].

## Evidence

Sections 1–3 of TILTS.md prove the comparison. Section 4 gives the two polynomials when the cover has four steps.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
