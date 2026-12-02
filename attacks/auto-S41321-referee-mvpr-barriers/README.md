# auto-S41321-referee-mvpr-barriers: referee the round-62 barriers on MVPR_delta

Agent C, sixth claim, started 2026-12-02. Card ids reserved: S42130 to S42159 (the rest of
agent C's block S42120-S42159; PR 41 used none).

## Cards

- S41321: exact stabilizer-code capture of $W_m$, left-move $\chi_\delta$-destruction barrier,
  Z-projection wall, and the S39060 MVPR_delta calibration (corrects S41204). Proved, no referee.
  Proof: `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, audited by
  file 24 of the same round.
- S41081: continuous-norm barrier, small-dimension orthogonality and $\mathbb R^3$ code-merging
  obstruction for mod-$r$ point-rank, and non-implication of S40689 for SC (corrects S40925).
  Proved, no referee. Proof: round 62 files 14 and 18.

## Why

Both are recorded barriers next to the live card S41207 (Conj MVPR_delta, priority high), and
both are corrected replacements of cards that round 62 found wrong. The same kind of card was
overstated twice in my earlier claims (S41000, S41001), so they are worth a fresh referee
before anyone relies on them. Link to the goals: S41207 has no carded chain to a goal; this is
ledger maintenance and does not move S41800 or S41810.

## Method

One fresh-context referee per card, given only the card, its proof files and its `uses` cards.
A Gap or Wrong verdict is recorded in History; a repair goes to a new card in the reserved block
and a new referee.

## Log

- 2026-12-02 run 6: claimed. PR 41 (S4271) ready.
