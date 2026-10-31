---
id: S3601
aliases: [S3601]
kind: theorem
title: Galois parity splitting - stabilizer states span T^n iff they span both parity halves E_n and O_n; chi(T^n) is the spanning number of the plane span(E_n, O_n)
status: refereed
priority: normal
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S0001, S0002, S0300]
assumes: []
concludes: []
related: [S0016, S0018]
proofs: [attacks/round33-xenon/01-hword-dictionaries.md#2-galois-parity-splitting-s3601]
referees: [attacks/round33-xenon/02-referee-01.md, attacks/round36-referee/referee-N108.md]
superseded_by:
tags: [T-state, cat-state, Galois, parity, spanning-number, round33, xenon]
statement_sha: ba1e1209a709a9db
---

## Statement

Let $\omega=e^{i\pi/4}$, $E_n=\sum_{x\in\mathbb F_2^n,\ |x|\ \mathrm{even}}i^{|x|/2}|x\rangle$ and $O_n=\sum_{|x|\ \mathrm{odd}}i^{(|x|-1)/2}|x\rangle$, so that $T^{\otimes n}=(|0\rangle+\omega|1\rangle)^{\otimes n}=E_n+\omega O_n$ with $E_n,O_n\in\mathbb Z[i]^{2^n}$. For every finite set of stabilizer states $\phi_1,\dots,\phi_r$ on $n$ qubits,
$$T^{\otimes n}\in\mathrm{span}_{\mathbb C}(\phi_1,\dots,\phi_r)\iff E_n\in\mathrm{span}_{\mathbb C}(\phi_1,\dots,\phi_r)\ \text{and}\ O_n\in\mathrm{span}_{\mathbb C}(\phi_1,\dots,\phi_r).$$
Consequently $\chi(T^{\otimes n})=S(\Pi_n)$, the spanning number of the two-dimensional plane $\Pi_n=\mathrm{span}(E_n,O_n)$.

## Description

Every unnormalized stabilizer state has entries in $\{0,\pm1,\pm i\}$, and $\{1,\sqrt2\}$ is a $\mathbb Q(i)$-basis of $\mathbb Q(i,\omega)$; a linear system solvable over $\mathbb C$ is solvable over the field of its coefficients, and comparing the two $\mathbb Q(i)$-components of the solution splits the identity into one for $E_n$ and one for $O_n$. $E_n\propto|\mathrm{cat}_n\rangle$ (S0002) and $O_n=K_0E_n$ with $K_0=XS^\dagger$ on one qubit, so $\chi(E_n)=\chi(O_n)=\chi(\mathrm{cat}_n)$ and $\chi(\mathrm{cat}_n)+1\le\chi(T^{\otimes n})\le2\chi(\mathrm{cat}_n)$ (the lower bound is S0016). Why it matters: the irrational target $T^{\otimes n}$ is replaced by two Gaussian-integer targets, which makes exact integer-programming and exhaustive searches possible (all computations of this round use it), and it says that a decomposition can only beat $\chi(E_n)+\chi(O_n)$ through stabilizer states shared between the even and odd parts, which S3615 looks for. The Galois conjugation $\sqrt2\mapsto-\sqrt2$ is the Pauli $Z^{\otimes n}$ on $T^{\otimes n}$.

## Evidence

attacks/round33-xenon/01-hword-dictionaries.md, Section 2 (proof); attacks/round33-xenon/data/wiki-page-2026-10-16.md, Section 7.1 (source, including the 0.056 s proof of $\chi(T^{\otimes4})=4$ by projecting all 36720 four-qubit stabilizer states onto $\Pi_4^\perp$).

## History

- 2026-10-27 created in round 33 (xenon); statement and proof transcribed from the sibling repository's wiki page of 2026-10-16 (there called the Galois parity-splitting theorem for $|H\rangle$).
- 2026-10-27 refereed by an independent agent, attacks/round33-xenon/02-referee-01.md (Correct); status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N108.md`): Correct. Entries of rescaled stabilizer states lie in $\mathbb Z[i]$; solve over $K=\mathbb Q(i,\sqrt2)$ and compare $\{1,\sqrt2\}$-components. The spanning-number clause is then immediate from S0001 and S0300. |
