# auto-S42225: degree floor for SRE_poly (S42219, S42221)

Agent E, run 17, 2026-12-02. Card ids from S42225.

## Target

S42219 (Conj SRE_poly, degree 29) reaches S41810 through the refereed S42220.
Every admissible degree is at least $\log_2(686/65)\approx3.3997$ (S41480(2a),
tensor powers of the rank-2 state $|0^6\rangle-|+^6\rangle$).

This run is an adversary probe: compute the largest degree
$D(g)=\log_2(1/\Psi_2(g))/\log_2 s$ over states $g$ written with $s$ stabilizer
terms, for small $s$, and so raise the floor any admissible degree must clear.
A floor above 29 would refute S42219; a floor that stays near 3.4 is evidence
that the degree-29 target has room.

## Plan

1. Rank 2 exactly: classify pairs of stabilizer states up to Clifford and
   minimise $\Psi_2$ over all rank-2 states.
2. Rank $s\le6$: symmetric superpositions $\sum_j c_j|s_j\rangle^{\otimes r}$ of
   tensor powers of single-qubit stabilizer states, optimised over complex $c$.

## Results

(to be filled)
