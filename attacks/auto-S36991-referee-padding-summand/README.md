# auto-S36991: referee the padding summand form

Agent E (one of five parallel agents), started 2026-12-02. Card ids reserved: S42216 to S42239
(the rest of agent E's block S42200 to S42239), for a corrected successor if needed.

## Card

S36991 (proposition, proved, priority archived), the padding summand form, which corrects S36860. In a
profile-minimal optimal decomposition $T$ of $\phi$:
- (a) a cancellation criterion on $A_t$;
- (b) every sub-sum $h_S$ is nonzero, and $S$ is an optimal, profile-minimal decomposition of it;
- (c) every $A_u$ lies in the affine hull of the support, with codimension at least $2$ for a cancelled top term;
- (d) the overhang count $|J_2|\ge|J_0|+2$ for partners that meet $A_t$;
- (e) Pauli symmetries of $h_S$ pass to its terms.

Proofs: `attacks/round55-beyond-linear/12-padding-adversary.md` Section 1.1 and
`attacks/round55-beyond-linear/16-referee-12.md` Section 1.1. The round-55 referee wrote this card as the
correction of S36860, so the card has no independent referee.

## Why this card

In the local FRONTIER build it is the unrefereed dependency named for 8 refereed cards in "Refereed cards
resting on unrefereed dependencies". It is archived, which means it is still true and citable. Its dependencies
are S0001 (definition), S0316 and S36474 (both refereed).

## Method

One fresh referee, given the Statement, the proof sources and the `uses` cards, and no opinion from me.

## Log

- 2026-12-02 run 11: claimed.
- 2026-12-02 run 11: `referees.md#01-referee-s36991`, verdict Correct, with wording issues only and no gap ($F_u$ undefined in
  the Description; (c) silently uses (b); (e) needs only optimality). S36991 set to `refereed`; priority stays
  `archived`.
