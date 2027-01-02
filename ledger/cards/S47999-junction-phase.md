---
id: S47999
aliases: [S47999]
kind: lemma
title: "The last T phase can pass through a literal A into a neighboring path"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47989, S47992, S47994, S47995]
assumes: []
concludes: []
related: [S47997, S48000]
proofs: [attacks/auto-S47962-cat-contraction/JUNCTION.md, attacks/auto-S47962-cat-contraction/verify_junction.py, attacks/auto-S47962-cat-contraction/verify_quadratic.py, attacks/auto-S47962-cat-contraction/quadratic.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 8c2eee05b76e9bf4
---

## Statement

In the 23-site and 25-site construction place the final projection at the joining site on the first path. For the $m_z$ first words of label $z$, let $\theta_z$ be the fraction ending in $A$. With $p(T)=x$ the cost for each such group and state $V$ on the second path is at most $xm_z[(1-\theta_z)p(V)+\theta_z p(DV)/x]$, where $D=\operatorname{diag}(1,\zeta^{-1})$ acts at the incident port of the second path. In the averaged price the bound for a general correction is reduced by $\theta_z q(1-1/x)P_{24}$.

## Description

All six bits in $A$ agree. The bra between the paths enforces equality at the two ports. This lets us put the phase on the second path. Independently averaging the two prices in a product gives the product of the averages on simple tensors and is subadditive on arbitrary sums.

## Evidence

JUNCTION.md Sections 1–3. The multiplicity for an end letter $A$ is the label count at length 22.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
