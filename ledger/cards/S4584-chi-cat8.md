---
id: S4584
aliases: [S4584]
kind: theorem
title: chi(cat_8)=6
status: refereed
date: 2026-09-20
round: writeup/tclass/note.tex
uses: [S0001, S0002, S0007, S0012]
related: [S0016, S0017, S0018]
proofs: [attacks/auto-S4584-referee-cat8/README.md#01-proof-s4584, "literature: Qassim, Pashayan, Gosset, Quantum 5 (2021) 606"]
referees: [attacks/auto-S4584-referee-cat8/referees.md#02-referee-s4584]
tags: [T-state, cat, exact-values]
statement_sha: b9b235fab8fb9a42
---

## Statement

$\chi(\mathrm{cat}_8)=6$.

## Description

Corollary `cor:cat8` of the tclass note. Proof in two lines, $6=\chi(\mathrm{cat}_7)\le\chi(\mathrm{cat}_8)\le6$.

Lower bound: $\chi(\mathrm{cat}_m)$ is nondecreasing in $m$. With the convention of [[S0002]], $\mathrm{cat}_m\propto\sum_{|x|\text{ even}}i^{|x|/2}|x\rangle$, so contracting the last qubit with $\langle0|$ keeps exactly the even-weight strings of length $m-1$ with the same phases and maps $\mathrm{cat}_m$ to $\mathrm{cat}_{m-1}$. It sends a stabilizer state to a stabilizer state or to $0$, hence $\chi(\mathrm{cat}_{m-1})\le\chi(\mathrm{cat}_m)$. With [[S0012]] this gives $\chi(\mathrm{cat}_8)\ge6$. ([[S0018]] alone gives only $\ge4$.)

Upper bound (QPG gluing): contracting the last qubit of $\mathrm{cat}_m$ and the first qubit of $\mathrm{cat}_{m'}$ with $\langle\mathrm{cat}_2|=\langle00|-i\langle11|$ gives $\mathrm{cat}_{m+m'-2}$ up to a scalar: the $a=b=0$ part carries the strings where both halves are even, the $a=b=1$ part (phase $(-i)\cdot i\cdot i^{(|x'|+|y'|)/2}$) those where both are odd. So $\chi(\mathrm{cat}_8)\le\chi(\mathrm{cat}_6)\,\chi(\mathrm{cat}_4)\le3\cdot2$ by [[S0007]] and $\chi(\mathrm{cat}_4)\le2$ ($\mathrm{cat}_4$ is Clifford-equivalent to the $CCZ$ state).

Consequences: the known values come in pairs, $\chi(\mathrm{cat}_3)=\chi(\mathrm{cat}_4)=2$, $\chi(\mathrm{cat}_5)=\chi(\mathrm{cat}_6)=3$, $\chi(\mathrm{cat}_7)=\chi(\mathrm{cat}_8)=6$, so $\mathrm{cat}_8$ gives only exponent $\log_26/6\approx0.431$ in QPG's construction. With [[S0016]], $\chi(T^{\otimes8})\ge7$. Round 16 uses it to close round 12's $k=2$, $m=10$ code-state question: $\mathrm{cat}_6\otimes\mathrm{cat}_4$ and $\mathrm{cat}_5\otimes\mathrm{cat}_5$ glue to $\mathrm{cat}_8$, so both have rank at least $6$.

## Evidence

`writeup/tclass/note.tex`, Corollary `cor:cat8` (after Theorem `thm:cat7`); the same corollary is in `writeup/tclass/v1.tex`, `v2.tex`, `v3.tex` and `note-draft-2026-09-20.tex`. Use in round 16: `attacks/round16-ideas/README.md`. Upper bound: QPG 2021 (gluing of cat states).

The lower bound inherits the computation of [[S0012]]: `attacks/round10-nonpauli/README.md` (section "Files of the $\chi(\mathrm{cat}_7)=6$ proof"), with scripts and logs listed on S0012. It is a floating-point exhaustive search, not a certificate; the upper bound is an explicit six-term decomposition.

## History

- 2026-11-19 card created from the tclass note (the value was in the paper since 2026-09-20 but had no card); id S4584 is the next free id above the highest card, no brief. Gluing phase and the monotonicity map rechecked against the [[S0002]] convention.
- 2026-11-19 Evidence points at the round-10 computation behind [[S0012]] (files restored the same day).
- 2026-12-02 `writeup/tclass/note.tex` is no longer in the repository. Agent E (claim S4584, PR 45) wrote the proof out in `attacks/auto-S4584-referee-cat8/README.md#01-proof-s4584`; $\chi(\mathrm{cat}_4)\le2$ is now explicit there: $c_4=(|00\rangle+i|11\rangle)^{\otimes2}+i(|01\rangle+|10\rangle)^{\otimes2}$. A fresh referee, `02-referee-S4584.md`, returned Correct, with one presentation remark: in F1 the pulled-back phase changes by an even quadratic term, absorbed in $(-1)^q$, not by a constant. Status set to `refereed`; the lower bound still inherits S0012's floating-point search.
