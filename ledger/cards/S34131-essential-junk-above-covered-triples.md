---
id: S34131
aliases: [S34131]
kind: lemma
title: essential junk lemma, a covering term of dimension d has at least 2^(d-5) - 1 points of weight 3 mod 4 (>= 7) above each covered triple
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0316]
related: [S34132, S34135]
proofs: [attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md]
referees: [attacks/round52-first-rungs/56-referee-47.md]
superseded_by:
tags: [Dicke, junk, structure, third-layer]
lean:
statement_sha: ff74d89549dc093a
---

## Statement

Let $s$ be a stabilizer state on $n$ qubits whose support $A$ is an affine subspace of dimension $d$ contained in the odd-weight strings. Let $\tau\subseteq[n]$, $|\tau|=3$, with $\mathbf 1_\tau\in A$, and let $F_\tau=\{x:x_i=1\ \forall i\in\tau\}$. Then $\dim(A\cap F_\tau)\ge d-3$, and $A\cap F_\tau$ contains at least $2^{d-5}-1$ strings $x$ with $|x|\equiv3\pmod 4$ and $|x|\ge7$. If $A\cap F_\tau=\{\mathbf 1_\tau\}$ then $d\le3$.

## Description

$A\cap F_\tau=\mathbf 1_\tau+V_\tau$, where $V_\tau$ is the kernel of the coordinate projection of the direction space onto $\tau$. This is an even code of dimension at least $d-3$, and $|\mathbf 1_\tau+v|=3+|v|$. The points of weight $\equiv3\pmod 4$ are the nonzero doubly-even words, i.e. the nonzero zeros of the $\mathbb F_2$-quadratic form $|v|/2\bmod2$. Every quadratic form on $\mathbb F_2^{d'}$ has at least $2^{d'-2}$ zeros. By [[S0316]] the odd-support hypothesis holds for every term of an optimal decomposition of $D^n_3$. Together with the mod-4 barrier [[S34132]], this shows that every large covering term carries exponentially many points of the only junk set whose cancellation has lower-bound power. The argument is about weights of codewords, not about amplitudes or valuations.

## Evidence

`attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md`, C2.

## History

- 2026-11-22 created in round 52 by line 47.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/56-referee-47.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
