# auto-S4584: referee chi(cat_8) = 6

Agent E (one of five parallel agents), started 2026-12-02. Card ids reserved: S42216 to S42239
(the rest of agent E's block S42200 to S42239), for a corrected successor if needed.

## Card

S4584 (theorem, proved): $\chi(\mathrm{cat}_8)=6$. The proof is two lines: monotonicity
$\chi(\mathrm{cat}_7)\le\chi(\mathrm{cat}_8)$ with [[S0012]] ($\chi(\mathrm{cat}_7)=6$), and QPG gluing
$\chi(\mathrm{cat}_8)\le\chi(\mathrm{cat}_6)\chi(\mathrm{cat}_4)\le3\cdot2$ ([[S0007]]). Its `proofs` pointer
`writeup/tclass/note.tex` is no longer on disk, so the card has no proof file in the repository.

## Why this card

It is in "Proved, awaiting a referee", it is T-native (with [[S0016]] it gives $\chi(T^{\otimes8})\ge7$),
and its dependencies S0012 and S0007 are refereed, so one referee settles it.

## Method

Write the argument out in full, with the conventions of [[S0002]], in `01-proof-S4584.md`; a fresh
referee then checks it against S0002, S0007 and S0012.

## Log

- 2026-12-02 run 6: claimed. Proof written out in `01-proof-S4584.md`. It includes an explicit
  decomposition $c_4=(|00\rangle+i|11\rangle)^{\otimes2}+i(|01\rangle+|10\rangle)^{\otimes2}$, so $\chi(\mathrm{cat}_4)\le2$ needs
  no CCZ equivalence. A fresh referee has started.
