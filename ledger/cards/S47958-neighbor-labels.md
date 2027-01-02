---
id: S47958
aliases: [S47958]
kind: lemma
title: "Making neighboring zero blocks more likely to be chosen together"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47953, S47954]
assumes: []
concludes: []
related: [S47949]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/entropy.json, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/verify_coupling.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: 843616fd7de8b354
---

## Statement

In the matched code of [[S47954]] use the conditional law of Section 1 of COUPLING.md, with scores in $[0,1]$ and parameters satisfying (8). For each word, the marginal law at every block stays unchanged. On a set of matchings of probability tending to one, the upper bound on the charge of [[S47953]] per edge obtained from (2)–(4) of ENTROPY.md can be reduced by
$$
 hz\,\mathbb E_P D_{kl}
$$
up to $o(1)$, with $D_{kl}$ from (9) of COUPLING.md. This holds uniformly over distributions on subsets of each word class. Here the independent-label bound uses (4) with the last divergence discarded and the same reference tables.

## Description

Draw the left labels independently. Tilt the right probabilities using a sum of centered scores on their left neighbors. Condition on all left labels to bound the entropy lost on the right.

## Evidence

COUPLING.md, Sections 1–2. Repeated neighbors affect a vanishing fraction of vertices. The Taylor bound includes the mixed terms in the fourth moment of each sum.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
