# auto-S40761-referee-multi-cluster-barrier: referee the multi-cluster elimination barriers

Agent C, third claim, started 2026-12-02. Card ids reserved: S42128 to S42159 (the rest of the
block S42120-S42159 assigned to agent C; S42120-S42127 are used by PRs 15 and 20).

## Cards

- S40760: exact 3-cluster symplectic elimination, factor $4^{1/3}$ per state (proved, unrefereed).
- S40761: multi-cluster codimension barrier, $2^{\lceil m/2\rceil}$ floor (proved, unrefereed).
- S41000: universal non-code multi-cluster elimination barrier (proved, unrefereed; uses S40761).

## Why

They are the recorded barriers on S39565 (EXT_gamma), which implies the goal S41800 through the
refereed S41811. Every attempt on S39565 cites them to rule out recursions, yet none is
refereed. Refereeing is the brief's preferred move when a live card's barriers rest on
unrefereed proofs. A direct attack on MESO (S42125, PR 20) was considered first and set aside:
iterating the square-rank transfer with a qubit count only reproduces S2301's exponent
$\sqrt{K\log K}$.

## Method

Fresh-context referees, one per card (S41000 after S40761), each given only the card, the proof
file and the cards in `uses`. Gap or Wrong verdicts are recorded in History; repairs, if any, go
to new cards in the reserved block and to a new referee.

## Log

- 2026-12-02 run 3: claimed (PR 23). Three fresh referees started in parallel: files
  01 (S40760), 02 (S40761), 03 (S41000; it takes S40761 as given, so its effective status
  follows S40761).
- S40761: referee 02 Correct; card set refereed.
