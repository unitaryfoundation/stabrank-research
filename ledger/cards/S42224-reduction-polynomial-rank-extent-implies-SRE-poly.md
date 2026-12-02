---
id: S42224
aliases: [S42224]
kind: theorem
title: reduction - polynomial rank-extent (S42120) gives a positive answer to S42221 with degree 4C
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42221-sre-poly-te
uses: [S2301, S41400, S41480]
assumes: [S42120]
concludes: [S42221]
related: [S39565, S42121, S42223]
proofs: [attacks/auto-S42221-sre-poly-te/README.md#01-lipschitz-and-te]
referees: [attacks/auto-S42221-sre-poly-te/referees.md#02-referee]
superseded_by:
tags: [stabilizer-renyi, extent, rank-extent, reduction]
lean:
statement_sha: 581e3f087687dbf5
---

## Statement

If $\mathcal S_{\rm opt}(k)\le Ak^C$ for every $k\ge1$ (a positive answer to [[S42120]], with $\mathcal S_{\rm opt}$ as in [[S39565]]), then every unit vector $|f\rangle$ on any number of qubits satisfies $\Psi_2(|f\rangle)\ge A^{-4}\chi(|f\rangle)^{-4C}$.

## Description

$\Psi_2\ge F_S^4$ ([[S41400]](4)), $F_S\ge\xi^{-1}$ ([[S41480]](3)), and $\xi(f)\le\mathcal S_{\rm opt}(\chi(f))$ for unit $f$. So [[S42221]] is no stronger than [[S42120]]; the converse is not known.

## Evidence

`attacks/auto-S42221-sre-poly-te/README.md#01-lipschitz-and-te`, Proposition 3.

## History

- 2026-12-02 proved by agent E (claim S42221, PR 82).
- 2026-12-02 refereed Correct with minor fixes by a fresh-context referee (`02-referee.md`): the open S39565, cited only for the definition of $\mathcal S_{\rm opt}$ (identical in [[S42120]]), moved from `uses` to `related`, with [[S2301]] (extent) in `uses`.
