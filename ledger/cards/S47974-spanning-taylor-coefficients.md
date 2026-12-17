---
id: S47974
aliases: [S47974]
kind: lemma
title: "Two ways to span the low Taylor coefficients of a qubit tensor power"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0300, S0330]
assumes: []
concludes: []
related: [S0335, S0362, S47972]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [spanning, upper-bound, exponent, symmetric, Dicke]
statement_sha: 7a842b77dd512386
---

## Statement

Let $J_n(v,m)$ be the span of the first $m+1$ coefficients of $(v+sw)^{\otimes n}$ at $s=0$ for any independent qubit vectors $v,w$. Take $m=\lfloor\alpha n\rfloor$, $0<\alpha<1$, and put $c=c_{\rm sym}$ ([[S0300]]). The limsup of $n^{-1}\log_2 S(J_n(v,m))$ is at most

* $\frac14\log_2(1+2r)-\alpha\log_2 r$ if $v$ is a stabilizer, for every $0<r<1$,
* $1/L+b+(c-b)L\alpha$ if $c_v\le b<c$, for every fixed positive integer $L<1/\alpha$.

The coefficient spaces of distinct lines $[v_i]$ at orders $m_i$ span $\mathrm{Sym}_n$ whenever $\sum_i(m_i+1)>n$.

## Description

At a stabilizer use the divisibility by $s$ of two coefficients of the five-output identity [[S0330]]. For the second estimate expand in blocks and keep only products with at most $m$ differences from the value at zero. All varying qubits carry the same variable, so each subset needs just one symmetric spanning set and one tensor power of $v$.

## Evidence

Sections 15.1–15.3. The spanning criterion is polynomial interpolation with multiplicities. The verifier checks the collected coefficients through 24 blocks and the composed map through 13 qubits.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
