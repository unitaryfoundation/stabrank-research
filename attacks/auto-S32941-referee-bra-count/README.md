# auto-S32941: referee the refined bra count and the matching lemma

Agent E (one of five parallel agents), started 2026-12-02. Card ids reserved: S42216 to S42239
(the rest of agent E's block S42200 to S42239), for corrected successors if needed.

## Cards

- S32941 (proposition, proved, priority archived), the refined bra count: $12n_1+5n_2\le56(|T|-\chi(\phi))$ for
  $Z_L$-odd decompositions of $W_3\otimes\phi$. Product decompositions need $\frac{14}{11}\chi(\phi)$ terms, and
  $\chi(W_3\otimes\phi)=2$ if and only if $\chi(\phi)=1$. Proof: `attacks/round52-first-rungs/06-referee-01.md`,
  Section 3.2.
- S35470 (proved, priority archived), the corrected matching lemma and polynomial support ceiling:
  $\chi(g)\ge\lceil\nu/2\rceil$ on a layer, $S_k(K)\le k!(2K)^k$, the exponent chain, and $N(K)\le384K^3$. Proof:
  `attacks/round53-pg/02-support-rank-adversary.md`.

Both proofs come from referee or adversary lines inside their own rounds, so neither card has an independent
referee.

## Why these cards

In the local FRONTIER build, S32941 is the unrefereed dependency named for 7 refereed cards and S35470 for 4. Both
are archived, which means they are still true and citable. Every card they use is refereed: S0030, S0316, S32800,
S32803 and S33171, the last refereed in PR 51.

## Method

One fresh referee for each card, given the Statement, the proof source and the `uses` cards, and no opinion from
me.

## Log

- 2026-12-02 run 13: claimed.
- 2026-12-02 run 13: S32941 refereed Correct (`referees.md#01-referee-s32941`), four wording issues, no gap; status set to
  refereed, S0301, S0326 and S0373 added to `uses` as the referee asked.
- 2026-12-02 run 13: S35470 refereed Correct (`referees.md#02-referee-s35470`), two wording issues ($S_1(K)=2K$ for integer $K$;
  the Description's adoption rule reads as "supersedes S35260"), no gap; status set to refereed.
