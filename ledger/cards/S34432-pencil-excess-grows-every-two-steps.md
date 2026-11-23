---
id: S34432
aliases: [S34432]
kind: theorem
title: for every non-stabilizer phi, chi_sub(phi (x) C^l_(1)) >= chi_sub(phi (x) C^(l-2)_(1)) + 3 - the excess of the pencil grows by one every two coordinates
status: refereed
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33920, S34430, S34431]
related: [S33623, S34070, S34433, S34434, S32960]
proofs: [attacks/round52-first-rungs/58-tau-growth.md]
referees: [attacks/round52-first-rungs/64-referee-58.md]
superseded_by:
tags: [pencil, lower-bound, W-state, genericity]
lean:
statement_sha: 6a78f0695443a588
---

## Statement

Let $\phi$ be a vector on a register $L$ that is not a multiple of a stabilizer state, and $U^\phi_\ell=\phi\otimes\mathrm{span}\{|e_1\rangle,\dots,|e_\ell\rangle\}$ on $L$ and $\ell$ further qubits ($U^\phi_0=0$). Then $\chi_{\rm sub}(U^\phi_\ell)\ge\chi_{\rm sub}(U^\phi_{\ell-1})+1$ for $\ell\ge1$ and $\chi_{\rm sub}(U^\phi_\ell)\ge\chi_{\rm sub}(U^\phi_{\ell-2})+3$ for $\ell\ge2$.

## Description

Take a minimal family of $U^\phi_\ell$. Its terms are odd on the pencil register ([[S33920]]). Take any one term: [[S34431]] gives a stabilizer map of drop $1$ or $2$ that kills it, and [[S34430]] turns the kill into one unit of excess. With $\mathrm{ex}=\chi_{\rm sub}-\dim$ this reads $\mathrm{ex}(\ell)\ge\mathrm{ex}(\ell-2)+1$. No minimality structure beyond independence is used: no rationality, no zero hyperplanes, no Schmidt-rank case analysis. For one vector instead of a pencil, the same argument is the row step [[S32960]]. Consequences: [[S34433]] (row $a=3$) and [[S34434]] (other rows, magic bases). The rate, one unit of excess per two coordinates, is exactly the threshold of [[S33624]].

## Evidence

`attacks/round52-first-rungs/58-tau-growth.md`, Theorem 58.3.

## History

- 2026-11-22 created in round 52 by line 58.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/64-referee-58.md (fixes listed there).
