---
id: S0308
aliases: [S0308]
kind: theorem
title: c_T > 0 iff some state on boundedly many qubits has exponential rank iff every non-stabilizer state does
status: proved
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0300, S0307]
related: [S0023, S0306]
proofs: [writeup/series/01c_all_states_transfer.tex]
referees: []
superseded_by:
tags: [T-state, transfer, exponent]
statement_sha: 8409d2e16db500ba
---

## Statement

(1) If $\psi$ and $\phi$ are non-stabilizer vectors on $d$ and $d'$ qubits then $c_\phi\le12(2^{d'}-1)c_\psi$. (2) The following are equivalent: $c_T>0$; $\chi(T^{\otimes m})=2^{\Omega(m)}$; some vector $\psi$ on some number $d$ of qubits has $\chi(\psi^{\otimes m})=2^{\Omega(m)}$; every non-stabilizer vector on every number of qubits has $\chi(\psi^{\otimes m})=2^{\Omega(m)}$. (3) $\chi(\psi^{\otimes m})=\Omega(m^2/\log^2m)$ for every non-stabilizer vector $\psi$ on any number of qubits.

## Description

Note 1c, Corollary 5, read off from [[S0307]]: the magic-state conjecture is equivalent to exponential rank for the tensor powers of any one non-stabilizer state on boundedly many qubits, and every such state inherits the quadratic lower bound. Nothing here bears on whether $c_T>0$. Headline of the Dicke manuscript (`writeup/dicke-proxy/`).

## Evidence

`writeup/series/01c_all_states_transfer.tex` (Corollary 5).

## History

- 2026-10-02 card created from Note 1c of the Dicke series.
