---
id: S43108
aliases: [S43108]
kind: conjecture
title: Conj SRE_5 - the stabilizer Renyi moment is polynomial in the rank with degree 5, Psi_2(f) >= A^(-1) chi(f)^(-5)
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S43105-degree-thresholds
uses: [S0001, S41400]
related: [S43105, S42221, S42219, S43106, S41480, S43020]
proofs: []
referees: []
superseded_by:
tags: [stabilizer-renyi, pauli-spectrum, conjecture, open]
lean:
statement_sha: b4d4fd2ee7ac0a26
---

## Statement

There is a constant $A\ge1$ such that every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$, for every $n\ge1$, satisfies $\Psi_2(|f\rangle)\ge A^{-1}\chi(|f\rangle)^{-5}$, with $\Psi_2$ the second stabilizer Renyi moment of [[S41400]] and $\chi$ the stabilizer rank of [[S0001]].

## Description

A positive answer gives the goal [[S43105]] ([[S43109]]): $c_T\ge\log_2(4/3)/5=0.0830$. Degree $C$ gives $c_T\ge\log_2(4/3)/C$, which reaches $0.07$ exactly when $C\le5.929$; 5 is the largest integer degree. It is the degree-5 case of the question [[S42221]] and strengthens [[S42219]] (degree 29).

Where it sits:
- **Lower floor.** Every admissible degree is at least $\log_2(686/65)=3.3997$, by the rank-2 calibration family of [[S41480]](2) ($\Psi_2$ is multiplicative). The window is $[3.3997,5.929]$.
- **Relation to FID_3.** No implication between it and FID_3 [[S43106]] is known in either direction.
  - Through $\Psi_2\ge F^4$ ([[S41400]](4)), a fidelity bound of degree $D$ gives Renyi degree $4D$. So FID_3 gives degree 12, and degree $5/4$ would be needed. That degree is probably below the fidelity floor; see [[S43106]].
  - In the other direction a fidelity degree follows only through the inexplicit inverse theorem [[S43020]].

## Evidence

`attacks/auto-S43105-degree-thresholds/README.md#01-thresholds`.

## History

- 2026-12-02 stated by agent D (claim S43105, PR 104).
