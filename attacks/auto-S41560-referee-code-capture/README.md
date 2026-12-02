# auto-S41560: referee the exact stabilizer-code capture laws

Agent E (one of five parallel agents), started 2026-12-02. Card ids reserved: S42215 to S42239
(the rest of agent E's block S42200 to S42239), for corrected successors if a part fails.

## Card

S41560 (theorem, proved, priority high, round 62): stabilizer-code capture $\kappa(k_0,\cdot)$ of
(a) $W$-towers (multiplicative $W$-contraction law), (b) pure Dicke states, (c) $T^{\otimes n}$
($\kappa(k_0,T^{\otimes n})=\cos^{2(n-k_0)}(\pi/8)$ and a one-qubit $T$-contraction law), (d) multi-code
hull capture of $W_m$. Proof: `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`,
Section 1.1; corrected by referee 30 (`30-referee-27.md`), who also wrote the card, so it has no
independent referee.

## Why this card

It is in the list "Proved, awaiting a referee" with priority high, and live cards rest on it
(S41443, S41444, S41447, S42040 among others). Round 62's cards had a high rejection rate.

## Method

Two fresh referees, one for parts (a) and (d) ($W$), one for parts (b) and (c) (Dicke and $T$), each
given only the card, the proof file and the cards in `uses`. A part that fails gets a corrected
successor card from the reserved block.

## Log

- 2026-12-02 run 4: claimed. Referees: `01-referee-a-d.md` ((a), (d): Fixable gap (minor)),
  `02-referee-b-c.md` ((b), (c): Correct). Every inequality holds; two remarks in the Statement are false
  as quantified ("sharp up to $+\frac54$ per block", "strictly sharpening S0062 whenever $r\ll m$").
  S41560 deprecated, successor S42215 (refereed by the same two reports, which checked each of its
  clauses); changes and proof locations in `03-successor-S42215.md`. The five cards that used S41560
  (S41441, S41442, S41443, S41444, S41447) now use S42215; none relies on the removed remarks.
