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

- 2026-12-02 run 3: claim opened (pull request 21). Overlap check after opening: no other claim.
- Ran `verify-exponent.py` through `scripts/run_capped.py --gib 2` (exit 0, peak RSS under 0.01
  GiB). Output: RM(2,7) weight counts {0: 1, 32: 10668, 48: 5291328, 56: 112881664,
  64: 300503590, 72: 112881664, 80: 5291328, 96: 10668, 128: 1}; certified exponent
  312059745/23309949007 = 0.013387405734, as S41809 states.
- Five fresh-context referees started: 01/02 (S41802, S41803), 03/04 (S41804, S41805),
  05/06 (S41806, S41807), 07/08 (S41808, S41809, with the script output above), 09 (S41801
  against the OAI26 statement only).
- All verdicts Correct (files 01 to 08); S41802 to S41809 set to refereed with History lines.
  09 confirms that S41801 matches OAI26 Theorem 1.1(1)-(3) but checks no preprint proof, so
  S41801 stays `proved` (History line only). S41806 gained a second `proofs` anchor (the
  S41807 section of the note), where its final inequality is derived, as referee 05 noted.
- After the rebuild, every card in the c_T chain (S41802-S41809, S41813-S41823, the record
  S41816 included) has the effective status `proved` via S41801 alone: the only unchecked input
  under the project's explicit exponent is now the OAI26 preprint itself.
- Minor points from the referees, not acted on (Statements are immutable): S41804 does not
  name the swaps $S_h$; the note uses $K$ in two senses; the verifier relies on `assert`.
- Next (not this claim): a check of the OAI26 proof of Theorem 1.1 would make the chain
  refereed end to end.
