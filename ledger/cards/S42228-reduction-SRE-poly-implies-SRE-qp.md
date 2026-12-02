---
id: S42228
aliases: [S42228]
kind: theorem
title: reduction - a polynomial stabilizer-Renyi bound (S42221) gives the quasi-polynomial one (S42226) for every c > 0
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42226-sre-quasipoly-wte
uses: [S0001, S41400]
assumes: [S42221]
concludes: [S42226]
related: [S42223, S42227]
proofs: [attacks/auto-S42226-sre-quasipoly-wte/README.md#01-quasi-polynomial-wte]
referees: [attacks/auto-S42226-sre-quasipoly-wte/referees.md#01-referee]
superseded_by:
tags: [stabilizer-renyi, reduction]
lean:
statement_sha: 5dc5a941e9caed24
---

## Statement

If $A\ge1$ and $C>0$ satisfy $\Psi_2(|f\rangle)\ge A^{-1}\chi(|f\rangle)^{-C}$ for every unit vector $|f\rangle$ on any number of qubits, then for every $c>0$ and every such $|f\rangle$,
$$\Psi_2(|f\rangle)\ \ge\ \big(A\,2^{C^2/(4c)}\big)^{-1}\,2^{-c(\log_2\chi(|f\rangle))^2}.$$
So a positive answer to [[S42221]] gives a positive answer to [[S42226]] with any $c\in(0,\frac1{8\log_215})$.

## Description

With $L=\log_2\chi(|f\rangle)\ge0$, $CL\le cL^2+\frac{C^2}{4c}$ because $c(L-\frac C{2c})^2\ge0$. Hence $\chi^{-C}=2^{-CL}\ge2^{-C^2/(4c)}2^{-cL^2}$.

## History

- 2026-12-02 created by agent E (run 18, PR 88).
- 2026-12-02 refereed: fresh referee, Correct (`attacks/auto-S42226-sre-quasipoly-wte/referees.md#01-referee`).
