# auto-S0005: referee chi(T^2)=2, chi(T^3)=3 and the optimal-decomposition counts

Agent E (one of five parallel agents), started 2026-12-02. Card ids reserved: S42216 to S42239
(the rest of agent E's block S42200 to S42239), for a corrected successor if a clause fails.

## Card

S0005 (computation, proved, round 10): $\chi(T^{\otimes2})=2$, $\chi(T^{\otimes3})=3$; $T^{\otimes2}$ has
exactly one optimal decomposition and $T^{\otimes3}$ exactly 16, in two orbits under
$\langle C_i=XS^\dagger,S_n,K\rangle$. Proof pointer: `attacks/round10-nonpauli/README.md` (tables
only; the enumeration script is not in the repository).

## Why this card

It is in "Proved, awaiting a referee", and the refereed cards S0013 ($\chi(T^7)\le9$) and S0014
($\chi(T^{n+4})\le3\chi(T^n)$) are effectively only `proved` because they rest on it. T-native.

## Method

1. An independent exhaustive check (`verify_t2_t3.py`, new code): enumerate all stabilizer
   states on 2 and 3 qubits, list every set of $r$ linearly independent stabilizer rays whose span
   contains $T^{\otimes n}$ for $r=1,2,3$, and count orbits under per-qubit $C$, qubit permutations
   and the antiunitary $X^{\otimes n}K$ (which fixes $T^{\otimes n}$; plain $K$ does not).
2. A fresh referee, given the card, the round 10 README, the script and its log, checks the values
   by hand where possible and the script's logic.

## Log

- 2026-12-02 run 5: claimed. `verify_t2_t3.py` run under `run_capped.py --gib 2` (peak 0.03 GiB),
  output in `verify_t2_t3.log`: 60 and 1080 stabilizer states; for $n=2$ no rank-1 and exactly one
  rank-2 decomposition, $\{\ket{01}+\ket{10},\ \ket{00}+i\ket{11}\}$; for $n=3$ no rank $\le2$ and
  exactly 16 rank-3 decompositions, orbits $8+8$ under both the unitary group and with $X^{\otimes n}K$.
  Fresh referee started on the card, the round 10 tables, the script and the log.
- 2026-12-02 run 5: `01-referee-S0005.md`, verdict Correct. Hand proofs of everything except the
  upper count 16, which rests on the script, checked line by line. $K$ in the Statement read as
  $S^{\otimes n}\circ\mathrm{conj}$ (equivalently $X^{\otimes n}\circ\mathrm{conj}$), noted in the
  Description. S0005 set to `refereed`; S0013 and S0014 are now effectively refereed.
