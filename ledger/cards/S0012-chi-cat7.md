---
id: S0012
aliases: [S0012]
kind: computation
title: chi(cat_7)=6
status: refereed
date: 2026-09-17
round: attacks/round10-nonpauli
uses: [S0001, S0002]
proofs: [attacks/round10-nonpauli/README.md, writeup/tclass/note.tex]
referees: ["user: confirmed correct, 2026-10-02"]
tags: [T-state, cat, exact-values]
statement_sha: c5b6a5ed0bab091d
---

## Statement

$\chi(\mathrm{cat}_7)=6$.

## Description

QPG had $3\le\chi(\mathrm{cat}_7)\le6$. Lower bound by the cheap-Pauli vocabulary method in the 6-qubit picture: the rank-4 cheap set (140 signed Paulis) contains no stabilizer group; the rank-5 cheap set (1666) has exactly 1088 groups, giving vocabulary $V$; exhaustive search of rank-5 decompositions over $V$ (all $k/\kappa$ cases) is empty; cross-checked independently.

## Evidence

`attacks/round13-pairs/README.md`, logs in `attacks/round13-pairs/t7cls/`.

Correction (2026-11-19): the line above points at the $\nu(T^{\otimes7})$ computation of round 13, not at this one. The computation is round 10, section "$\chi(\mathrm{cat}_7)\ge5$ (2026-09-17)" and "Files of the $\chi(\mathrm{cat}_7)=6$ proof" of `attacks/round10-nonpauli/README.md`, which maps each step to its script and log:

- picture and symmetry: `attacks/round10-nonpauli/cat7_prep.py`, `attacks/round10-nonpauli/cat7_sym.py`, `attacks/round10-nonpauli/cat7_sym.log`;
- exact ranks of the 12 projected targets (3 classes rank 3, 4 rank 4, 5 rank $\ge5$): `attacks/round10-nonpauli/cat7_exact.py`, `attacks/round10-nonpauli/cat7_exact_par.py`, `attacks/round10-nonpauli/cat7_exact.log`, `attacks/round10-nonpauli/cat7_exact_p___Z__.log`, `attacks/round10-nonpauli/cat7_exact_p___X_X.log`, `attacks/round10-nonpauli/cat7_exact_p__X_XZ.log`, `attacks/round10-nonpauli/cat7_exact_p_X_X_X.log`, `attacks/round10-nonpauli/cat7_exact_m_X_X_X.log`, `attacks/round10-nonpauli/cat7_par_m___X_X.log`, `attacks/round10-nonpauli/cat7_par_p___XZ_.log`;
- rank 4: `attacks/round10-nonpauli/cat7_vocab.py`, `attacks/round10-nonpauli/cat7_rank4.py`, `attacks/round10-nonpauli/cat7_rank4.log`;
- vocabulary (1088): `attacks/round10-nonpauli/cat7_vocab_enum.py`, `attacks/round10-nonpauli/cat7_vocab_enum.log`;
- rank 5: `attacks/round10-nonpauli/cat7_rank5_V.py`, `attacks/round10-nonpauli/cat7_rank5_V.log`, `attacks/round10-nonpauli/cat7_rank5_gap.py`, `attacks/round10-nonpauli/cat7_rank5_gap.log`;
- shared code and checks: `attacks/round10-nonpauli/rank4lib.py`, `attacks/round10-nonpauli/cpp_levels.py`, `attacks/round10-nonpauli/build_s5.py`, `attacks/round10-nonpauli/validate_cpp5.py`, `attacks/round10-nonpauli/validate_cpp5.log`.

The C++ enumeration (`ProjectionLevels`) is on the unpushed `stabrank` branch `pauli-filter` (commits `5d31d3d`, `52b313c`, `3701faf`) in the local checkout `~/Documents/github/analytic_rank/stabrank`. All of it is double precision with tolerances $10^{-9}$ to $10^{-7}$; no exact-arithmetic certificate exists.

## History

- 2026-10-02 card created (seed).
- 2026-10-02 user confirmed the value; status refereed.
- 2026-10-31 `attacks/round13-pairs/README.md` never states $\chi(\mathrm{cat}_7)=6$; the proof is in `writeup/tclass/note.tex`, per `attacks/round36-referee/referee-N75.md`.
- 2026-11-19 the computation is round 10, not round 13: its scripts and logs (pruned 2026-10-27, commit `2543a74`) restored unchanged into `attacks/round10-nonpauli/` and listed under Evidence; `round` and `proofs` re-pointed from `attacks/round13-pairs/README.md` to `attacks/round10-nonpauli/README.md`. The logs match the note: 12 classes with ranks 3/4/$\ge5$ on orbits totalling 140/1526/6524, 1088 vocabulary states, no rank-4 or rank-5 decomposition. Status unchanged.
