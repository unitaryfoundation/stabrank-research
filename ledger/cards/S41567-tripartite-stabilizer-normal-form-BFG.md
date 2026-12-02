---
id: S41567
aliases: [S41567]
kind: theorem
title: tripartite stabilizer normal form (Bravyi-Fattal-Gottesman) - local Cliffords bring a three-register stabilizer state to EPR pairs, GHZ states and local qubits
status: refereed
priority: normal
date: 2026-11-26
round: literature
uses: [S0001]
related: [S41568]
proofs: ["literature: Bravyi, Fattal, Gottesman, GHZ extraction yield for multipartite stabilizer states, J. Math. Phys. 47, 062106 (2006), Section VI, Theorem 5; arXiv:quant-ph/0504208"]
referees: [attacks/auto-S41567-referee/02-referee-S41567-fresh.md]
superseded_by:
tags: [literature, stabilizer-states, tripartite, round64]
lean:
statement_sha: 73a7bac7b0f6cceb
---

## Statement

Let the qubits of an $n$-qubit stabilizer state $s$ be split into three registers $A,B,C$. Then there are Clifford unitaries $U_A,U_B,U_C$, each acting on one register, such that $(U_A\otimes U_B\otimes U_C)s$ is, up to a nonzero scalar and a reordering of the qubits inside each register, a tensor product of two-qubit states $|00\rangle+|11\rangle$ shared by two registers, three-qubit states $|000\rangle+|111\rangle$ with one qubit in each register, and single-qubit states $|0\rangle$.

## Description

Published in 2006 and standard. Carded because [[S41568]] uses it. If the product has $e$ EPR pairs and $g$ GHZ states then $2e+3g\le n$ by counting qubits. For four registers these building blocks do not suffice (the paper exhibits a six-qubit state from which none of them can be extracted) and the paper leaves open whether any finite set of building blocks does; this is why the argument of Liu and Zhou is tripartite. The removal of the full-local-rank hypothesis of Theorem 5 uses the paper's Theorem 2.

## Evidence

Literature only. The carding agent did not open the paper: the statement is as cited by Liu and Zhou (`hexagon:2611.01073v1`, page 3) and as recalled. A referee should check the theorem number and that the local operations are Clifford.

## History

- 2026-11-26 card created (literature).
- 2026-12-02 referee (`attacks/auto-S41567-referee/01-referee-S41567.md`): Correct. The paper arXiv:quant-ph/0504208v1 was read in full. The Statement is its Theorem 5 (Section VI) together with the extraction of local $|0\rangle$ states of Section III, which removes the full-local-rank hypothesis of Theorem 5; all equivalences there are by local Clifford unitaries (Definition 1). The Description's "no analogue holds for four or more registers" is stronger than what the paper proves (one irreducible four-party example; a finite generating set for four parties is left open). Status left at `proved`: the report was written by the coordinating agent, an instance of the same assistant that created this card, not by a fresh-context referee, and the change to `refereed` was not made. The owner decides whether this report counts or a second referee is needed.
- 2026-12-02 second report, by a fresh-context referee who saw neither the first report nor this History (`attacks/auto-S41567-referee/02-referee-S41567-fresh.md`): Correct. It confirms Theorem 5 of Section VI, local Clifford equivalence (Definition 1), and that the full-local-rank hypothesis is removed by extracting local $|0\rangle$ states through the paper's Theorem 2; it writes that argument out. It also found a flaw in the paper's own proof of Theorem 5: the direct sum $S=S_{\hat A}\oplus S_{\hat B}\oplus S_{\hat C}$ is inferred from pairwise trivial intersections, which is not valid for three subspaces; the direct sum is nevertheless true in the case where it is used, and the report gives two repairs from facts in the paper. On four parties the paper shows that EPR pairs, GHZ states and local qubits do not suffice and leaves a finite generating set open; the Description is reworded accordingly. The `referees` field now names this report; the first one is kept as a pointer here.
