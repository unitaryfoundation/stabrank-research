---
id: S3615
aliases: [S3615]
kind: computation
title: over the 540 block-symmetric stabilizer states at 8 and 10 qubits, no stabilizer state is shared between optimal E- and O-decompositions - joint rank 13 = 7 + 6 at n = 8 (restricted), 18 = 9 + 9 at n = 10
status: proved
priority: archived
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S0001, S3601]
assumes: []
concludes: []
related: [S1661, S0006, S3602]
proofs: [attacks/round33-xenon/data/crossletters/README.md, attacks/round33-xenon/01-hword-dictionaries.md#7-cross-parity-sharing-at-8-and-10-qubits-s3615-external]
referees: []
superseded_by:
tags: [computation, T-state, cat-state, symmetric-letters, MILP, archived-route, round33, xenon]
statement_sha: 78dbeb3cf759923b
---

## Statement

Let $\mathcal L_8$ be the set of stabilizer states on $8$ qubits invariant under $S_4\times S_4$ (two blocks of four qubits) and $\mathcal L_{10}$ the set invariant under $S_5\times S_5$; each has exactly $540=18^2$ elements ($324$ products of the $18$ symmetric block letters and $216$ non-product states). Over $\mathcal L_8$: the least number of states whose span contains $E_8$ is $7$ ($124$ optimal supports, $14$ orbits, enumeration complete) and for $O_8$ it is $6$ ($2$ supports); every optimal $E_8$-support is disjoint from every optimal $O_8$-support; and the least number of states from the union of all optimal supports ($108$ states) whose span contains $T^{\otimes8}$ is $13=7+6$. Over $\mathcal L_{10}$: $E_{10}$ and $O_{10}$ each need exactly $9$ states, with unique and disjoint optimal supports, so the least number of states from their union whose span contains $T^{\otimes10}$ is $18=9+9$.

## Description

By S3601 a decomposition of $T^{\otimes n}$ can beat $\chi(E_n)+\chi(O_n)$ only through stabilizer states used by both parity parts. The sibling repository (branch `cross-letter-census`, 2026-10-15/16) enumerated the block-symmetric stabilizer states at $n=8,10$ (`census.py`), computed the ranks of $E_n$ and $O_n$ over them by exact MILP with the Galois two-target form, enumerated all optimal supports with no-good cuts (`eo_enum.py`), tested every pair of optimal supports for overlap (`joint.py`) and re-solved the joint problem restricted to the letters any optimal support uses (`rank_ilp.py`). No shared letter occurred. The joint MILP over the full 540 letters at $n=8$ stopped at incumbent 21 with dual bound 9, and the larger closures (all local-Clifford images, block re-partitions; 3000 to 66000 letters) produced no incumbent at all, so sharing within those sets is open but was not found. For comparison: product words alone give 15 at $n=8$ and 18 at $n=10$; the known values are $\chi(T^{\otimes8})\le12$ and $\chi(T^{\otimes10})\le18$ (not improved); the $E_{10}$ support is a 9-term decomposition of $\mathrm{cat}_{10}$ made only of non-product letters, reproducing QPG's 9. Note $E_8$ needs 7 but $O_8$ only 6 over the same symmetric set although they are Clifford-equivalent: the equivalence $K_0=XS^\dagger$ breaks the block symmetry. Not re-run here; code, logs and census JSONs are copied under `data/crossletters/`. Archived: the one $T$-specific mechanism that could have let a word dictionary beat $\chi(E)+\chi(O)$ was looked for and not found.

## Evidence

attacks/round33-xenon/data/crossletters/README.md (tables "Ranks", support enumeration, overlap search); attacks/round33-xenon/data/crossletters/results/census_8.log, census_10.log, census_8.json, census_10.json; attacks/round33-xenon/data/wiki-page-2026-10-16.md, Section 8.5.

## History

- 2026-10-27 created in round 33 (xenon) from the sibling repository's census of 2026-10-15/16 (not re-run here).
