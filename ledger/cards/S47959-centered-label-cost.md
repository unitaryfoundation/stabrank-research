---
id: S47959
aliases: [S47959]
kind: lemma
title: "Controlling the dependence cost for all neighbor count distributions"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47953, S47958]
assumes: []
concludes: []
related: [S47955]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/entropy.json, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/verify_coupling.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: d0399e429271f8f9
---

## Statement

Use [[S47958]] inside the boxes of ENTROPY.md, Section 6. Choose the signed table $L$ and the bound $\beta$ of Section 3 of COUPLING.md. Suppose $0<\eta=D\beta<1$ on each side and $\omega/(1-\eta)<1$. Then (7) of ENTROPY.md with the replacements of Section 4 of COUPLING.md gives a valid per-side bound in the estimate for [[S47953]], keeping $K_0$ and the binary information penalty once. The signed table replaces the fourth-power term in (5) of ENTROPY.md.

## Description

Subtract a row term and a column term from the table of net savings. Bound the remaining product by the range of mixed differences and the two count divergences.

## Evidence

COUPLING.md, Sections 3–4. The law at a uniform zero neighbor is obtained by retaining each vertex of count k with probability k/D. The chain rule controls its divergence even if the reference distribution has a different mean.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
