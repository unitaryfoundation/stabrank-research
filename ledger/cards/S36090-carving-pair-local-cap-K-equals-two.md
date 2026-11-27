---
id: S36090
aliases: [S36090]
kind: proposition
title: carving pair - every non-full stabilizer state t is cancelled on its whole support by one larger state u with u = t on supp t, and every Pauli fixing t fixes at most t and u; BM fails for every r >= 1 already with K = 2
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001]
assumes: []
concludes: []
related: [S35824, S35970, S35822, S36173, S36091]
proofs: [attacks/round54-second-layer/10-bounded-multiplicity.md]
referees: [attacks/round54-second-layer/16-referee-10.md]
superseded_by:
tags: [cancellation, alignment, counterexample, local-cap, second-layer]
lean:
statement_sha: 8c6286f05c1af035
---

## Statement

Let $t$ be a stabilizer state on $n$ qubits whose support $A_t$ has dimension $d_t<n$. There is a stabilizer state $u$, not proportional to $t$, whose support $A_u\supsetneq A_t$ has dimension $d_t+1$ and with $u(x)=t(x)$ for all $x\in A_t$. Then $t-u$ vanishes on all of $A_t$, and every Hermitian Pauli operator $Q$ with $Qt=t$ satisfies $|\{w\in\{t,u\}:Qw=w\}|\le2$. Consequently the statement of S35824 fails for every $r\ge1$ with $K=2$ and $W=A_t$ of unbounded dimension. For $d_t=n$, the pair $t$, $t\mathbf 1_W$ ($W\subseteq A_t$ any subflat) vanishes on $W$ with the same multiplicity bound.

## Description

The simplest refutation of BM ([[S35824]]); the refutation itself is [[S35970]] (referee 06 of line 02, a three-term lifted padding). Proof: write $t=\kappa i^{L}(-1)^q$ on $A_t$, pick $w\notin V_t$, identify $A_u=A_t\cup(A_t+w)$ with $A_t\times\mathbb F_2$ and extend $L,q$ trivially in the new coordinate; the multiplicity claim is trivial since only two states are present. Reading: exact cancellation on a face, or on the whole support, never needs more than one partner, and the partner is *larger* than $t$ (carving). So no local statement (one term, the vanishing of the combination on a subset of its support, Pauli multiplicities) certifies a Pauli shared by three terms, or a group move of rate above $1$ (any group move kills at most $2\le|P|$ of $t,u$); compare [[S36173]](b). For a term of maximal dimension carving is impossible; see [[S36091]], [[S36092]].

## Evidence

`attacks/round54-second-layer/10-bounded-multiplicity.md`, Section 1.1 (Theorem 1, variants (a)-(c)) and Section 1.6 (Proposition 6).

## History

- 2026-11-22 created in round 54 by line 10.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/16-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
