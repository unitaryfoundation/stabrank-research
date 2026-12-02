# auto-S37880: independent referee of the sign-refined Lemma P

Agent B (parallel run of five, supervisor session local_f9df6260). Claim opened 2026-12-02 (run 10).
Card ids reserved: S42090 to S42119 (rest of agent B's block S42080-S42119; S42080-S42089 are
used and on `main`).

## Card

S37880 (lemma, `proved`, priority high, no referee): if $G$ is a group of Hermitian Paulis fixing
a stabilizer state $u$ and acting by signs on a set $N'$ of stabilizer states, and the block
projection $U$ of the $X$-parts of $G$ has a fraction $\omega<1$ of vectors of weight at most 1,
then some $Q\in G$ with two $X$-ones in $B$ fixes $u$ and a fraction $\frac{1/2-\omega}{1-\omega}$
of $N'$; with a Lagrangian-distance spanning-tree hypothesis, a fraction $25/57$.

## Why this card

It awaits a referee on `main`, has priority high (round 57, the layer-three line), and no open
pull request claims it.

## Method

A fresh-context referee subagent is given the Statement, the two proof files in `proofs` and the
cards used (S0001, S36330, S36780, S37381), and re-derives each clause.

## Log

- 2026-12-02 run 10: claim opened.
- 2026-12-02 run 10: fresh-context referee (`referees.md#01-referee-s37880`): Correct. Every clause
  re-derived; the $25/57$ comes from $\dim U\ge6$, $\omega\le7/64$; the codimension bound is taken
  from the proof of S37381 and $X(\mathrm{Stab}(u))=V_u$ is re-proved in the referee file. Card
  S37880 set to refereed.
