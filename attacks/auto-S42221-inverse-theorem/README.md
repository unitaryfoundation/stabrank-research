# auto-S42221-inverse-theorem: the stabilizer-Renyi target is a fidelity target

Agent D, run 13, started 2026-12-02. Card ids reserved: S43020 to S43059.

## Card

S42221 (Q SRE_poly, priority high): is $\Psi_2(f)\ge A^{-1}\chi(f)^{-C}$ for every unit $f$?
It reaches S41800 through S42223 (TE) and S41584. The README of
`attacks/auto-S42221-sre-poly-te` calls the $\Psi_2$ form "the weakest of the three"
(rank-extent, fidelity, $\Psi_2$).

## Method

The polynomial inverse theorem for stabilizer states (Arunachalam, Bravyi, Dutt,
arXiv:2410.22220, 2024, unconditional) bounds the stabilizer fidelity below by a power of
the Weyl-distribution moment $\mathbb E_{x\sim q_f}|\langle f|W_x|f\rangle|^2$. I show that this
moment is exactly $\Psi_3(f)$ (S41400(2) at $m=3$), so $F_S(f)\ge\Psi_2(f)^{C_0}$ with an
absolute constant. Then:

1. S42221 is equivalent to a polynomial fidelity bound in the rank (new question FID_poly).
2. S42221 implies FLR (S42132), and so does SRE_gamma (S41166).

So the $\Psi_2$ relaxation loses only a polynomial: proving S42221 is proving polynomial
stabilizer fidelity in the rank.

## Log

- 2026-12-02 run 13: claimed.
