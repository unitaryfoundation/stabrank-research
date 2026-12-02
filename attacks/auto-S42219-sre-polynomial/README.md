# auto-S42219-sre-polynomial: a polynomial stabilizer-Renyi target for the exact exponent

Agent E, run 15, started 2026-12-02. Card ids reserved: S42219 to S42239 (block S42200 to S42239).

## Card

New exploratory target with a written link to the goal S41810 ($c_T\ge0.014$).
Conjecture SRE_poly (S42219): there is $A\ge1$ with $\Psi_2(f)\ge A^{-1}\chi(f)^{-29}$ for every
unit vector $f$ on any number of qubits, with $\Psi_2$ the second stabilizer Renyi moment of S41400.

## Why this target

- S42122 asks for a rank-extent bound of degree 16, because $\log_2\xi(T)=0.2284$ and
  $0.2284/16>0.014$. The moment $\Psi_2$ is multiplicative with $\Psi_2(T)=3/4$, and
  $\log_2(4/3)=0.4150$, so a polynomial bound on $\Psi_2$ of degree up to $29.6$ suffices.
- $\Psi_2$ is an explicit degree-4 polynomial in $f$ (no minimisation), unlike $\xi$ and $F$.
- Known calibrations: $\Psi_2^{\min}(s)\le s^{-3.3997}$ (S41480), so the degree must be at least
  $3.4$. Known lower bound: $2^{-4\sqrt{2sL_s}-8}$ (S41401), subexponential, not polynomial.
- S42122 does not give it: through $\Psi_2\ge F^4\ge\xi^{-4}$ (S41400(4)) it gives degree 64.

## Method

1. Card SRE_poly and the reduction SRE_poly $\Rightarrow$ S41810, in the general form: if
   $\Psi_q(f)\ge A^{-1}\chi(f)^{-C}$ for some real $q>1$, then $\chi(T^{\otimes n})\ge2^{\lambda_qn/C}$
   for every $n$, with $\lambda_q=\log_2\frac{2}{1+2^{1-q}}$.
2. Then attack SRE_poly itself, or record attempts.

## Log

- 2026-12-02 run 15: claimed. Literature: one web search found no polynomial relation between
  stabilizer Renyi entropy and stabilizer rank.
