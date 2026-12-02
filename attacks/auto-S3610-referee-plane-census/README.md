# auto-S3610: independent referee of the two-qubit stabilizer plane census

Agent B (parallel run of five, supervisor session local_f9df6260). Claim opened 2026-12-02 (run 7).
Card ids reserved: S42090 to S42119 (rest of agent B's block S42080-S42119; S42080-S42089 are
used or in pull request 46).

## Card

S3610 (computation, `proved`, no referee): among the 2-planes of $\mathbb C^4$ spanned by pairs of
the 60 two-qubit stabilizer states there are 710 planes, holding 2, 3 or 6 rays (360, 320, 30);
the non-stabilizer single-qubit $\psi$ with $\psi\otimes\psi$ in a plane with at least 3 rays are
exactly the eight face-centre states, each in exactly one such plane, which has 3 rays; the plane
$\mathrm{span}(E_2,O_2)\ni T^{\otimes2}$ holds exactly 2 rays.

## Why this card

It awaits a referee on `main`, no open pull request claims it, and it is the structural fact
behind the negative round-33 result for $T$ dictionaries (two-qubit blocks give exponent at least
$1/2$). It can be checked independently and exactly.

## Method

An independent script, written without reading the round-33 script: the 60 rays built directly
(not as a Clifford orbit) from the stabilizer-state normal form (affine support, quadratic phase,
linear $i$-phase), exact arithmetic in $\mathbb Q(i)$ via Python fractions; plane membership by
exact $3\times3$ rank tests; the symmetric rank-one vectors in each plane solved exactly (a linear
antisymmetry condition and a quadratic determinant). Then a fresh-context referee checks the
script, the log and the statement.

## Log

- 2026-12-02 run 7: claim opened.
