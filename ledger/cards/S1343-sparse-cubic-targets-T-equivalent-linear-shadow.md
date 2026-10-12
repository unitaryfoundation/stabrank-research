---
id: S1343
aliases: [S1343]
kind: proposition
title: sparse cubic phase states and zero sets - T-equivalent (ring cubic) and F2 shadow at most the number of monomials plus 1
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0302, S1340]
related: [S0023, S0822, S1347]
proofs: [attacks/round29-depth/37-orthogonal-targets.md, "literature: Gidney-Fowler, Quantum 3, 135 (2019), arXiv:1812.01238 (catalysed CCZ + T -> 3 T by Clifford and Pauli measurement; used only for the lower half of (4))"]
referees: [attacks/round29-depth/40-referee-37.md]
superseded_by:
tags: [targets, cubic, F2-shadow, T-count, round29]
lean:
statement_sha: a108faf0921080a8
---

## Statement

Let $c$ be an $\mathbb F_2$-polynomial of degree $\le3$ with $s$ monomials, $s_3$ of them of degree $3$. Then (1) $|\chi(z_c)-\chi(\phi_c)|\le1$; (2) $\chi(\phi_c)\le\chi(T^{\otimes4s_3})$; (3) $\rho_2(z_c)\le s+1$, and $\rho_2(z_{c_{\rm ring}})\le\lceil n/2\rceil+1$ for $n\ge4$; (4) for $n\ge5$, $\frac12\chi\big(T^{\otimes(2\lfloor n/5\rfloor+1)}\big)\le\chi(\phi_{c_{\rm ring}})\le\chi(T^{\otimes4n})$.

## Description

(1) $z_c=\frac12(\mathbf 1+\phi_c)$ and $\phi_c=2z_c-\mathbf 1$. (2) each cubic monomial is a $CCZ=(I\otimes I\otimes H)\,\mathrm{Toffoli}\,(I\otimes I\otimes H)$ on $|+\rangle$'s, a Toffoli costs four magic states by the gadget of [[S0302]], lower-degree monomials are Clifford. (3) $z_c\equiv1+c\pmod2$ and every monomial is a flat indicator; for the ring, $x_ix_{i+1}x_{i+2}+x_{i+1}x_{i+2}x_{i+3}=\mathbf 1_{\{x_{i+1}=x_{i+2}=1,\ x_i+x_{i+3}=1\}}$ pairs the $n$ monomials into $\lceil n/2\rceil$ flats. (4) postselect $x_i=0$ on the qubits $i\equiv3,4\pmod5$ and $i\ge5\lfloor n/5\rfloor$: the surviving monomials are exactly $x_{5j}x_{5j+1}x_{5j+2}$, leaving $|CCZ\rangle^{\otimes\lfloor n/5\rfloor}$ (times $|+\rangle$'s, up to a scalar); Gidney-Fowler catalysis (Quantum 3, 135 (2019); `LITERATURE.md` section 7) gives $\chi(T^{\otimes(2m+1)})\le2\chi(|CCZ\rangle^{\otimes m})$. Reading: these targets are $T^{\otimes n}$ in disguise with linear T-count, and the ledger's $\mathbb F_2$ tools cap at $O(s)=O(n)$ on them (the linearity-blind cap of [[S0023]]); closure is void because the support has density about $1/2$. The tensor rank of a cubic form enters only for dense cubics, whose T-count is superlinear.

## Evidence

`attacks/round29-depth/37-orthogonal-targets.md` sections 1 (iii) and 3 (a), (b); exact values $\rho_2(z_{c_{\rm ring}})=2,3,3,4$ at $n=3..6$ in [[S1347]].

## History

- 2026-10-10 created in round 29 by route 37.
- 2026-10-10 refereed Correct by round 29 route 40 (`attacks/round29-depth/40-referee-37.md` section S1343): (1)-(3) and the postselection in (4) re-derived (the ring pairing needs $n\ge4$; the surviving triples are exactly $\{5j,5j+1,5j+2\}$, wrapping triples are killed); the lower half of (4) is literature-dependent (Gidney-Fowler catalysis, applied as in `LITERATURE.md` section 7, circuit not re-derived), and `proofs` now names it. Status set to refereed.
