# auto-S38820: referee the linear kernel law

Agent E (one of five parallel agents), started 2026-12-02. Card ids reserved: S42216 to S42239
(the rest of agent E's block S42200 to S42239), for a corrected successor if needed.

## Card

S38820 (theorem, proved, priority archived), the linear kernel law. For a stabilizer span $V\ni\Theta$ and a
distribution $\mathcal D$ of maps that send stabilizer states to stabilizer states or $0$, with
$q=\Pr[\chi(F\Theta)\ge h]$: (i) $\dim V\ge qh+\mathbb E\dim(V\cap\ker F)$; (ii) a kill/merge/dependence split of
$\dim(V\cap\ker F)$; (iii) superadditivity over direct sums; (iv) an averaged-to-pointwise step for $\delta'>0$.
The proof is written out in the card. Sources: `attacks/round59-bk-star/01-linear-merge-law.md` §1.2 and
`attacks/round59-bk-star/07-referee-01.md` §1.3. That referee wrote this card (it supersedes S38604), so the
card has no independent referee.

## Why this card

In the local FRONTIER build it is the unrefereed dependency named for 7 refereed cards in "Refereed cards
resting on unrefereed dependencies". It is archived, which means it is still true and citable. Its dependencies
are S0001 (definition) and S38600 (refereed).

## Method

One fresh referee, given the Statement, the proof sources, S0001 and S38600, and no opinion from me.

## Log

- 2026-12-02 run 10: claimed.
- 2026-12-02 run 10: `referees.md#01-referee-s38820`, verdict Correct, with wording issues only and no gap ($\chi(0)=0$
  implicit but load-bearing; ambient qubit space unstated; stabilizer states up to scalar). S38820 set to
  `refereed`; priority stays `archived`.
