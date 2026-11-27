---
id: S33340
aliases: [S33340]
kind: lemma
title: g_2 = |00> + |01> + |10> has exactly six two-term stabilizer decompositions
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0326]
related: [S0321, S0373]
proofs: [attacks/round52-first-rungs/17-fresh-attack-R1.md]
referees: [attacks/round52-first-rungs/27-referee-17.md]
superseded_by:
tags: [W-state, structure, exact-values]
lean:
statement_sha: 211d927d61d7be74
---

## Statement

Let $g_2=|00\rangle+|01\rangle+|10\rangle$. Up to the order of the two terms and rescaling of each term, the decompositions $g_2=s+s'$ into two stabilizer states are exactly: $(|00\rangle+|01\rangle+|10\rangle+|11\rangle)-|11\rangle$; $(|00\rangle+|01\rangle+|10\rangle-|11\rangle)+|11\rangle$; $\frac12(|00\rangle+|01\rangle+|10\rangle+|11\rangle)+\frac12(|00\rangle+|01\rangle+|10\rangle-|11\rangle)$; $(|00\rangle+|01\rangle)+|10\rangle$; $(|00\rangle+|10\rangle)+|01\rangle$; $|00\rangle+(|01\rangle+|10\rangle)$.

## Description

Hand classification by the support size of one term (1, 2 or 4) and the moduli and phases of the residual. Through the parity compression of [[S0326]], $g_2$ is $W_3$, so these are the optimal decompositions of $W_3$ on its odd-weight sector. Input to the lift computation [[S33341]] via the slice lemma [[S0373]].

## Evidence

`attacks/round52-first-rungs/17-fresh-attack-R1.md`, Lemma 17.1.

## History

- 2026-11-21 created in round 52 by line 17.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/27-referee-17.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
