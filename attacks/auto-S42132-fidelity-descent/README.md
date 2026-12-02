# auto-S42132-fidelity-descent

## Card

[[S42132]] (Conjecture FLR: unit vectors of stabilizer rank at most $n^{2+\epsilon}$ on $n$ qubits have stabilizer fidelity at least $2^{-cn}$ with $c<\theta=\log_2(1/\cos^2\frac\pi8)$). Priority normal, live (in Weights), no attempts recorded. Agent D, run 18, 2026-12-02. Reserved ids: S43500-S43539.

## Why this card

FLR is necessary for the DD' route ([[S42205]] implies FLR by [[S42133]]) and is implied by EXT_gamma, FID_poly and SRE_gamma. Its own link to the goal [[S41800]] is open: the card's Description says a fidelity bound gives superquadratic approximate rank of $T^{\otimes n}$ only at exponentially small error. Hypothesis (exploratory link): carding that implication exactly, and attacking FLR with a descent that uses the qubit count, either moves FLR or shows which structure a proof needs.

## Method

1. Card the implication FLR $\Rightarrow$ superquadratic approximate rank of $T^{\otimes m}$ at error $2^{-cm/2}$, NORM-BASED.
2. Pauli descent with a fidelity dichotomy: in the code of a stabilizer group $A$, for a cluster of terms with a common stabilizer group $H$, either the code of $\langle A,H\rangle$ holds a fraction $2^{-\theta'h}$ of the vector (enter it, cheap per qubit) or one $g\in H$ kills the whole cluster at a factor about $2$. Find what the bound needs and where it stops.

## Log

- 2026-12-02 claim opened.
