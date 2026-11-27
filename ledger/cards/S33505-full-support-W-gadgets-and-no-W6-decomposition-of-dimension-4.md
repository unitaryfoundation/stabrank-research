---
id: S33505
aliases: [S33505]
kind: theorem
title: full-support W-gadgets have at most two terms; W_6 has no optimal decomposition with all terms of dimension >= 4; three-term gadgets of dimension 4 have no free coordinate
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33001, S33500, S33501, S33502]
assumes: []
concludes: []
related: [S33003, S33004, S33504, S4522]
proofs: [attacks/round52-first-rungs/29-gadgets-dimension-5.md]
referees: [attacks/round52-first-rungs/34-referee-29.md]
superseded_by:
tags: [W-state, structure, gadget, full-support]
lean:
statement_sha: 38eb4f5dfa6b2c99
---

## Statement

(a) If every term of an $(a,b,D)$-gadget of [[S33001]] has support $O_a$ (the odd-weight vectors), then it has at most two terms. (b) Every optimal decomposition of $W_6$ has a term whose support has dimension at most $3$. (c) A gadget with three terms and $D=4$ has no coordinate $i$ outside the supports of its exported points; so it is of type $(7,1)$ with $P=\{\mathbf 1_7\}$, $(8,2)$ with exported weights $3,5$, or $(9,3)$ with exported weights $3,3,3$.

## Description

(a) Slices at $x_i=1$ are full-support phases on an $(a-2)$-flat spanning a point or a line, so $a-3\le F(s)\le2s-4$ for $s\ge3$ ([[S33501]]), against $a\ge2s$; equivalently $Q(a-2)\le s$ or $Q(a-3)\le s$ against [[S33502]]. This settles line 09's full-support class (its Remark 1.5 excluded only $(6,0,5)$). (b) is the case $(6,0,4)$, left open in `22-referee-09.md`: at $x_1=1$ the point $\delta_{e_1}$ would be spanned by three states of dimension $\ge3$, against [[S33501]]. (c) The same slice at a free coordinate. Whether the types in (c) occur is open.

## Evidence

`attacks/round52-first-rungs/29-gadgets-dimension-5.md`, Section 1.4 (Corollary 11(c), Remark 12).

## History

- 2026-11-22 created in round 52 (wave 3) by line 29.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/34-referee-29.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
