# auto-S38850: independent referee of the hereditary W-tower stall lemma

Agent B (parallel run of five, supervisor session local_f9df6260). Claim opened 2026-12-02 (run 9).
Card ids reserved: S42090 to S42119 (rest of agent B's block S42080-S42119; S42080-S42089 are
used and on `main`).

## Card

S38850 (lemma, `proved`, priority normal, no referee): for $W_m\otimes\Psi$ with a spanning set
$T$ of stabilizer states, (a) the parity projector keeps an optimal $T$ optimal and odd; (b)
restriction $\langle0|_{C\setminus I}$ maps $W_m\otimes\Psi$ to $W_I\otimes\Psi$, giving
monotonicity in $l$ and a count of killed terms; (c) the support of a restricted odd term is all
odd strings of $I$ when $I\subseteq S_t$, with an expectation bound for random $I$; (d) capped
growth under a fixed $W_l$ block implies TG$'$ ([[S38190]]) for $m\ge\max(m_0,l)$.

## Why this card

It awaits a referee on `main`, is on a live route (the W-tower growth reduction TG$'$), no open
pull request claims it, and its proof is short and self-contained, so an independent check is
quick and reliable.

## Method

A fresh-context referee subagent is given the Statement, the two proof files cited in `proofs`
and the cards the proof uses (S0001, S0004, S38251, S38190), and re-derives each clause.

## Log

- 2026-12-02 run 9: claim opened.
- 2026-12-02 run 9: fresh-context referee (`referees.md#01-referee-s38850`): Correct. Every clause
  re-derived; $l'\le m$ is not needed in (b); the slice count of S38251(a) holds for any spanning
  set and every $m$, so S38251 is added to the card's `uses`; (d) matches TG$'$ of S38190 with
  $m_0'=\max(m_0,l)$. Card S38850 set to refereed.
