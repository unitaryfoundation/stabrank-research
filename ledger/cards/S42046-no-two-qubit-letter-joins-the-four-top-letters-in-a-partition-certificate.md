---
id: S42046
aliases: [S42046]
kind: computation
title: barrier - no two-qubit stabilizer letter can join the four top letters in a block partition certificate
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-entangled-spans
uses: [S0001, S42045]
related: [S41673, S42044, S42043]
proofs: [attacks/auto-S41673-entangled-spans/01-block-certificates.md, attacks/auto-S41673-entangled-spans/top_plus_one.py]
referees: [attacks/auto-S41673-entangled-spans/03-referee-S42046.md]
superseded_by:
tags: [T-state, capture, sparsification, entangled-spans, barrier]
lean:
statement_sha: e5e38682b90adc6d
---

## Statement

With the notation of [[S42045]] at $b=2$, let $U=\{|{+}\rangle,|{+i}\rangle\}^{\otimes2}$ (the four two-qubit stabilizer states of fidelity $F^2$ with $T^{\otimes2}$). For every two-qubit stabilizer state $e\notin U$ with $\langle T^{\otimes2}|e\rangle\ne0$, the set $U\cup\{e\}$ is not certified. For $e=(|00\rangle+i|11\rangle)/\sqrt2$ already $\{|{+i}\rangle|{+}\rangle,\ |{+}\rangle|{+i}\rangle,\ e\}$ is not certified.

## Description

What it says. A top letter $u$ has $k(u,u)=\xi^2$, the total weight, so its row of $k-\sum_Pw_PE_P$ must vanish. In $U\cup\{e\}$ every off-diagonal pair contains a top letter, so a certificate exists iff every off-diagonal $k$ is real and $\xi^2-k$ is a nonnegative combination of partition separation semimetrics of total weight at most $\xi^2$. For the Bell letter the triangle inequality fails: $d(|{+i}{+}\rangle,|{+}{+i}\rangle)=4\kappa>2\kappa(1+\kappa)=d(\cdot,e)+d(e,\cdot)$ ($\kappa=3-2\sqrt2$). The script checks the other 52 letters (each has a non-real $k$ with some top letter, or fails a triangle inequality).

Meaning. Even with two-qubit blocks and arbitrary partitions, the sector method cannot handle a block that uses all four top letters and anything else. This extends part 1 of [[S42044]] from qubits to two-qubit blocks: the obstruction is reality of $k$ plus the triangle inequality of the separation semimetric. A proof of SA_T ([[S41673]]) for spans with full top blocks plus other letters needs a non-local argument.

Does not move [[S41800]] or [[S41810]]; it is a barrier for methods on [[S41673]].

## Evidence

`attacks/auto-S41673-entangled-spans/01-block-certificates.md` (Proposition 3, with the exact computation for the Bell letters) and `attacks/auto-S41673-entangled-spans/top_plus_one.py` (all 54 letters outside $U$; also lists which subsets of $U$ each letter can join).

## History

- 2026-12-02 created by agent A (claim PR #38, ids S42045-S42079).
- 2026-12-02 refereed Correct by a fresh-context referee (`attacks/auto-S41673-entangled-spans/03-referee-S42046.md`), who redid all 54 letters by hand (20 products with a 0/1 factor and 16 full-support entangled letters give a non-real $k$; 12 products in $\{\pm,\pm i\}^{\otimes2}$ and 6 Bell-type letters fail the triangle test). Fixed after the report: the LP in `top_plus_one.py` now rejects total weight above $\xi^2$ (outside the Statement, output unchanged), and the proof names the failing pair $(|{+}{+}\rangle,|{+i}{+i}\rangle)$ for $(|01\rangle+|10\rangle)/\sqrt2$.
