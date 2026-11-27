---
id: S37480
aliases: [S37480]
kind: theorem
title: LE implies LE_Y instancewise - an optimal decomposition with a top term padded by no sub-sum has no shared block-Pauli padding at any block
status: proved
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S0001]
assumes: [S37062]
concludes: [S37342]
related: [S37343, S37481, S37105, S37063]
proofs: [attacks/round56-milestone/03-canonical-choice.md]
referees: [attacks/round56-milestone/07-referee-03.md]
superseded_by:
tags: [padding, reduction, second-layer]
lean:
statement_sha: ced8834f8d656d21
---

## Statement

Let $B_1,B_2$ be disjoint coordinate sets and $\phi\ne0$ with $\phi(x)=0$ whenever $|x_{B_1}|\ge2$ or $|x_{B_2}|\ge2$. If the statement of S37062 (LE) holds for $h=\phi$, then the statement of S37342 (LE$_Y$) holds for $\phi$ with these $B_1,B_2$.

## Description

Part (a) of S37343, split off so that the reduction S37062 $\Rightarrow$ S37342 is encoded in the frontmatter (S37343 encodes only its part (b), now S37481). Proof: LE supplies an optimal $T$ and a top term $t$ that no sub-sum $P\subseteq T\setminus\{t\}$ pads; a fortiori none pads it with a shared Hermitian Pauli having two $X$-ones in $B_i$. Instancewise: only the instance $h=\phi$ of S37062 is used. Meaning: LE$_Y$ is formally weaker than LE (paddings without a shared block Pauli are allowed); no vector separating them is known. Not norm-based.

## Evidence

`attacks/round56-milestone/03-canonical-choice.md`, Section 1.5 (Proposition 6, first sentence of the proof); refereed in `attacks/round56-milestone/07-referee-03.md` §1.6.

## History

- 2026-11-23 created by referee 07 of round 56 as the split of S37343(a) (fix G7 of `07-referee-03.md`).
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
