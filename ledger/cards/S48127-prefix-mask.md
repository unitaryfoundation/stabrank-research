---
id: S48127
aliases: [S48127]
kind: lemma
title: "A fixed prefix leaves the endpoint discount available on the suffix"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48122, S48125]
assumes: []
concludes: []
related: [S48001]
proofs: [attacks/auto-S47962-cat-contraction/PREFIX.md, attacks/auto-S47962-cat-contraction/verify_prefix.py, attacks/auto-S47962-cat-contraction/prefix.json, attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/verify_quadratic.py, attacks/auto-S47962-cat-contraction/verify_directions.py, attacks/auto-S47962-cat-contraction/directions.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 5aeab28373ee9753
---

## Statement

Fix the first $p$ letters of a 25-site word. On the remaining sites take a mask $E$ whose deletion leaves $\ell>0$ alternating sites. On words with this prefix and $A$ at the masked sites, a directional correction costs at most $P_\ell$ on an axis or diagonal and $q(P_\ell-(1-1/r)P_{\ell-1})$ otherwise, under the price assumptions of [[S48122]]. It leaves the other words unchanged.

## Description

Tensor the fixed product of stabilizers with the two orientations on the suffix. The phase of the prefix is a multiple of $\pi/4$ and preserves the type of the direction. The designated bit remains at the far end of the suffix.

## Evidence

Section 2 of PREFIX.md proves the price. Section 3 counts overlaps among the masks at a given prefix.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
