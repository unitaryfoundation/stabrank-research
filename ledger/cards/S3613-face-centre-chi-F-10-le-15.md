---
id: S3613
aliases: [S3613]
kind: theorem
title: chi(F^10) <= 15 for the face-centre state (stabrank repository certificate, rate log2(15)/10 = 0.3907)
status: refereed
priority: archived
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S3611]
assumes: []
concludes: []
related: [S3612, S3614]
proofs: [attacks/round33-xenon/data/face-centre/qubit_T-m10-upper-15.json, "literature: stabrank repository, bounds/qubit_T-m10-upper-15.json, S. Bevins, commit eb02bf3 of 2026-10-12, merged 2026-10-15 (PR 163)"]
referees: [attacks/round37-referee/referee-R27.md]
superseded_by:
tags: [literature, face-centre, upper-bound, certificate, round33, xenon]
statement_sha: 9cb0dfed8ba8484c
---

## Statement

$\chi(F^{\otimes10})\le15$. Consequently $c_F\le\log_2(15)/10\approx0.3907$ by submultiplicativity, below the QPG value $\log_2(3)/4\approx0.3963$ but above Bevins's $3/8$ (S3612).

## Description

An explicit 15-term stabilizer decomposition of ten copies of the face-centre state, submitted to the public stabrank challenge repository as a machine-checkable certificate (schema 0.1: each term a stabilizer state given by an affine subspace, generator matrix and phase data) and merged on 2026-10-15. It is a finite-block record, not an exponent record: $15^{1/10}$ is worse than the $8^{1/8}$ of S3612. Not re-verified in this repository, because the certificate uses the sibling repository's witness schema and checker; the file is copied here for reference. By S3614 it cannot be converted into a bound for $T$ by a single postselected Clifford map.

## Evidence

attacks/round33-xenon/data/face-centre/qubit_T-m10-upper-15.json (copied certificate); sibling repository `../stabrank`, `git log eb02bf3`.

## History

- 2026-10-27 created in round 33 (xenon) as a literature card.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R27.md`): Correct. Certificate decoded into 15 words over $\{a,b,c\}$; the identity for $v^{\otimes5}$ checked by hand on all 32 monomials; $L(v)\propto F^{\otimes2}$ checked. Numerics of the three rates check. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
