---
id: S44783
aliases: [S44783]
kind: theorem
title: reduction - the code conjecture CODE (S44781) with constants A, C gives the singly exponential floor EXPFLOOR (S44780) with constants A+2, C+1
status: proved
priority: normal
date: 2026-12-03
round: attacks/auto-S43822-singly-exponential-floor
uses: [S44782]
assumes: [S44781]
concludes: [S44780]
related: [S44621, S41668]
proofs: [attacks/auto-S43822-singly-exponential-floor/03-code-projection.md]
referees: []
superseded_by:
tags: [conditioning, reduction]
lean:
statement_sha: 86cf21ecac208abe
---

## Statement

If [[S44781]] holds with constants $(A,C)$, then [[S44780]] holds with constants $(A+2,C+1)$. Precisely, every linearly independent list of $k$ unit stabilizer states, on any number of qubits, has $\lambda_{\min}(G)\ge e^{-1}2^{-Ak^{C+1}}\ge2^{-(A+2)k^{C+1}}$.

## Description

**Proof.**
- Take a separating $Q$ with $s\le Ak^C$ logical qubits, as given by [[S44781]].
- Part 2 of [[S44782]] gives $\lambda_{\min}(G)\ge e^{-1}2^{-ks}\ge e^{-1}2^{-Ak^{C+1}}$.
- Finally $e^{-1}>2^{-2}\ge2^{-2k^{C+1}}$.
- The constants meet the requirements of [[S44780]]: $A+2\ge1$ and $C+1\ge1$.

With the strong form $s\le k-1$ the floor is $e^{-1}2^{-k(k-1)}$. Compare [[S41668]], which gives about $e^{-0.549k}$ from above, and [[S44621]], doubly exponential from below.

## Evidence

Proof above; the code floor is in `03-code-projection.md`.

## History

- 2026-12-03 proved by agent B (claim S43822, PR 149); awaiting a referee.
