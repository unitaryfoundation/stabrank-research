---
id: S35002
aliases: [S35002]
kind: computation
title: exhaustive exact check that the subspace rank of (|0> + 2|1>) tensor C^2 is 4 and of (|0> + 2|1>) tensor C^4 is 7
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34640]
assumes: []
concludes: []
related: [S34641, S34642, S34430, S35000]
proofs: [attacks/round52-first-rungs/numerics/NV-verification.md]
referees: [attacks/round52-first-rungs/numerics/NV-referee.md]
superseded_by:
tags: [computation, verification, exact, pencil, subspace-rank, magic-qubit]
lean:
statement_sha: d811bae945865a8c
---

## Statement

Let $\phi=|0\rangle+2|1\rangle$ and, for a subspace $U$, let $\chi_{\rm sub}(U)$ be the least number of stabilizer states whose span contains $U$. Then no three two-qubit stabilizer states span a space containing $\phi\otimes\mathbb C^2$, and no six three-qubit stabilizer states span a space containing $\phi\otimes\mathbb C^4$. Hence $\chi_{\rm sub}(\phi\otimes\mathbb C^2)=4$ and $\chi_{\rm sub}(\phi\otimes\mathbb C^4)=7$.

## Description

Computer confirmation, for this $\phi$, of the values proved by hand in [[S34640]] (upper bound $7$ by its explicit family, also rechecked in [[S35000]]). Method: $\pi(S)=2S_0-S_1$ ($S_i$ the slice at $q_1=i$) has kernel exactly $\phi\otimes\mathbb C^{2^{n-1}}$, and a family $F$ spans a space containing $U=\ker\pi$ iff $\dim\mathrm{span}F-\dim\pi(\mathrm{span}F)=\dim U$. On two qubits all $\binom{60}3$ triples fail. On three qubits no stabilizer state lies in $U$, so a family of at most $6$ states would need $\dim\pi(\mathrm{span}F)\le2$; over each of the $780$ distinct $\pi$-lines the stabilizer states span at most $2$ dimensions (5 needed), and over each of the $225830$ planes spanned by two $\pi$-lines at most $4$ (6 needed). Ranks exact over $\mathbb Z[i]$. The clause $\chi_{\rm sub}(W_3\otimes\mathbb C^4)\ge7$ and the general-$\phi$ clause of [[S34640]] were not computed. Run time $19$ s.

## Evidence

`attacks/round52-first-rungs/numerics/NV-verification.md`, Section 1.8; script `numerics/nv_clifford.py` with argument `1`; log `numerics/logs/nv_clifford_exh.log`.

## History

- 2026-11-22 created in round 52 by numerics task NV.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/numerics/NV-referee.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
