---
id: S1762
aliases: [S1762]
kind: lemma
title: an S_n-invariant target with fewer than n optimal decompositions and chi < n has only S_n-invariant terms, so its interior weights are 4-periodic
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0004, S1664]
related: [S0316, S0343, S0371, S1761, S0727, S1763]
proofs: [attacks/round30-structure/08-symmetric-01-targets.md, attacks/round15-symmetric/README.md]
referees: [attacks/round30-structure/13-referee-08.md, attacks/round36-referee/referee-N50.md]
superseded_by:
tags: [symmetry, structure, Dicke, symmetric-target]
statement_sha: 780b5d0162be529c
---

## Statement

Let $n\ge5$ and let $t\in\mathbb C^{2^n}$ be invariant under all permutations of the $n$ qubits. If $\chi(t)<n$ and $t$ has fewer than $n$ optimal decompositions, then every term of every optimal decomposition of $t$ is an $S_n$-invariant stabilizer state; in particular $t(x)=g(|x|\bmod4)+\alpha\,[x=0]+\beta\,[x=\mathbf 1]$ for some $g:\mathbb Z/4\to\mathbb C$ and $\alpha,\beta\in\mathbb C$. For $t=\sum_{j\in S}\mathbf 1_{\Lambda_j}$ this means: $j\in S\iff j+4\in S$ whenever $1\le j<j+4\le n-1$.

## Description

Strengthens [[S1660]](c) (route 03: exactly one optimal decomposition) to fewer than $n$ of them; the same argument also applies to the $S_n$-set of rank-attaining spans (route file Remark 4.13). Proof: qubit permutations are Clifford permutations of the basis, so $S_n$ acts on the set of optimal decompositions (as sets of summand vectors $c_js_j$); an orbit of size $<n$ has a stabilizer of index $<n$, which for $n\ge5$ contains $A_n$; $A_n$ is simple and $|A_n|>(n-1)!\ge\chi!$, so $A_n$ fixes each of the $\chi$ summands; $A_n$-invariant functions are $S_n$-invariant ($A_n$ is transitive on every layer when $n\ge3$). The $S_n$-invariant stabilizer rays are the 18 of round 15 (Proposition 1 and Corollary 2 of `attacks/round15-symmetric/README.md`; carded by route 03 as [[S1664]]): their span is the space of weight functions that are 4-periodic on $\{1,\dots,n-1\}$, plus $\delta_0,\delta_{\mathbf 1}$. Use: at $n\le5$ every target with $e^{\min}=2$ has a unique optimal decomposition ([[S1761]]), which by this lemma (for $n\ge5$) is built from the 18 symmetric states (observed in every case: mod-4 sieve pairs $\frac12(\mathbf 1_F\pm(-1)^{q}\mathbf 1_F)$ with $F\in\{E,O,\mathbb F_2^n\}$, $q\in\{e_2,e_1+e_2\}$ plus point/GHZ terms; the lemma itself does not force this shape). Conversely a symmetric target whose interior is not 4-periodic has at least $n$ optimal decompositions (or $\chi\ge n$), so it cannot have the rigid unique-span structure of $D^5_2$, $D^6_2$, $D^7_3$, $D^8_4$ ([[S0371]], whose interiors are 4-periodic, as they must be).

## Evidence

- `attacks/round30-structure/08-symmetric-01-targets.md` Proposition 4.10 (proof), Section 4.9 (the observed mechanisms).

## History

- 2026-10-10 created in round 30 by route 08.
- 2026-10-10 refereed Correct by round 30 route 13 (`attacks/round30-structure/13-referee-08.md`).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N50.md`): Correct. Index below $n$ gives $A_n$; $A_n\to S_\chi$ is trivial; S1664(a) gives the 18 rays; $n\ge5$ makes $g$ well defined on all four residues. |
- 2026-10-31 Per attacks/round36-referee/referee-N50.md, S1660 is never invoked: it is a comparison only, and route Proposition 4.10 is self-contained.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
