---
id: S0681
aliases: [S0681]
kind: computation
title: slicing costs: V_4 costs 4 at x_0, x_1; the 3-qubit record R_3 is slice-trivial with cost 3 at every qubit
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0680, S0940, S0100]
assumes: []
concludes: []
related: [S0682, S0683, S0546]
proofs: [attacks/round29-depth/04-depth-vs-qubits.md]
referees: [attacks/round29-depth/14-referee-04.md]
superseded_by:
tags: [exact, computer-assisted, 2-adic, qubits, slicing]
lean:
statement_sha: a10d5a42ebed7447
---

## Statement

With $c_j$ as in [[S0680]]: (i) for $V_4$ of [[S0546]] both slices at $x_0$ and at $x_1$ satisfy $L_S=L_V$, so $c_0(V_4)=c_1(V_4)=4$, while at $x_2,x_3$ one slice has $a_{\max}=2$ and full dimension $4$; (ii) for the rigid span $R_3=\mathrm{span}\{\mathbf 1,(-1)^{x_0x_1+x_2},i^{u_3},i^{u_4}\}\subseteq\mathbb Q(i)^8$ with exponent tables $u_3=03101201$, $u_4=03123021$ (point order $x=0,\dots,7$, $x_k$ = bit $k$), $L_{R_3}/L_S(R_3)\cong R/\varpi\oplus R/\varpi^2\oplus R/\varpi^3$, and at every qubit both slices satisfy $L_S=L_V$, so $c_j(R_3)=3$ for $j=0,1,2$. Consequently there is no inequality $a_{\max}(V)\le\max_ca_{\max}(\pi_cV)+2$ at a suitably chosen qubit, and slicing is not a halving step.

## Description

Exact values by `sigma_and_amax`. $c_j=a_{\max}$ exactly when both slices are lattice-trivial, since $c_j\le a_{\max}$. So a qubit induction for a bound $a^*(n)\le Cn$ cannot proceed one qubit at a time with a per-step cost $2$; depth $3$ on $3$ qubits appears entirely by gluing two lattice-trivial halves. Products of rigid spans inherit these cost lower bounds (S0124).

Referee note (route 14): the slices of $R_3$ at qubits $0$ and $1$ of dimension $4$ are the whole of $\mathbb Q(i)^4$, so their triviality is automatic; the substantive slices are those at qubit $2$ (dimension $3$). Since $a^*(2)=1$ (S0683), every $3$-qubit span with $a_{\max}=3$ has cost $\ge2$ at every qubit.

## Evidence

`uv run --with numpy python scripts/r29_04_slice.py V4` and `... R3x` (seconds); witness found by `scripts/r29_04_r3.py 3000 1`. Route file Computations 1.2 and 1.7. Independent rebuild: `uv run --with numpy python scripts/r29_14_check.py r3` and `... v4` (route 14 file Section 4).

## History

- 2026-10-10 created in round 29 by route 04.
- 2026-10-10 refereed Correct by round 29 route 14 (`attacks/round29-depth/14-referee-04.md` S0681: $R_3$ rebuilt from the card's tables with independent code, exponents $[0,1,2,3]$, $|\Sigma|=4$, all six slices lattice-trivial; $V_4$ slices and dimensions reproduced). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
