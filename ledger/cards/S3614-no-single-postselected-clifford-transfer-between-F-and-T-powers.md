---
id: S3614
aliases: [S3614]
kind: lemma
title: no postselected Clifford map sends F^k to a multiple of T^m x stabilizer, or T^k to a multiple of F^m x stabilizer (Q(zeta_8) meets Q(zeta_12) in Q(i))
status: refereed
priority: normal
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S0001, S0300, S3611]
assumes: []
concludes: []
related: [S3612, S3613, S0302, S0304]
proofs: [attacks/round33-xenon/01-hword-dictionaries.md#8-the-face-centre-state-s3611s3614]
referees: [attacks/round33-xenon/02-referee-01.md]
superseded_by:
tags: [face-centre, T-state, Galois, transfer, barrier, round33, xenon]
statement_sha: 3d05f6aadef2451c
---

## Statement

Let $\mathcal M$ be any postselected map in the sense of S0300 (a composition of Clifford unitaries, tensoring with stabilizer states, Pauli projectors $(\mathbb 1\pm P)/2$ and computational-basis restrictions). Then for all $k\ge0$, $m\ge1$ and every stabilizer state $\sigma$ (possibly on zero qubits), $\mathcal M(F^{\otimes k})$ is not a nonzero scalar multiple of $T^{\otimes m}\otimes\sigma$, and $\mathcal M(T^{\otimes k})$ is not a nonzero scalar multiple of $F^{\otimes m}\otimes\sigma$.

## Description

Every such $\mathcal M$ is a scalar multiple of a matrix with entries in $\mathbb Q(i)$: a Clifford has columns $C|x\rangle=(CX^xC^\dagger)C|0\rangle$, a Pauli with phase in $\{\pm1,\pm i\}$ applied to one stabilizer state, which is a common scalar times a $\mathbb Z[i]$ vector; projectors, restrictions and tensoring with stabilizer states are $\mathbb Q(i)$-linear up to scalars. So ratios of entries of $\mathcal M(F^{\otimes k})$ lie in $\mathbb Q(\zeta_{12})$ and those of $\mathcal M(T^{\otimes k})$ in $\mathbb Q(\zeta_8)$, while a multiple of $T^{\otimes m}\otimes\sigma$ has two entries with ratio $\omega=\zeta_8\notin\mathbb Q(\zeta_{12})$ and a multiple of $F^{\otimes m}\otimes\sigma$ has two entries with ratio $(1+i)/(1+\sqrt3)$, which would put $\sqrt3$ into $\mathbb Q(\zeta_8)$; $\mathbb Q(\zeta_8)\cap\mathbb Q(\zeta_{12})=\mathbb Q(\zeta_4)=\mathbb Q(i)$. Consequences: neither Bevins's $c_F\le3/8$ (S3612) nor the 10-qubit certificate (S3613) transfers to $T$ by a gadget, and conversely no $T$ record transfers to $F$. The lemma says nothing about transfers through linear combinations of several postselected images: since $F^{\otimes n}$ is symmetric, $c_F\le c_{\mathrm{sym}}\le4c_T$ holds by S0302 and S0304, through a sum over Dicke layers. It also does not compare the exponents $c_F$ and $c_T$ in the other direction.

## Evidence

attacks/round33-xenon/01-hword-dictionaries.md, Section 8 (proof); attacks/round33-xenon/data/wiki-page-2026-10-16.md, Section 6.2 (the caveat that nothing transfers between the orbits, there stated via $\mathbb Q(\zeta_{12})\cap\mathbb Q(\zeta_8)=\mathbb Q(i)$).

## History

- 2026-10-27 created in round 33 (xenon); proof written by the coordinator.
- 2026-10-27 refereed by an independent agent, attacks/round33-xenon/02-referee-01.md (Correct); status set to refereed.
