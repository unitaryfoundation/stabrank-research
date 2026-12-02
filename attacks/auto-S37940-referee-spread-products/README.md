# auto-S37940: referee the spread product decompositions and the move-drop descent

Agent E (one of five parallel agents), started 2026-12-02. Card ids reserved: S42216 to S42239
(the rest of agent E's block S42200 to S42239), for corrected successors if needed.

## Cards

- S37940 (proved, priority archived), spread product decompositions; corrects S37783. $W_m\otimes W_m$ and
  $W_m^{\otimes3}$, with $m=2^r$ and $r\ge3$, have decompositions into $m^2/4$ and $m^3/8$ disjoint product terms,
  in which every single-block Pauli projector drops at most $1$ and at most $m/2$ terms respectively. Pair products
  of $W_m^{\otimes3}$ always share $m/16$.
- S37941 (proved, priority archived), existence-form move-drop descent. Suppose that for every
  $c\in[\lceil a/2\rceil+2,a]$ some optimal decomposition of $\Phi\otimes W_c$ has a move to $\Phi\otimes W_{c-r}$ of
  drop at least $rg$. Then $\chi(\Phi\otimes W_a)\ge(\lfloor a/2\rfloor-1)g$.

Proofs: `attacks/round57-layer-three/04-layer-three-adversary.md` and `attacks/round57-layer-three/09-referee-04.md`.
The round-57 referee wrote both cards, so neither has an independent referee.

## Why these cards

In the local FRONTIER build, S37941 is the unrefereed dependency named for 5 refereed cards and S37940 for 3.
Both are archived, which means they are still true and citable. Their dependencies are S0001 and S0004
(definitions), S0337 and S35821 (both refereed).

## Method

One fresh referee for each card, given the Statement, the proof sources and the `uses` cards, and no opinion
from me.

## Log

- 2026-12-02 run 12: claimed.
- 2026-12-02 run 12: `referees.md#01-referee-s37940`, verdict Correct, with wording issues only (orientation $a<b$ needed in the
  Pauli count of (d); "phased pair" undefined; "product" means across blocks). The report re-proves (a)-(d), writes
  out $m=8$, and confirms that S37783(d) is false. S37940 set to `refereed`.
- 2026-12-02 run 12: `referees.md#02-referee-s37941`, verdict Correct, with wording and citation issues only ("optimal
  decomposition" undefined; the general move lemma is proved in the report, not in S0337/S35821). The report
  hand-checks every walk for $a=4,\dots,8$. S37941 set to `refereed`. Both priorities stay `archived`.
