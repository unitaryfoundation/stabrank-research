---
id: S0014
aliases: [S0014]
kind: theorem
title: recursion chi(T^(n+4)) <= 3 chi(T^n)
status: refereed
date: 2026-09-17
round: attacks/round11-fibre-sa
uses: [S0001, S0002, S0007, S0005]
proofs: [writeup/tclass/note.tex, attacks/round11-fibre-sa/n7/pair_recursion.py]
tags: [T-state, upper-bound, recursion]
referees: [attacks/round36-referee/referee-N44.md]
statement_sha: 743cd73bcb47c360
---

## Statement

For every $n\ge1$,
$$T^{\otimes(n+4)}\ \propto\ \langle\mathrm{cat}_2|_{(n,\,s_1)}\big(T^{\otimes n}\otimes|\mathrm{cat}_6\rangle\big),$$
the contraction pairing the last $T$ qubit with the first $\mathrm{cat}_6$ qubit. Consequently $\chi(T^{\otimes(n+4)})\le3\,\chi(T^{\otimes n})$, and $\chi(T^{\otimes(4l+3)})\le3^{l+1}$.

## Description

The recursion behind QPG's exponent, made decomposition-independent: contraction with a stabilizer state is stabilizer-preserving, and $\mathrm{cat}_6$ has three stabilizer terms ([[S0007]]). General framework (uniform mixed lift): if $T^{\otimes(b+1)}$ is a sum of $r$ Pauli pairs $a_i+\omega\mu_iP_ia_i$ then $\chi(T^{\otimes(n+b)})\le r\chi(T^{\otimes n})$, exponent $\log_2 r/b$; QPG is $(r,b)=(3,4)$. Explains the pattern $6,6,9,12=3\cdot(2,2,3,4)$.

## Evidence

Identity verified to $10^{-15}$ and explicit 9-term decomposition of $T^{\otimes7}$ in `attacks/round11-fibre-sa/n7/pair_recursion.py`; Section "Uniform lifts" (lem:uniform, prop:pairs, thm:recursion) of `writeup/tclass/note.tex`.

## History

- 2026-10-02 card created (seed).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N44.md`): Correct. Amplitude check of the contraction gives $T^{\otimes(n+4)}$ exactly; rank bound by stabilizer contraction; last clause needs $\chi(T^{\otimes3})\le3$, unlisted, see section 3. |
- 2026-10-30 Round 36 referee N44: S0005 added, for $\chi(T^{\otimes3})\le3$ in the last clause. See attacks/round36-referee/Y4-report.md.
