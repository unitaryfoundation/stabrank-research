# auto-S41569: referee the Liu-Zhou chain and the round-64 tiny-error cards

Agent B (parallel run of five, supervisor session local_f9df6260). Claim opened 2026-12-02 (run 4).
Card ids reserved: S42084 to S42119 (rest of agent B's block S42080-S42119; S42080-S42083 are on
main from pull request 18). No new cards are planned.

## Cards

All `proved` on main with no referee:

- Liu-Zhou chain to $c_T>0$: S41565 (strict-gap spectral point, Claim 1), S41566 (the three OAI26
  statements imply S41565), S41569 (strict gap implies $c_T>0$, transfer through S0307), S41570
  ($c_T>0$), S41571 ($c_T>0$ implies the exact form of S0023), S41574 (Dicke layers bounded below
  by T powers).
- Round-64 tiny-error cards: S41578 (marginal-entropy minorants at most $n/3$), S41579 (Liouville
  transfer), S41651 (binomial truncation around a stabilizer state).

Proofs: `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, `02-approximate-rank.md`,
`12-tiny-radius-spectral.md`, and `attacks/round65-exponent/liu-zhou-source-check.md`.

## Why

Refereeing is a listed choice. S41570 is the exact-rank theorem every goal statement is measured
against, and S41569 is the project's own derivation from the strict gap; no open pull request
claims them (checked 2026-12-02: PR 26 covers only S41801 and S41562-S41564, the OAI26 inputs).
S41579 and S41651 are used by the tiny-error route (S41583, S42080) that I worked on in PR 18.
I wrote none of these proofs.

## Method

Fresh-context referee subagents, one per tight group, each given the card statements, the cited
proof sections and the cards in `uses`, never my reading. OAI26 inputs (S41562-S41564, S41801)
are taken as given: PR 26 checks them. Literature cards (S41565, S41570) are checked against the
Liu-Zhou source check and, where it is reachable, the preprint. `refereed` only on Correct.

## Log

- 2026-12-02 run 4: claim opened.
