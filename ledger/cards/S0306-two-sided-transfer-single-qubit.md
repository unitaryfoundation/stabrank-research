---
id: S0306
aliases: [S0306]
kind: theorem
title: two-sided transfer, one qubit: c_T/3 <= c_psi <= 4 c_T, chi(T^m) <= 2 chi(psi^(3m)), chi(psi^m) >= chi(T^floor(m/3))/2
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0300, S0304, S0305]
related: [S0302, S0307, S0023]
proofs: [writeup/series/01b_converse_transfer.tex, "literature: mehraban2024quadratic and gosset2026state in writeup/series/refs.bib (the quadratic magic-state bound)"]
referees: [attacks/round36-referee/referee-N70.md]
superseded_by:
tags: [T-state, transfer, converse, exponent]
statement_sha: fd88d31da261cab4
---

## Statement

For every non-stabilizer single-qubit vector $\psi$ and every $m\ge1$: $\chi(T^{\otimes m})\le2\chi(\psi^{\otimes3m})$, $c_T\le3c_\psi$, and $c_T/3\le c_\psi\le4c_T$. Hence $c_\phi\le12c_\psi$ for any two non-stabilizer single-qubit vectors, the exponent of one is positive if and only if the exponent of every one is, and $\chi(\psi^{\otimes m})\ge\frac12\chi(T^{\otimes\lfloor m/3\rfloor})=\Omega(m^2/\log^2m)$.

## Description

Note 1b, Theorems 2 and 3. Lower half from [[S0305]] with $k=\lfloor m/3\rfloor$ and monotonicity of $\chi(\psi^{\otimes m})$ in $m$; upper half is Note 1, Corollary 2, item 3 ([[S0304]]), valid for every single-qubit $\psi$. The $\Omega(m^2/\log^2m)$ is the published magic-state bound transported through the converse, so every non-stabilizer single-qubit product state has a quadratic lower bound. The constants are discussed in Note 1d: $1/3$ improves to $1$ for states with algebraically independent amplitude ratios, no catalyst-free extraction exists when $\sqrt2\notin\mathbb Q(a/b)$, and six copies per CCZ is the minimum for a universal protocol in the algebraic case. Not carded separately.

## Evidence

`writeup/series/01b_converse_transfer.tex` (Theorems 2 and 3); constants in `writeup/series/01d_transfer_constants.tex`.

## History

- 2026-10-02 card created from Note 1b of the Dicke series.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N70.md`): Correct. All identities of the four lemmas recomputed by hand; $k$-choice, monotonicity and Fekete check; $\Omega(m^2/\log^2m)$ is arXiv:2411.04790v3 footnote 8 (for $\chi_\delta$, and $\chi\ge\chi_\delta$). |
