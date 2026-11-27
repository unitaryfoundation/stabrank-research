---
id: S37945
aliases: [S37945]
kind: theorem
title: SM (S37703) implies ESM (S37942) with the same eps and c0 = 1
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37941]
assumes: [S37850]
concludes: [S37942]
related: [S37704, S37943, S37944]
proofs: [attacks/round57-layer-three/09-referee-04.md]
referees: []
superseded_by:
tags: [W-state, third-layer, reduction, sharing, existence-form]
lean:
statement_sha: 40f4599589f97f95
---

## Statement

If [[S37703]] holds with exponent $\epsilon$, then [[S37942]] holds with the same $\epsilon$ and $c_0=1$.

## Description

Reduction card. For $\lceil m/2\rceil+2\le c\le m$ (inside SM's range $\frac m2+1\le c\le m$), SM gives an optimal $T$ of $W_m\otimes W_m\otimes W_c$, a move $M$ (composition of $\frac12(I-\lambda Q)$ and contractions $\langle b|_i$) with $M\phi_c=\kappa\phi_{c-r}$, $\kappa\ne0$, after an identification of the uncontracted qubits, and an integer $1\le r\le c-\frac m2$, i.e. $r\le c-\lceil m/2\rceil$; so $M$ is an admissible move of length $r$ in the sense of [[S37941]]. Its kill count is at most its drop: the nonzero images $Mt$ span a space of dimension at most $|T|-|\{t:Mt=0\}|$. Hence $|T|-\dim\operatorname{span}\{Mt\}\ge|\{t:Mt=0\}|\ge r\,m^{1+\epsilon}$. SM is a special case of ESM, and S37704 a corollary of [[S37943]].

## Evidence

`attacks/round57-layer-three/09-referee-04.md`, Section 1.4.

## History

- 2026-11-23 created by the round-57 referee of line 04 (`09-referee-04.md`).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
