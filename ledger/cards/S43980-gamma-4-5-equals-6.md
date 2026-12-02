---
id: S43980
aliases: [S43980]
kind: computation
title: gamma(4,5) = 6 - W_4 (x) W_5 has stabilizer rank six, so the product construction is optimal and gamma(a,b) >= 6 for a >= 4, b >= 5
status: refereed
priority: archived
date: 2026-12-02
round: attacks/auto-S0324-gamma45
uses: [S0001, S0004, S0301, S0318, S0326, S0373]
assumes: []
concludes: []
related: [S0324, S0339, S0372, S34161, S0321, S43981]
proofs: [attacks/auto-S0324-gamma45/README.md#02-computation, attacks/auto-S0324-gamma45/scripts/avlift_real.py, attacks/auto-S0324-gamma45/logs/avlift_real.log]
referees: [attacks/auto-S0324-gamma45/referees.md#01-referee-s43980]
superseded_by:
tags: [W-state, exact-values, computation]
lean:
statement_sha: 30f458e876015c44
---

## Statement

$\gamma(4,5)=\chi(W_4\otimes W_5)=6$. Equivalently, with $g_\ell=|0^\ell\rangle+\delta_{\ell,1}$ as in [[S0326]], the seven-qubit vector $g_3\otimes g_4$ has no decomposition into five stabilizer states. Hence $\gamma(a,b)\ge6$ for all $a\ge4$, $b\ge5$.

## Description

The last undecided cell of the small table of [[S0318]]: [[S0324]] gave $\gamma(4,5)\in\{5,6\}$ and the product bound of [[S0318]] gives $6$. The value $6$ means that at $(4,5)$ the rank equals the product bound $\lceil a/2\rceil\lceil b/2\rceil$ and the product rank $P_0(4,5)=6$ of [[S34161]], while the block bound $\lceil a/2\rceil+\lceil b/2\rceil-1=4$ and the conjecture $\gamma\ge ab/4$ of [[S0339]], which gives $5$, are both strict.

Proof (round `attacks/auto-S0324-gamma45`, note `02-computation.md`). By [[S0326]] the claim is $\chi(g_3\otimes g_4)\ge6$. Slicing $t_7=g_3\otimes g_4$ along a qubit of the $g_3$ block gives $t_6=g_2\otimes g_4$ (rank $5$ by [[S0324]] and [[S0318]]) and $|00\rangle\otimes g_4$, so by the slice lemma [[S0373]] (item 4) every five-term decomposition of $t_7$ is an all-visible lift of an optimal decomposition of $t_6$. The complete list of optimal decompositions of $t_6$ ($3{,}892$ of them, closed under the $S_2\times S_4$ block symmetry, which the computation never used) is obtained through a chain of Clifford-rotated slices: a four-qubit rotated slice $\phi_4$ of $t_6$ has rank exactly $5$ (its three-qubit slice $A$ has rank $4$ with $1{,}967$ optimal decompositions, none of whose $33^4$ lifts gives a four-term decomposition of $\phi_4$); the complete list of optimal decompositions of $\phi_4$ ($77{,}807$) is the one-up lift from $A$ (cases A, B1, B2 of the structured-rank note: $15{,}431{,}962$ candidate independent five-sets of three-qubit stabilizer rays spanning $A$, enumerated by a C++ kernel in exact arithmetic modulo $2^{61}-1$, which is exact because every minor involved is a small integer); all-visible lifts give $4{,}110$ optimal decompositions at five qubits and the $3{,}892$ at $t_6$. The final lift over the $392$ orbit representatives with $257=1+4\cdot2^6$ options per term has no solution. [[S0324]] is cited for the known lower bound only: the chain itself gives $\chi(t_6)\ge\chi(\phi_4)=5$, and the $3{,}892$ verified five-term decompositions give $\chi(t_6)\le5$. Every decomposition at every level is re-verified exactly over $\mathbb Z[i]$; the pipeline reproduces the known counts $2$ (S0321), $41{,}349$ and $11{,}520$ (the $(3,4)$ chain of S0372), recovers planted patterns, and the same final kernel finds the $40$ decompositions of $g_2\otimes g_5$ ([[S43981]]).

## Evidence

Round `attacks/auto-S0324-gamma45`: `02-computation.md` (method, counts, times, controls), `scripts/` (Python drivers), `kernels/` (`dec5kernel.cpp`, `liftkernel.cpp`, `casekernel.cpp`), `logs/` (every run; the decision is `logs/avlift_real.log`, the controls `logs/control_final.log`, `logs/oneup5_controls2.log`, `logs/validate_*.log`), `results/` (the chain record, the $3{,}892$ decompositions of $g_2\otimes g_4$, the $40$ of $g_2\otimes g_5$, the raw kernel outputs). The $77{,}807$ decompositions of $\phi_4$ and the $15.4$ M candidate five-sets (140 MB) are kept in the private proofs directory `attacks/dicke-program/proofs/gamma45/` of the owner's checkout and listed with SHA-256 in `results/SHA256SUMS-private-proofs-dir`.

## History

- 2026-12-02 created in round `attacks/auto-S0324-gamma45` by vprusso, on the owner's request for the open cell of table (31) of `tensor-powers.pdf`.
- 2026-12-02 refereed Correct by a fresh-context referee (`attacks/auto-S0324-gamma45/referees.md#01-referee-s43980`), who rebuilt the chain, the $1{,}967$-decomposition base and its lift exclusion, both lists with their symmetry closures, and the full final lift independently; S0324 moved from `uses` to `related` on the referee's remark that it is not load-bearing.
