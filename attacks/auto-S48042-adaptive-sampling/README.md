# How many terms can correlated sampling save?

**Claim S48042, 15 December 2026.** This draft reserves S48042–S48081.
The targets are the approximate upper bound for T powers (S0040) and the sharp constant within the product dictionary of S41670. They complement the lower exponent studied in S41800. No part of this claim depends on another open pull request.

## Question and approach

Let $F=\cos^2(\pi/8)$, $\xi=1/F$, $a=(1-\delta^2)/\delta^2$, with fixed $0<\delta<1$.
Independent sampling followed by rescaling costs at most $\lceil a(\xi^n-1)\rceil$ terms. How much can one subtract while using only the two nearest stabilizers at each position?

I chose this question because S41670 bounds capture by any sublist, whereas S41671 uses a random subspace to produce an approximant. The distinction between these bounds matters at finite length. I will use the Walsh expansion of the overlap kernel on the binary cube. I will choose the rows of a random binary matrix successively to remove a remaining low-weight character, then control the second moments of the counts at every weight.

## Progress

15 December. Checked the dossier of S41673, the approximate-rank indexes for S0001 and S0040, and the argument in S41670. The aim is an additive saving exponential in the number of qubits. The leading exponent for this dictionary is already fixed by S41670.
