---
id: S48051
aliases: [S48051]
kind: theorem
title: "The approximate T sampling saving gains a factor of n to the power 0.459054689…"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: [S48043, S48050]
assumes: []
concludes: []
related: [S48042, S48044, S48049, S41670]
proofs: [attacks/auto-S48042-adaptive-sampling/BASIS.md, attacks/auto-S48042-adaptive-sampling/verify_basis.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: 5897e832ee2a1664
---

## Statement

With the notation of [[S48044]] put $\gamma=1-3\lambda/(2h_2'(u))=0.188582033\ldots$. For every fixed Euclidean error $0<\delta<1$,
$$
 \chi_\delta(T^{\otimes n})\le R_n(\delta)
 \le a(\xi^n-1)-\Omega_\delta(n^\gamma 2^{\sigma n}).
$$

## Description

NORM-BASED. Use [[S48050]] at a radius containing order $nL$ nonzero words, where $L$ is a power of two of order $\xi^n$. Positive definiteness bounds every even moment by the two-word moment. The leading exponent remains $\log_2\xi$.

## Evidence

BASIS.md, Section 2. The verifier checks the entropy root, the power of n and the exponential margin for the summed error.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
