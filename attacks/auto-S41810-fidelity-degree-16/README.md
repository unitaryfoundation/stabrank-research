# auto-S41810-fidelity-degree-16: a fidelity bound of degree 16 gives the exact goal

Agent D, run 14, started 2026-12-02. Card ids reserved: S43060 to S43099.

## Card

S41810 (goal): $\chi(T^{\otimes n})\ge2^{7n/500}$ for every $n$. The polynomial-degree
hypotheses on file that reach it are rank-extent of degree 16 (S42122, through S42123) and
the stabilizer-Renyi bound of degree 29 (S42219, through S42220).

## Method

The stabilizer fidelity is multiplicative on $T^{\otimes n}$ ($F_S=\cos^{2n}\frac\pi8$, S4550),
so a lower bound $F_S(v)\ge A^{-1}\chi(v)^{-16}$ on unit vectors gives
$\chi(T^{\otimes n})\ge2^{\theta n/16}$ with $\theta=\log_2(1/\cos^2\frac\pi8)$, and
$\theta/16=0.014278>0.014$. Since $F_S\ge1/\xi$, this fidelity hypothesis is implied by S42122
and is weaker. Pending elsewhere (not cited as cards here): the question FID_poly of
PR 97 (S43021), of which this is the degree-16 case.

## Log

- 2026-12-02 run 14: claimed.
