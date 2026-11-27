---
id: S37105
aliases: [S37105]
kind: conjecture
title: Conj NP-B-poly in existence form - every W_a x W_b has some optimal decomposition with a top term that is not padded, below a polynomial threshold, by few terms sharing a block-directed Pauli
status: stated
priority: parked
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001]
assumes: []
concludes: []
related: [S36822, S36476, S36823, S37106, S37101, S37102, S37104, S36863, S1125]
proofs: []
referees: []
superseded_by:
tags: [W-state, product, padding, structure, second-layer, polynomial]
lean:
statement_sha: 774cb7981e5c39ab
---

## Statement

Let $\gamma(a,b)=\chi(W_a\otimes W_b)$. There are real numbers $A\ge1$ and $p_*\ge1$ such that for all integers $a,b,r_0\ge1$ there exist a set $T$ of $\gamma(a,b)$ pairwise non-proportional stabilizer states with nonzero coefficients $c_u$ and $\sum_{u\in T}c_uu=W_a\otimes W_b$, and $t\in T$ with $\dim A_t=\max_{u\in T}\dim A_u$, such that for each of the two blocks $B$ with $\dim\pi_B(A_t)\ge\max(p_*,r_0^A)$ there is no $P\subseteq T\setminus\{t\}$ with $|P|\le r_0$ for which $c_tt+\sum_{u\in P}c_uu$ vanishes on $A_t$ and some Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes $t$ and every $u\in P$.

## Description

The existence form of S36822: one good optimal decomposition and one good top term per shape, instead of all profile-minimal ones and all top terms. Implied by S36822. It suffices for the milestone: S37106 (the descent of S36823 uses profile-minimality only to invoke S36822). Why it is the right target after S37101: LNP0 is false and local paddings exist at every threshold with shared block Paulis (S37102), so S36822 can only be proved globally; the existence form also allows a proof by re-choosing the decomposition, and the only known local padding type can be switched away without changing the profile (S37104). Natural additive tie-breaks do not see the switch, so a proof needs a non-additive one (for instance the number of padded top terms) and control of paddings created by a switch. Not a restatement: no size hypothesis on $T$, so no lower bound on $\gamma$ implies it; it is vacuous only where top terms have bounded block projection, and there block reach already gives $\gamma\ge c\,ab$. By S37103 it holds trivially at every shape where the product decomposition is optimal.

## Evidence

`attacks/round55-beyond-linear/19-LNP0-adversary.md`, Sections 1.3(b), 1.5 and 2.

## History

- 2026-11-23 created in round 55 by line 19 (LNP0 adversary).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
