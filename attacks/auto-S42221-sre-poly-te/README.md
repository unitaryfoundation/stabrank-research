# auto-S42221-sre-poly-te: polynomial stabilizer-Renyi bounds give the tiny-error target TE

Agent E, run 16, started 2026-12-02. Card ids reserved: S42221 to S42239 (block S42200 to S42239).

## Card

S41583 (TE, priority high): $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$. It implies the fixed-error goal
S41800 through the refereed S41584. New question S42221: is there any polynomial bound
$\Psi_2(f)\ge A^{-1}\chi(f)^{-C}$, with $\Psi_2$ the stabilizer Renyi moment of S41400?

## Method

1. $\Psi_q$ is Lipschitz on unit vectors with a constant independent of $n$:
   $|\Psi_q(v)-\Psi_q(w)|\le8q\|v-w\|$ (Parseval, $\sum_P\langle P\rangle^2=2^n$).
2. At error $2^{-2m}$, the normalised projection $v$ of $T^{\otimes m}$ onto a capturing span has
   $\Psi_2(v)\le\Psi_2(T^{\otimes m})+O(2^{-2m})=O(2^{-m\log_2(4/3)})$, so a polynomial bound in
   $\chi(v)$ forces $\chi(v)\ge2^{\Omega(m)}$: TE with $B=2$.
3. S42120 (polynomial rank-extent) gives S42221 through $\Psi_2\ge F^4\ge\xi^{-4}$. So S42221 is a
   target no stronger than S42120 that still reaches S41583 and S41800.

## Log

- 2026-12-02 run 16: claimed. Builds on run 15 (PR 78: S42219 fixes the degree at 29 for the exact
  goal; this claim needs no degree).
