---
id: S33004
aliases: [S33004]
kind: question
title: Q - is there a W-gadget of dimension 5, and are there W-gadgets of every dimension (a yes refutes W-stability)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S33001]
assumes: []
concludes: []
related: [S32865, S32869, S33000, S33003, S4522]
proofs: []
referees: []
superseded_by:
tags: [W-state, structure, stability, gadget, open]
lean:
statement_sha: 130582d3f6b20e44
---

## Statement

Is there, for some $a>b\ge0$ with $a\equiv b\pmod2$, an $(a,b,5)$-gadget in the sense of [[S33001]]? Is there, for every $D$, an $(a,b,D)$-gadget for some $a>b\ge0$?

## Description

The adversary test for W-stability. A yes to the second question refutes [[S32865]] and [[S32869]] for every $w$ ([[S33001]]). A yes to the first raises their necessary $w$ from $4$ ([[S33000]]) to $5$. A no to the second is necessary for both conjectures but not known to be sufficient.

Known: $D=4$ is attained, by $\frac12\mathbf 1_{O_5}(1+(-1)^{e_2})=\mathbf 1_{E_5}+\delta_{11111}$. Two-term gadgets have $D\le4$ ([[S33003]]). $(6,0,5)$ does not exist: slicing a full-support decomposition of $W_6$ at $x_1=1$ would give $Q(4)\le3$, against [[S4522]]. The first open cases are finite: three terms $(7,1,5)$, $(8,2,5)$, $(9,3,5)$; four terms $(8,0,5)$, $(9,1,5)$. Restricting $x_7=0$ reduces $(7,1,5)$ with $P=\{\mathbf 1_7\}$ to an optimal decomposition of $W_6$ with all terms of dimension $\ge4$.

## Evidence

`attacks/round52-first-rungs/09-w-stability-proof.md`, Section 2.

## History

- 2026-11-21 created in round 52 by line 09.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
