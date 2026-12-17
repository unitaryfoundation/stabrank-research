---
id: S47973
aliases: [S47973]
kind: theorem
title: "Pairing terms across copies gives exact T exponent below 0.3945875"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0002, S0007, S0300, S0330, S0362, S47968, S47971, S47972]
assumes: []
concludes: []
related: [S0006, S47970]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, cat, upper-bound, exact-rank, symmetric]
statement_sha: cb7c3b09159cf69c
---

## Statement

With $q=13160741/10^7$ and $B'=62100497942464676189443+1540529742949037530176q-145649\cdot3^{48}/10^8$, the exact exponent for powers of T satisfies $c_T\le\log_2(B')/192<0.3945875$.

## Description

Use the unmasked 23-site and 25-site expansions of [[S47972]]. For fourteen pairs of first-block labels the two associated second-block states have a cheaper joint preparation. Pair the occurrences across copies. Accounting for the possible imbalance separately for each pair costs just $2^{14}$ overall. The remaining one-qubit controls use [[S0362]].

## Evidence

Section 14. For each of the fourteen joint expansions the verifier checks the weighted price over all $98^2$ pairs of second-block labels. The rounded savings sum to $145649\cdot3^{48}/10^8$. The final power comparison is $(B')^{1250}<2^{94701}$.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
