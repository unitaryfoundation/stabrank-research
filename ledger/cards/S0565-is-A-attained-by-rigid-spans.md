---
id: S0565
aliases: [S0565]
kind: question
title: Question - is A(M) attained by rigid spans, A_rig(M) = A(M)? (would make S0131 imply S0426)
status: stated
priority: parked
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0120, S0392]
related: [S0131, S0426, S0563, S0564, S0421, S0425]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, lattice, rigid, open]
statement_sha: 4ae87f634b357de3
---

## Statement

Let $A_{\mathrm{rig}}(M)=\sup\{a_{\max}(V):V\text{ rigid }([[S0120]]),\ \dim V=M\}\le A(M)$ ([[S0392]]). Is $A_{\mathrm{rig}}(M)=A(M)$ for every $M$? A positive answer makes [[S0131]] (rigid spans log-shallow) equivalent to [[S0426]] ($A(M)\le2\log_2M$).

## Description

Every record value known is attained by a rigid span ($A(2)=A(3)=2$, $A(4)\ge4$ by the rigid sieve tower square [[S0421]], the multiplicity-$3$ chains of round 28 route 02 with $a_{\max}=4,6$). But the natural proof strategy fails: $a_{\max}(V)$ is not bounded by the rigid sub-spans spanned by rays of $V$ ([[S0564]]), and Pauli-symmetric splitting ([[S0563]]) costs $2$ per split and needs a symmetry that non-rigid spans need not have. A proof would have to compare $V$ with rigid spans outside $V$ (phase perturbations killing the extra rays while keeping the lattice class), and [[S0425]] shows such perturbations do not always exist on one flat. Asked by round 28 route 02 as the precise form of the brief's question "does S0131 imply S0426?".

## Evidence

`attacks/round28-amax/02-bounds.md` Section 4 (verdict).

## History

- 2026-10-06 created in round 28 by route 02.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
