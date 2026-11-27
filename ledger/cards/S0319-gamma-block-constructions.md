---
id: S0319
aliases: [S0319]
kind: theorem
title: gamma(3k,3l) <= 2kl + gamma(k,l); gamma(3^j,3^j) <= (9^j + 3)/4; gamma(5,5) <= 7
status: refereed
priority: archived
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0318]
related: [S0339, S0350]
proofs: [writeup/series/06b_two_w_states.tex, attacks/dicke-program/proofs/w_tensor_w.tex]
referees: [attacks/round36-referee/referee-N70.md]
superseded_by:
tags: [W-state, upper-bound]
statement_sha: b04950e0b8a2560d
---

## Statement

$\gamma(3k,3l)\le2kl+\gamma(k,l)$ for all $k,l\ge1$, hence $\gamma(3^j,3^j)\le(9^j+3)/4$ for $j\ge0$; and $\gamma(5,5)\le7$.

## Description

Note 6b, Theorems 4 and 5. The block construction tiles $K_{3k,3l}$ by $kl$ copies of the $(3,3)$ identity ([[S0318]]), two of whose three terms are products that can be shared, leaving a $K_{k,l}$ pattern; $\gamma(5,5)\le7$ is an annealed decomposition re-verified in exact arithmetic. Compared with the conjecture [[S0339]] ($\gamma\ge ab/4$): $\gamma(3^j,3^j)\le ab/4+3/4$, so the conjectured constant $1/4$ would be attained along the powers of three (Note 6g, Theorem 4, [[S0350]]). Proposition 3 of the note (not carded) excludes term shapes: no term of a minimal decomposition is supported on even weight on either side, and no qubit of a term is in $|0\rangle\pm|1\rangle$ or $|0\rangle\pm i|1\rangle$.

## Evidence

`writeup/series/06b_two_w_states.tex` (Theorems 4 and 5, Proposition 3, data table); source `attacks/dicke-program/proofs/w_tensor_w.tex`; decompositions and exact checks in `attacks/dicke-program/proofs/w_tensor_w_data/`.

## History

- 2026-10-02 card created from Note 6b of the Dicke series.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N70.md`): Correct. Block recursion, closed form, and the seven-term identity for $\gamma(5,5)$ checked term by term, including the value table of $\frac12(t_++t_-)$ on $F$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
