---
id: S47964
aliases: [S47964]
kind: proposition
title: "Five copies of the six-leaf shared-bit term cost at most 191163085434553 stabilizers"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0002]
assumes: []
concludes: []
related: [S47962, S47963, S0007]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, cat, upper-bound, exact-rank]
statement_sha: 3536bcf2d2a43375
---

## Statement

Let $g=\sum_{x\in\mathbb F_2^5,\ |x|\ {\rm even}}i^{|x|/2}|x\rangle$ be the unnormalized five-qubit magic cat ([[S0002]]), with $\bar g$ its coordinatewise complex conjugate. For $F=|0\rangle g^{\otimes6}-i|1\rangle\bar g^{\otimes6}$ we have
$$
 \chi(F^{\otimes5})\le 191\,163\,085\,434\,553.
$$

## Description

Two conjugate corrections cancel three classes of words. Terms of the two corrections on complementary bit strings can share one stabilizer because their coefficients have a fourth-root ratio. A $4\times4$ table reduces the cost of the remaining fifteen factors in each pair.

## Evidence

Sections 2, 3 and 6.1–6.3. The verifier checks the table and all phase conditions on its entries, plus two counts of the cancelled words.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
