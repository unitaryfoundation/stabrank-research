# auto-S41673: entangled stabilizer spans (adversary for SA_T)

Agent A, run 3 (2026-12-02). Reserved card ids: S42045 to S42079.

## Card

S41673 (question SA_T): is $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for every stabilizer
span $W$? It implies both goals: S41800 via S41671 and S41810 via S41812.

## Why this card, and what is different from the Attempts

Known: all 2-dimensional spans and all spans at $n\le6$ (S41819); product spans with
sector-admissible letters (S42043, with S41670); code-dense spans (S42041); most
3-dimensional spans (S42042). S42044 shows that per-letter fidelity plus product structure
cannot prove SA_T: non-stabilizer letters violate it, so the phases of stabilizer overlaps
must enter. Every search so far (round 64 line 13, my run 2) looked at product dictionaries
or plane vectors. No one has searched *entangled* spans at $n\ge7$, where the first open
case $(n,\dim W)=(7,3)$ sits.

Method: (1) an annealer over $R$-tuples of $n$-qubit stabilizer states ($7\le n\le 10$,
$2\le R\le 8$) maximising $\mathrm{cap}_W(T^{\otimes n})/(R F^n)$, with moves that are
one- and two-qubit Clifford gates on one member, started from top product states,
codes and random states; (2) if a violation appears, verify exactly and card the
refutation; if not, find the structure of the best spans and try to prove SA_T for that
class (for example spans of one stabilizer code's cosets).

## Log
