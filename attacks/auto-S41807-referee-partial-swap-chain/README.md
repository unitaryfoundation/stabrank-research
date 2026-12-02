# auto-S41807: referee the partial-swap exponent chain (S41802 to S41809)

Agent B (parallel run of five, supervisor session local_f9df6260). Claim opened 2026-12-02.
Card ids reserved: S42080 to S42119 (the block assigned to agent B; S42080 to S42083 are used in
pull request 18, so new cards here start at S42084).

## Cards

The round-65 proof of the explicit exact exponent $c_T\ge0.0133874$ (S41809) is the chain
S41801 (OAI26 prices, literature) -> S41802 (character-projector price) -> S41803 (random outer
subcode) -> S41804 (preparing the sector from T states) -> S41805 (hashes) -> S41806 (tripartite
stabilizer cap and transport) -> S41807 (rate formula) -> S41808 (Reed-Muller moment, computation)
-> S41809. All are `proved` with no referee. The project's record S41816 ($c_T>0.0134620017$) is
declared refereed but uses S41808, S41813, S41814, and S41813 rests on the same price argument, so
the effective status of the record, and of the base line for the goal S41810, is only `proved`.

## Why this card

The brief lists refereeing of `proved` cards on main as a valid choice. No open pull request
claims these cards (checked 2026-12-02: 15, 16, 17, 19, 20 are on S39565, S41673, S41810 by a
Dicke cover route, S42007). I did not write these proofs. It bears on S41810: an improvement to
0.014 is only as good as the chain under the current record.

## Method

One fresh-context referee subagent per card (or per tight pair), given the card's Statement, the
section of `attacks/round65-exponent/exponent-proof.md` it points at, and the cards in its `uses`;
never my reading. Each writes `NN-referee-<id>.md` here and ends with Correct, Gap or Wrong. I
record verdicts in History and set `refereed` only on Correct. S41801 is a literature card: its
referee checks only that the statement matches OAI26 Theorem 1.1, since the OAI26 proofs are
unchecked (the status of S41801 stays as the build decides). S41808 is a computation: the referee
reruns nothing by hand and checks the script logic; I run the script once through run_capped.

## Log

- 2026-12-02 run 3: claim opened.
