---
id: S37944
aliases: [S37944]
kind: theorem
title: ESh (S37785) implies ESM (S37942) with the same eps and c0 = 1/2
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0337, S37941]
assumes: [S37785]
concludes: [S37942]
related: [S37786, S37943, S37945]
proofs: [attacks/round57-layer-three/09-referee-04.md]
referees: []
superseded_by:
tags: [W-state, third-layer, reduction, sharing, existence-form]
lean:
statement_sha: b2b89ca5299c5c7e
---

## Statement

If [[S37785]] holds with exponent $\epsilon$, then [[S37942]] holds with the same $\epsilon$ and $c_0=\frac12$.

## Description

Reduction card. Let $\lceil m/2\rceil+2\le c\le m$ (inside the range $[m/2,m]$ of ESh). ESh gives an optimal $T$ of $\phi_c=W_m\otimes W_m\otimes W_c$ and $\Pi=\frac12(I+\epsilon'Q)$ with two $X$-ones $i\ne j$ of $Q$ in the third block and drop $\ge m^{1+\epsilon}$. Put $M=\langle0|_i\langle0|_j\Pi$, $r=2\le c-\lceil m/2\rceil$. For $z$ with $z_i=z_j=0$, $(Q\phi_c)(z)$ is a phase times $\phi_c(z+u)=0$, so $M\phi_c=\frac12\phi_{c-2}$ after identifying the remaining third-block qubits with a block of $c-2$: $M$ is an admissible move of length $2$ in the sense of [[S37941]]. And $\dim\operatorname{span}\{Mt\}\le\dim\operatorname{span}\{\Pi t\}=|T|-\mathrm{drop}$, so $|T|-\dim\operatorname{span}\{Mt\}\ge m^{1+\epsilon}=\frac12\cdot2\cdot m^{1+\epsilon}$. ESh is therefore a special case of ESM; [[S37786]] becomes a corollary of [[S37943]] (with $\lfloor m/2\rfloor-1$ stages of gain $\frac12m^{1+\epsilon}$ per coordinate instead of $\lfloor m/4\rfloor$ stages of gain $m^{1+\epsilon}$ per two coordinates).

## Evidence

`attacks/round57-layer-three/09-referee-04.md`, Section 1.4.

## History

- 2026-11-23 created by the round-57 referee of line 04 (`09-referee-04.md`).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
