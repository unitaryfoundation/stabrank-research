---
id: S48133
aliases: [S48133]
kind: lemma
title: "One product of corrections pays for a change on every matching word"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48132]
assumes: []
concludes: []
related: [S48127]
proofs: [attacks/auto-S47962-cat-contraction/MASKS23.md, attacks/auto-S47962-cat-contraction/verify_masks23.py, attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/BALANCE.md, attacks/auto-S47962-cat-contraction/verify_balance.py, attacks/auto-S47962-cat-contraction/verify_prefix.py]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 0d81f3d1b1a03b66
---

## Statement

Use the integer labels $z,w=(u,v)$ of Section 13.2 and $32G(w/16)=(a,b)$. Let $E$ be a set of sites on the 25-site path whose complement is nonempty and retains alternating signs. On all words having $A$ on $E$, replace $(a,b)$ by $(a+9u/4,b)$. One product of corrections costing at most $P_{23}P_{25-|E|}$ restores every coefficient. No other term of the expansion has to change.

## Description

The difference is the product $9z_1u/2048$ multiplied by the indicator of the mask. The two corrections have axis directions. Their price multiplies because the endpoint projections act separately.

## Evidence

Section 1 of MASKS23.md checks the identity and the price. The verifier tests the sign condition on the masks used in [[S48134]].

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
