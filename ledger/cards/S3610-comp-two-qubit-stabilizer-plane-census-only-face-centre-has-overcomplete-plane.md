---
id: S3610
aliases: [S3610]
kind: computation
title: two-qubit stabilizer plane census - planes hold 2, 3 or 6 rays; psi x psi lies in a plane with 3 rays only for the eight face-centre states; the pi/8 plane span(E_2, O_2) holds 2
status: refereed
priority: normal
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S0001, S3601]
assumes: []
concludes: []
related: [S3608, S3611, S3612]
proofs: [attacks/round33-xenon/scripts/overcomplete_plane_census.py, attacks/round33-xenon/logs/overcomplete_plane_census.log, attacks/round33-xenon/01-hword-dictionaries.md#6-two-qubit-plane-census-s3610-re-run-here, attacks/auto-S3610-referee-plane-census/plane_census_exact.py, attacks/auto-S3610-referee-plane-census/plane_census_exact.log]
referees: [attacks/auto-S3610-referee-plane-census/referees.md#01-referee-s3610]
superseded_by:
tags: [computation, two-qubit, stabilizer-geometry, face-centre, T-state, round33, xenon]
statement_sha: c60682f2a95ab629
---

## Statement

Among the two-dimensional subspaces of $\mathbb C^4$ spanned by pairs of the $60$ two-qubit stabilizer states there are $710$ distinct planes: $360$ contain exactly $2$ stabilizer rays, $320$ exactly $3$, and $30$ exactly $6$. The single-qubit non-stabilizer states $\psi$ for which $\psi\otimes\psi$ lies in a plane containing at least $3$ stabilizer rays are exactly the eight face-centre states, Bloch vectors $(\pm1,\pm1,\pm1)/\sqrt3$, each lying in exactly one such plane, which has exactly $3$ rays. The plane $\mathrm{span}(E_2,O_2)$ containing $T^{\otimes2}$ contains exactly $2$ stabilizer rays.

## Description

Computed here (2026-10-27): the 60 rays are the Clifford orbit of $|00\rangle$; for each pair the rays in the span are counted, and the symmetric rank-one vectors in each plane with at least three rays are solved for exactly (a linear symmetry condition and a quadratic determinant condition). This is the structural fact behind the whole round: Bevins's three-letter dictionary needs a plane $V\ni\psi^{\otimes2}$ with three stabilizer rays $a,b,a+b$, and such a plane exists only for the face-centre orbit. The reason, in words: the plane is spanned by Choi states $(\mathbb 1\otimes U^j)(|00\rangle+|11\rangle)$ of a single-qubit Clifford $U$ fixing $\psi$; an order-3 stabilizer ($SH$ for $F$) gives three of them, an order-2 stabilizer ($SX$ for $T$) gives only a basis. The 30 planes with 6 rays are the two-qubit analogues of the six-ray line (images of $\mathbb C^2\otimes|\phi\rangle$ under Cliffords) and contain no non-stabilizer product state $\psi\otimes\psi$. Consequence for $T$: every two-qubit dictionary for $T^{\otimes2}$ has at most 2 letters per block, so its exponent is at least $\log_2(2)/2=1/2$, worse than $\chi(T^{\otimes2})^{1/2}$; dictionaries for $T$ must use blocks of at least 4 qubits (S3602).

## Evidence

attacks/round33-xenon/logs/overcomplete_plane_census.log (output: rays 60; planes {2: 360, 3: 320, 6: 30}; eight Bloch vectors $(\pm0.57735,\pm0.57735,\pm0.57735)$ each in 1 plane; 2 rays in $\mathrm{span}(E_2,O_2)$; 3 rays in the face-centre plane); source claim attacks/round33-xenon/data/wiki-page-2026-10-16.md, Sections 2.2 and 6.1.

## History

- 2026-10-27 created in round 33 (xenon); independent re-computation by the coordinator of the sibling repository's exhaustive triple check of 2026-10-15.
- 2026-12-02 agent B (pull request 50): independent exact re-computation (`attacks/auto-S3610-referee-plane-census/plane_census_exact.py`, Dehaene-De Moor enumeration, arithmetic in $\mathbb Q(i,\sqrt3)$, log `plane_census_exact.log`) reproduces every number; fresh-context referee (`attacks/auto-S3610-referee-plane-census/referees.md#01-referee-s3610`): Correct (both scripts read line by line; clause (d) also proved by hand via the Galois splitting $\psi\otimes\psi=R+\sqrt3W$; clause (e) by hand). Antipodal face-centre states share their plane (4 planes, 3 rays each). Status set to refereed.
