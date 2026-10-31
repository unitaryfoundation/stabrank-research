---
id: S0340
aliases: [S0340]
kind: theorem
title: closed route: arguments using only the pointwise dependence of delta_{n,k} on the term values certify at most O_k(log n); the PSV restriction is linear by construction
status: deprecated
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004]
related: [S0023, S0050, S0059]
proofs: [writeup/series/08_obstructions.tex, attacks/dicke-program/proofs/lower_bound_attempt.md, attacks/dicke-program/proofs/algebraic_route.tex]
referees: []
superseded_by: S4316
tags: [Dicke, obstruction, closed-route]
statement_sha: 99fb237fff73ed36
---

## Statement

Let $\mathrm{sfc}(\delta_{n,k})$ be the least $r$ for which there are stabilizer states $s_1,\dots,s_r$ and a function $\Phi$ with $\delta_{n,k}(x)=\Phi(s_1(x),\dots,s_r(x))$ for every $x$. For $n\ge2$ and $1\le k\le n$, $\mathrm{sfc}(\delta_{n,k})\le m$ for every integer $m>e(k+2)((k+2)\ln n+\ln2)$. Consequently every lower-bound argument whose only input is the pointwise dependence $\delta_{n,k}(x)=c\cdot\xi(x)$ on the vector of term values certifies at most $r=O_k(\log n)$; the restriction argument of Peleg, Shpilka, and Volk uses only this dependence, needs $r<n/3$ to start, and certifies $\Omega(n)$ by construction.

## Description

Note 8, Theorem 3 and Corollary 4 (a route record; nothing in Notes 1 to 7 depends on it). Also there: the Gram-conditioning criterion (Proposition 5: $\lambda_{\min}(G)\ge cr^{-\beta}$ for some minimal decomposition would give $\Omega_k(n^{k/(1+\beta)})$, superquadratic for $\beta<1/2$ at $k=3$; its unconditional half is the coefficient-norm inequality of [[S0348]]); the 2-design obstruction to the dual method (Theorem 6: the counting ratio is below $2$ for every family); equivariant maps collapse (Proposition 7: the symmetrizer and the layer restriction see rank $1$); and extraction is logarithmic (Proposition 8: under $c_T>0$ no postselected map extracts more than $k\log_2n/c_T$ magic states from $D^n_k$). Farrokh's barrier catalog for $T^{\otimes n}$ is in [[S0023]].

## Evidence

`writeup/series/08_obstructions.tex` (Theorem 3, Corollary 4, Propositions 5, 7, 8, Theorem 6); sources `attacks/dicke-program/proofs/lower_bound_attempt.md`, `attacks/dicke-program/proofs/algebraic_route.tex`.

## History

- 2026-10-02 card created from Note 8 of the Dicke series (closed route).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R23.md`): Overclaimed. The sfc bound is proved. "Consequently" is proved only for arguments valid for arbitrary $\Phi$, yet the sealed text writes linear $c\cdot\xi$. The note's "at most" is dropped, and PSV certifies nothing at $\delta_{n,k}$
- 2026-10-31 Overclaimed (referee R23): consequence proved only for arbitrary $\Phi$, and the PSV clause certifies nothing at $\delta_{n,k}$. S4316 keeps the sfc bound; see attacks/round37-referee/Y15-report.md.
