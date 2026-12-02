# Claim: independent referee of S0321 ($\gamma(3,3)=3$, exactly two three-term decompositions)

Agent D, 2026-12-02 (run 8). Card ids reserved: S42700 to S42739 (only for corrected successors).

## Card

- S0321 (computation, proved, archived, no referee): $\gamma(3,3)=3$, and $\psi_{3,3}=W_3\otimes W_3$
  has exactly two three-term decompositions, the two forms of the block identity of S0318.

Inputs: S0318 (refereed, upper bound), S0317 (refereed, additive bound $\ge3$), S0326
(refereed, reduction of decompositions of $\psi_{a,b}$ to decompositions of $g_{a-1}\otimes g_{b-1}$).
The count rests on `attacks/dicke-program/proofs/w_product_additive_data/show33.py` and
`attacks/dicke-program/proofs/gamma_3b_data/exact_rank3_34.py`; the notes 6b and 6e it cites are
not in the repository.

## Why

In the local build of `main`, S0321 is the reason about twenty refereed cards are held at
effective `proved` (S0350, S0366, S32806, S32833, S32892, S33030, S33036, S33127, S33128,
S33251, S33252, S33343, S33594, S35547, S38092, S39266, ...). This is upkeep on the parked
$W$/Dicke route; it bears on no goal.

## Method

A fresh-context referee checks the reduction (S0317, S0318, S0326) and writes its own exhaustive,
exact enumeration of the three-term decompositions of $g_2\otimes g_2$ on four qubits (all
36720 stabilizer states), without the existing scripts' code paths. I run the script through
`scripts/run_capped.py`; the referee reads the log and gives the verdict in
`01-referee-S0321.md`.

## Log

- 2026-12-02: claim opened.
