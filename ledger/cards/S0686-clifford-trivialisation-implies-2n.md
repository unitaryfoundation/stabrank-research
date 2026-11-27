---
id: S0686
aliases: [S0686]
kind: theorem
title: reduction: Clifford trivialisation (S0685) implies a_max(V) <= 2n on n qubits (S0687)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0684]
assumes: [S0685]
concludes: [S0687]
related: [S0683]
proofs: [attacks/round29-depth/04-depth-vs-qubits.md]
referees: [attacks/round29-depth/14-referee-04.md]
superseded_by:
tags: [reduction, 2-adic, qubits, Clifford]
lean:
statement_sha: 092c6b6c6518eb94
---

## Statement

If [[S0685]] holds, then $a_{\max}(V)\le2n$ for every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$, i.e. [[S0687]] holds.

## Description

Immediate from S0684: a trivialising Clifford $C$ has $h(C)\le n$ Hadamards (Bravyi-Maslov), each changing $a_{\max}$ by at most $2$, and $a_{\max}(CV)=0$. The constant $2$ is the right one if route 03's two-strand chains stand ($a^*(n)\ge2n-2\lceil\log_2n\rceil-4$).

## Evidence

`attacks/round29-depth/04-depth-vs-qubits.md` Corollary 3.3, Conjecture 3.5.

## History

- 2026-10-10 created in round 29 by route 04.
- 2026-10-10 refereed Correct after fixes by round 29 route 14 (`attacks/round29-depth/14-referee-04.md` S0685/S0686): `kind` set to theorem (reduction cards are theorem-kind, ledger README); `concludes: [S0687]` is valid only with S0687's corrected one-question Statement ("Is $a^*(n)\le2n$ for all $n$?"), see S0687. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
