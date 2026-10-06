---
id: S0331
aliases: [S0331]
kind: theorem
title: S(n) <= 4 * 3^((n-3)/4); c_T <= c_sym <= log2(3)/4 = 0.3962; every symmetric vector has rank <= 4 * 3^((n-3)/4)
status: deprecated
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0300, S0304, S0330, S0332, S0333]
related: [S0006, S0304]
proofs: [writeup/series/02e_spanning_beyond_13.tex, attacks/dicke-program/proofs/spanning_search/RESULTS.md]
referees: []
superseded_by: S0362
tags: [spanning, T-state, upper-bound, exponent]
statement_sha: fdd1f93474bc0343
---

## Statement

$S(n)\le4\times3^{(n-3)/4}$ for every $n\ge1$; hence $c_{\mathrm{sym}}\le\log_2(3)/4=0.39624\ldots$, every permutation-symmetric vector $\psi$ on $n$ qubits (every Dicke state, every $\phi^{\otimes n}$ with $\phi$ a single-qubit state) satisfies $\chi(\psi)\le4\times3^{(n-3)/4}<1.755\times2^{0.39624n}$, $\chi(D^{2m}_m)\le4\times3^{(2m-3)/4}$, and $c_T\le c_{\mathrm{sym}}\le\log_2(3)/4$. With the exact values for $n\le6$ and the certificates for $7\le n\le14$: $S(15..22)\le108,135,162,216,324,405,486,648$, $S(25)\le1458$, $S(30)\le5832$.

## Description

Note 2e, Corollaries 4 and 5: iterate the lift [[S0330]] from the base cases [[S0333]] and [[S0332]] ($S(n)\le3^aS(n-4a)$, best $a$). The exponent equals the record magic-state bound of Qassim, Pashayan, and Gosset, now for the whole symmetric subspace; symmetric product states previously had only $2^{m/2}$. Explicit sets of the stated sizes exist for $15\le m\le20$ and pass the independent verifier of Note 2d. The layer-constant corollary is [[S0334]].

## Evidence

`writeup/series/02e_spanning_beyond_13.tex` (Corollaries 4 and 5); explicit sets and verification log `attacks/dicke-program/proofs/spanning_search/RESULTS.md`, `attacks/dicke-program/proofs/spanning_search/verify_all.py`.

## History

- 2026-10-02 card created from Note 2e of the Dicke series.
- 2026-10-03 deprecated: the clause $<1.755\times2^{0.39624n}$ is false for large $n$ (the exponent $\log_2(3)/4=0.3962406\ldots$ exceeds the rounded $0.39624$; found while drafting the transfer paper). Superseded by [[S0362]], which drops that clause.
