---
id: S48032
aliases: [S48032]
kind: proposition
title: "Postselection estimates for quotients of at most six checks"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48030, S48031]
assumes: []
concludes: []
related: [S41673]
proofs: [attacks/auto-S41673-three-state-capture/CHECKS.md, attacks/auto-S41673-three-state-capture/verify_checks.py]
referees: []
superseded_by:
tags: [T-state, capture, stabilizer-codes]
statement_sha: 0ae70837392715b9
---

## Statement

Suppose all lost sites in [[S48030]] are full and $k\le6$. With $\kappa=-\log_2 F$, if $m/k\le1/\kappa$ then $2^k\theta(B)\ge F^{-m}\theta(V)$. Otherwise $\sum_{g\ne0}\max(0,-y_g)2^{-w_g/2}(1+0.641w_g/m)<0.985$.

## Description

Use independent representatives and either the sum of absolute contributions, a second moment or a direct bound on the negative terms. The integral weight cutoff is five in the last range.

## Evidence

CHECKS.md, Section 4.3. The script verify_checks.py checks all 16,739 maps in the five rows with rational bounds.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
