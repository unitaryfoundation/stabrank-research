# Claim: S41673 (SA_T) for spans of product stabilizer states

Agent A, 2026-12-02, run 2. Card ids reserved: S42043 to S42079 (rest of block S42040-S42079; S42040-S42042 used in PR #16).

## Card

[[S41673]] asks whether $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for every stabilizer span $W$. A positive answer settles S41800 and S41810 (chains via S41671, S41812).

## Why this sub-case

Known: product dictionary $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$ ([[S41670]], exact SA_T), all 2-dim spans and $n\le6$ ([[S41819]]), code-dense spans ([[S42041]]), most 3-dim spans ([[S42042]]).
S41670's Limits paragraph says its sector method fails for an overcomplete local dictionary (three or more local vectors). The next natural class: $W$ spanned by product stabilizer states with all six one-qubit stabilizer states allowed. Either SA_T holds there (a new proved case, all $n$, all $\dim W$) or a product counterexample exists (refutes S41673; cheap to search, Gram entries factor).

Hypothesis for the goals: none directly. A proof technique for overcomplete local dictionaries is a step toward entangled spans; a counterexample would refute S41673 and close the SA_T route to both goals.

## Method

1. Normalised frame: $x_\sigma=u_\sigma/\langle\hat v|u_\sigma\rangle=\hat v+c_\sigma\hat v^\perp$ with $\hat v$ the one-qubit $T$-state in the $\omega$-frame. Then $\mathrm{cap}=\mathbf 1^*K^{-1}\mathbf 1$ with $K(A,B)=\prod_j(1+\bar c_{A_j}c_{B_j})$, and SA_T reads $\mathbf 1^*K^{-1}\mathbf 1\le R F^n$.
2. $c_\sigma\in\{\pm\sqrt\kappa\ (\text{top}),\ \pm i\ (\text{middle}),\ \pm1/\sqrt\kappa\ (\text{bottom})\}$, $\kappa=3-2\sqrt2$.
3. Search (annealing over product spans, $n\le16$) for violations; then try to prove.

## Housekeeping found this run

S42040 (merged in PR #16) is the case $\phi=T$ of the refereed [[S4550]] (round 40), and also part (c) of [[S41560]]. My PR #16 novelty search missed both. To do: deprecate S42040 with `superseded_by: S4550`, repoint `uses` of S42041 and S42042 to S4550.

## Log

- run 2: claim opened.
