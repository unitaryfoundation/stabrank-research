---
id: S33625
aliases: [S33625]
kind: theorem
title: reduction - if tau_3(l) >= (3/2 + eps) l - C then every decomposition of W_3 (x) W_{3l} by Sym(3)^l-invariant stabilizer states has at least (1/2 + eps/3) 3l - C terms (R1 in the class of the block construction)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33622]
assumes: [S33624]
concludes: [S33629]
related: [S33620, S33621, S33623, S0319, S0350]
proofs: [attacks/round52-first-rungs/33-span-symmetrisation.md]
referees: [attacks/round52-first-rungs/38-referee-33.md]
superseded_by:
tags: [W-state, symmetry, reduction, lower-bound]
lean:
statement_sha: a41580a5382863f3
---

## Statement

Assume [[S33624]] with constants $\varepsilon,C$. Let $T$ be a decomposition of $W_3\otimes W_{3\ell}$ whose terms are invariant under $\prod_{i\le\ell}\mathrm{Sym}(B_i)$ for a partition of the last $3\ell$ qubits into $3$-sets. Then $|T|\ge(\frac12+\frac\varepsilon3)\cdot3\ell-C$.

## Description

Immediate from [[S33622]]: the $\sigma$-parts of the terms span the pencil, so $|T|\ge\tau_3(\ell)$. The conclusion is the class form of R1 ([[S33629]]), not R1 itself. The class contains the block construction of [[S0319]] (slope $\frac56$, the best known upper bound for $\lambda(3)$, [[S0350]]) and optimal decompositions at $b=3,6$. With the conjectured $\tau_3(\ell)=2\ell$, the class slope would lie in $[\frac23,\frac56]$.

Not covered: spans that are $\mathrm{Sym}(3)^\ell$-invariant without invariant terms. By [[S33620]] each non-invariant block costs $2$ dimensions, but the two prices are not known to add (open statement (O3$''$) of the route file). Even with S33624 one only gets $\max(1+2|N|,\tau_3(|\Lambda|))\ge b/3$.

## Evidence

`attacks/round52-first-rungs/33-span-symmetrisation.md`, Reduction 33.5 and Section 2.

## History

- 2026-11-22 created in round 52 by line 33.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/38-referee-33.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
