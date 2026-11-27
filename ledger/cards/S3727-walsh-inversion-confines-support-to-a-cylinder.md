---
id: S3727
aliases: [S3727]
kind: lemma
title: Walsh inversion - if all twisted Walsh slices vanish off A then the function vanishes off the cylinder over A
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: []
assumes: []
concludes: []
related: [S3530, S2180, S1680]
proofs: [attacks/round35-repair/succ-14-note.md]
referees: [attacks/round36-referee/referee-N72.md]
superseded_by:
tags: [lossless-lifts, walsh-hadamard, cylinder-support, round35]
lean:
statement_sha: b41da8b1967f6cc8
---

## Statement

Let $\varphi\in\mu_4^{2^k}$, $A\subseteq\mathbb F_2^n$, $f:\mathbb F_2^n\times\mathbb F_2^k\to\mathbb Q(i)$, and $f'(x,z)=\sum_{y\in\mathbb F_2^k}\varphi(y)(-1)^{z\cdot y}f(x,y)$. If $f'(x,z)=0$ for all $z\in\mathbb F_2^k$ and all $x\notin A$, then $f(x,y)=0$ for all $y\in\mathbb F_2^k$ and all $x\notin A$.

## Description

Successor of clause (1) of [[S3530]], which is true: $f(x,y)=2^{-k}\overline{\varphi(y)}\sum_z(-1)^{z\cdot y}f'(x,z)$. No stabilizer structure is needed. Applied to the pieces of a lift it gives $\mathrm{supp}(\tilde s_l)\subseteq A_l\times\mathbb F_2^k$ once the Walsh slices are confined ([[S3729]] for two-strand chains).

## Evidence

`attacks/round35-repair/succ-14-note.md`, Section 5.

## History

- 2026-10-30 created in round 35 by agent succ-14.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N72.md`): Correct. Walsh inversion on $\mathbb F_2^k$ at each fixed $x\notin A$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
