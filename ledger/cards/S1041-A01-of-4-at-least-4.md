---
id: S1041
aliases: [S1041]
kind: theorem
title: A_01(4) >= 4 - the 0/1 exchange exponent reaches the best known lower bound for A(4)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0581, S0585, S1040]
assumes: []
concludes: []
related: [S0386, S0392, S0940, S0103, S0584, S0627, S0925, S0426, S0588, S0182, S0125, S0134]
proofs: [attacks/round29-depth/22-A01-four.md]
referees: [attacks/round29-depth/49-referee-22.md]
superseded_by:
tags: [exact, 2-adic, exchange, 0/1-target, round29]
lean:
statement_sha: 38933669324b2694
---

## Statement

$A_{01}(4)\ge4$ ([[S0585]]): the $0/1$ target $t_2^{(7)}\otimes t_2^{(7)}$ on 14 qubits has $\chi=4$ ([[S0581]]) and $e^{\min}=4$ ([[S1040]]).

## Description

Advances the first open value in the comparison of $A_{01}$ with $A$ ([[S0386]], second question) without settling it: $A_{01}(M)$ reaches the best known lower bound for $A(M)$ for $M=2,3,4$ ($2,2,4$; [[S0182]], [[S0584]], [[S0940]]); $A_{01}(4)\in[4,A(4)]$ with $A(4)\le8$ ([[S0103]]) still open. If $A(4)=4$ (open, [[S0940]]) then $A_{01}(4)=A(4)$. Consequence for the $0/1$ route ([[S0627]], [[S0925]]): no $0/1$ target lets exchange across rank-attaining spans remove the sieve depth at $M=4$, so a logarithmic $0/1$ exchange law $A_{01}(M)\le C\log_2M$ needs $C\ge2$ (power laws such as [[S0627]] are not affected), exactly the sieve-tower rate $2\log_2M$; the sieve towers $t_2^{\otimes m}$ remain the candidate extremal $0/1$ family ($e^{\min}\le2m$ by [[S0125]]; $=2m$ for $m\ge3$ would follow from multiplicativity [[S0134]] plus an argument like [[S1040]]).

## Evidence

- `attacks/round29-depth/22-A01-four.md` Corollary 4.2.

## History

- 2026-10-10 created in round 29 by route 22.
- 2026-10-10 refereed Correct by round 29 route 49 (`attacks/round29-depth/49-referee-22.md`).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
