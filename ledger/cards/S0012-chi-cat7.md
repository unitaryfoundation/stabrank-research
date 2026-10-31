---
id: S0012
aliases: [S0012]
kind: computation
title: chi(cat_7)=6
status: refereed
date: 2026-09-17
round: attacks/round13-pairs
uses: [S0001, S0002]
proofs: [attacks/round13-pairs/README.md, writeup/tclass/note.tex]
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

## History

- 2026-10-02 card created (seed).
- 2026-10-02 user confirmed the value; status refereed.
- 2026-10-31 `attacks/round13-pairs/README.md` never states $\chi(\mathrm{cat}_7)=6$; the proof is in `writeup/tclass/note.tex`, per `attacks/round36-referee/referee-N75.md`.
