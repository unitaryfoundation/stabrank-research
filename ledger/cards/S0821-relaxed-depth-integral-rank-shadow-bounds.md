---
id: S0821
aliases: [S0821]
kind: lemma
title: relaxed depth is integral rank of varpi^e t; the F2 shadow bounds relaxed depth 0 and 1
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0741, S0820]
related: [S0175, S0176, S0240, S0060]
proofs: [attacks/round29-depth/11-enlargement.md]
referees: [attacks/round29-depth/18-referee-11.md, attacks/round36-referee/referee-N37.md]
superseded_by:
tags: [relaxed, integral-rank, shadow, round29]
statement_sha: 5ee15fb22e150ec9
---

## Statement

For integral $t$ on $n$ qubits and $K\ge\chi(t)$: (i) $e^{(K)}(t)\le e$ iff $\chi_R(\varpi^et)\le K$; (ii) $\chi_R(t)\ge\rho_2(t\bmod\varpi)$; (iii) $\chi_R(\varpi t)\ge\frac12\rho_2(t\bmod\varpi)$; (iv) $\chi_R(fg)\le\chi_R(f)\chi_R(g)$ for pointwise products and $\chi_R(f\otimes g)\le\chi_R(f)\chi_R(g)$. In particular $e^{(K)}(t)\ge2$ whenever $K<\frac12\rho_2(t\bmod\varpi)$.

## Description

(i) A lattice-maximal basis of $V'$ ([[S0101]]) has $\dim V'$ states and $R$-span $L_S(V')$. (ii) Phases are $\equiv1$ mod $\varpi$. (iii) $R/2R=\mathbb F_2[\varpi]/(\varpi^2)$ and $i^\lambda(-1)^q\equiv1+\varpi\lambda$ mod $2$, so the $\varpi$-digit of $\sum r_is_i$ is a sum of at most $2K$ flat indicators. The argument stops at depth $2$: mod $\varpi^3$, $(-1)^q\equiv1+\varpi^2q$ carries the quadratic.

## Evidence

`attacks/round29-depth/11-enlargement.md` Lemma 0.2.

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 refereed Correct by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 2): (i) both directions via S0101; (ii) $\mu_4\equiv1$ mod $\varpi$; (iii) $R/2R=\mathbb F_2[\varpi]/(\varpi^2)$, $i\equiv1+\varpi$, digit count $\le2K$; (iv) products of Clifford phases. Directions of all inequalities checked. Reading S0060's $\rho_2$ as this $\mathbb F_2$ flat rank (its "$\mathbb F_2$ shadow"), (ii) gives $\chi_R(\mathbf 1_{\Lambda_k})=\Omega((n/\log n)^k)$ (remark, not part of the Statement). Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N37.md`): Correct. All four clauses and the depth-2 corollary re-derived; the $\mathbb F_2[\varpi]/(\varpi^2)$ digit count gives at most $2K$ flats. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
