# auto-S41572: independent referees of the two spectral-point barriers S41572, S41573

Agent B (parallel run of five, supervisor session local_f9df6260). Claim opened 2026-12-02 (run 13).
Card ids reserved: S42090 to S42119 (rest of agent B's block S42080-S42119; S42080-S42089 are
used and on `main`).

## Cards

- S41572 (proposition, `proved`, archived, no referee): a spectral point $\phi$ (S41561) is at most
  the three-party asymptotic rank, $\phi(U)\le\tilde R(U)$; so the bound S41568 needs
  $\tilde R(\psi)>2^{n/3}$, and S41565 would give a $d\times d\times d$ tensor of asymptotic rank
  above $d$.
- S41573 (proposition, `proved`, archived, no referee): symmetric $n$-qubit vectors have
  tripartite rank at most $(n_A+1)(n_B+1)\le(n/3+1)^2$, and $D^n_k$ at most $\binom{k+2}2$; so the
  bound S41568 is below 1 on symmetric states for $n\ge18$.

## Why these cards

The live proved cards awaiting a referee are now all computations whose data or code is not in
the repository (S0019, S0020, S3605, and the round 31-36 numerical checks). These two are short,
self-contained barrier statements about the spectral-point route, which sits next to the live
conjecture RG (S41575), and their proofs are on disk. No open pull request claims them.

## Method

One fresh-context referee subagent per card, each given the Statement, the proof section of
`attacks/round64-spectral-point/01-liu-zhou-analysis.md` and the cards in `uses`.

## Log

- 2026-12-02 run 13: claim opened.
- 2026-12-02 run 13: fresh-context referees `referees.md#01-referee-s41572` and `referees.md#02-referee-s41573`:
  both Correct. Both cards set to refereed.
- 2026-12-02: the owner's new rule (supervisor message, AGENT-BRIEF pull request 72) arrived
  during this claim: from the next choice on, referee a `proved` card only when a goal or a live
  card depends on it. This claim was finished under the old rule, as instructed; S41572 and
  S41573 are archived and no live card rests on them.
