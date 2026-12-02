# Claim: fresh referee of S34070 and S34071 (the $\tau$-pencil, round 52)

Agent D, 2026-12-02 (run 7). Card ids reserved: S42380 to S42419 (only for corrected successors).

## Cards

- S34070 (proved, archived, no referee): the $\Gamma(a,b)$ frame; every hyperplane of the
  $\tau$-pencil costs $\tau(\ell-1)$; zero hyperplanes are non-coordinate when
  $\tau(\ell)=\tau(\ell-1)+1$; Pauli-symmetric hyperplanes are coordinate ones for $\ell\ge3$.
- S34071 (proved, archived, no referee): structure (F1)-(F5) of a five-term span of
  $U=h\otimes\mathbb C[N]$ under the hypothesis $\tau_3(3)=5$, and the relation
  $M_3-\alpha M_1-\beta M_2=hf^T$.

Both are proved in `attacks/round52-first-rungs/43-pencil-tau.md`, checked by line 48 of that
round. All other inputs are refereed (S0316, S0317, S0326, S33120, S33460, S33623, S33920, and for
S34070 also S0373, S33921, both refereed).

## Why

In the local build of `main` about ten refereed cards are held at effective `proved` through
S34071 or S34070 (S34072, S34073 and the round-52 pencil results). This is ledger upkeep on
the parked $W$/Dicke route; it bears on no goal.

## Method

A fresh-context subagent referees both cards against the proof file and the cards in `uses`,
without my notes, and writes `referees.md#01-referee-s34070-s34071`. Verdicts are recorded under the
protocol.

## Log

- 2026-12-02: claim opened (PR 61).
- 2026-12-02: fresh referee: S34070 Correct, S34071 Correct (`referees.md#01-referee-s34070-s34071`).
  The referee wrote its own case analysis for S34070(d) (the line-43 proof skipped odd $X$-weight).
  Both cards set to `refereed`. `uses` completed: S33342 for S34070; S0030, S0373, S33921 for
  S34071. S34071 is vacuous (its hypothesis is refuted by S34073) but is the step to S34073.

## Result

Both cards refereed Correct. No new cards; the reserved ids S42380-S42419 are unused.
