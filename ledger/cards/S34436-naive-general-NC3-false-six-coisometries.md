---
id: S34436
aliases: [S34436]
kind: proposition
title: the relation form of NC3 fails from six terms on - six full-type terms (two-qubit Cliffords on a P-plane) combine to W_3 (x) e_i, while a +1 step of tau_3 at l >= 8 needs relations among >= 6 terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34071, S34435]
related: [S34072, S33926, S34438]
proofs: [attacks/round52-first-rungs/58-tau-growth.md, attacks/round52-first-rungs/54-referee-S34072.md]
referees: [attacks/round52-first-rungs/64-referee-58.md]
superseded_by:
tags: [pencil, calibration, entangled-terms, Clifford]
lean:
statement_sha: 00e0216a908cf30c
---

## Statement

For every $\ell\ge3$ and $i\le3$ there are six stabilizer states on $L\cup P$, each $Z_L$-odd and $P$-odd, of Schmidt rank $4$ across $L|P$, with $P$-support $\{e_1,e_2,e_3,e_1+e_2+e_3\}$ and only $Z$-type $P$-local stabilizers, and nonzero scalars $a_1,\dots,a_6$, with $\sum_ja_js_j=W_3\otimes|e_i\rangle$.

## Description

In the reduced four-qubit form of [[S34071]] the target is the rank-one matrix $h\,\delta_y^T$. Line 54 (Section 5, (T4)) has three Cliffords with $\mathbb 1+T_2+T_3=2|00\rangle\langle00|$. Multiplying by Cliffords on both sides, every rank-one $uw^T$ with stabilizer $u,w$ is a three-Clifford combination. Then $h=2|{+}{+}\rangle-|00\rangle$ gives six. Meaning: the literal general-$\ell$ analogue of NC3 ([[S34072]]), "no $k$ hard terms or stabilizer co-isometries combine to $W_3\otimes f$", is false for $k\ge6$. At a $+1$ step of $\tau_3$ at $\ell$ the quotient $V/U$ has dimension $\ge\lceil\frac{\ell-1}2\rceil+1$ ([[S34435]]), so the relations available involve at least that many terms plus one, which is $6$ from $\ell=8$ on. A proof of growth beyond slope $\frac32$ cannot rest on relations among boundedly many co-isometries alone. NC3 worked at $\ell=3$ because there the quotient is $2$-dimensional. Whether the six terms above violate the disjointness (e) of [[S34435]] was not checked.

## Evidence

`attacks/round52-first-rungs/58-tau-growth.md`, Section 58.8; `attacks/round52-first-rungs/54-referee-S34072.md`, Section 5 (T4).

## History

- 2026-11-22 created in round 52 by line 58.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/64-referee-58.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
