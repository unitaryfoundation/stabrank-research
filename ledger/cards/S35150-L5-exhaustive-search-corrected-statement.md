---
id: S35150
aliases: [S35150]
kind: computation
title: L5 by exhaustive exact search (corrected count) - among the 464289 three-dim subspaces of the 4-qubit odd sector spanned by W_4 and stabilizer states, none holds five stabilizer states in general position (at most four)
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S34160]
assumes: []
concludes: []
related: [S35001, S34161, S34280, S33866, S33865, S35000]
proofs: [attacks/round52-first-rungs/numerics/NV-verification.md, attacks/round52-first-rungs/numerics/NV-referee.md]
referees: []
superseded_by:
tags: [computation, verification, exact, W-state, product-class]
lean:
statement_sha: 6a0798b86d1d945b
---

## Statement

Let $\mathcal O_4=\mathbb C^{O_4}$ be the span of the odd-weight basis states of $4$ qubits. No $3$-dimensional subspace $V\subseteq\mathcal O_4$ with $W_4\in V$ contains five stabilizer states any three of which are linearly independent. More precisely, the $3$-dimensional subspaces $V\subseteq\mathcal O_4$ spanned by $W_4$ together with stabilizer states in $V$ number $464289$; the number of stabilizer rays in such a $V$ is $2,3,4,5,6,7,8$ for $412398$, $47880$, $2352$, $336$, $1197$, $42$, $84$ of them; exactly $13797$ of them are spanned by their stabilizer states alone; and in every $V$ the largest set of stabilizer states with all triples independent has $4$ members.

## Description

Replaces the proposed card [[S35001]], whose Statement called the $464289$ spaces "spanned by stabilizer states": in $450492$ of them the stabilizer states span only a plane (among them all $412398$ that hold just two rays). Only $V$ of the form $W_4+(\text{stabilizer span})$ can hold five states with independent triples, because their images under $\pi(v)=v-v(000)\,g$ (kernel $\mathbb CW_4$) must span the plane $\pi V$. So the search of [[S35001]] is complete and L5 ([[S34160]]) holds. The (rays, rank) distribution is $(2,2){:}412398$, $(3,2){:}36960$, $(3,3){:}10920$, $(4,3){:}2352$, $(5,3){:}336$, $(6,2){:}1134$, $(6,3){:}63$, $(7,3){:}42$, $(8,3){:}84$. Method and run time as in [[S35001]]: $38$ s for `nv_l5.py`, and $8$ s for the independent re-implementation `nvr_l5.py`. The re-implementation uses Clifford-orbit states and Plücker keys and gives the same numbers.

## Evidence

`attacks/round52-first-rungs/numerics/NV-verification.md`, Section 1.5, with `numerics/nv_l5.py` and `numerics/logs/nv_l5.log`; and `attacks/round52-first-rungs/numerics/NV-referee.md`, Section 3, with `numerics/nvr_l5.py`, `numerics/nvr_lib.py` and `numerics/logs/nvr_l5.log`.

## History

- 2026-11-22 created by the NV referee as the fix of the proposed card S35001. It changes the wording of the count and adds the spanned count $13797$. The computation itself was refereed Correct in `NV-referee.md`. Adopt this card in place of S35001; if S35001 was already added, set its `superseded_by: S35150`.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
