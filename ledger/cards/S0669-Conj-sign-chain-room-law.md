---
id: S0669
aliases: [S0669]
kind: conjecture
title: Conj - room law, a sign chain on base F_2^m has a_max <= 2(m-2)
status: refuted
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0562]
related: [S0660, S0663, S0388, S0667]
proofs: []
referees: []
superseded_by:
tags: [chain, a-max, conjecture, round29]
statement_sha: c82f47a7950169a1
---

## Statement

For $m\ge3$, every sign chain ([[S0562]]) on base $\mathbb F_2^m$ (any number of levels, any partitions) spans a $V$ with $a_{\max}(V)\le2(m-2)$.

## Description

The true law behind the round-28 "catch-up": depth is limited by room in the base, not by the lattice. Sharp: two-strand chains with $m=L+3$ attain $2(m-2)$ ([[S0663]]). Evidence: all round-28 chain data ($m=4$: $339$ chains, max $4$; $m=5$: $698$ chains, max $6$), the probes of round 29 route 03 Computation 4.4 ($m=3$: $246$ chains, max $2$; $m=4$ four levels with up to $6$ flats: max $2$), and round 29 route 02's six-level chains on $m=7$ (max $10$). What is proved ([[S0660]]): depth grows by at most $2$ per level and resets when a level's target or complement is shallow; a proof would need that every live level costs a dimension of room. Weaker true statement: $e^{\min}(V,t_L)\le2(2^m-2)$ since $|Z_k|$ strictly decreases along a live run. In qubit terms the conjecture says sign chains satisfy $a_{\max}\le2n$. Round 29 route 12 (`attacks/round29-depth/12-referee-03.md` Section 3.4) re-evaluated route 02's base-$\mathbb F_2^6$ chain (`attacks/round29-depth/data/r29_02_chain_L5_m6_s2902_t591.txt`, $n=9$, $M=30$) with the round-28 support enumerator: $a_{\max}=10>2(m-2)=8$. So the conjecture is false if that chain is a sign chain (route 02 to confirm).

## Evidence

- `attacks/round29-depth/03-catch-up.md` Conjecture 4.3, Computations 4.2 and 4.4.
- Counterexamples (route 02, `attacks/round29-depth/02-sign-chains.md`, chains built by the round-28 sign-chain constructor, so sign chains by definition): base $\mathbb F_2^6$, seed 2902 trial 591, $9$ qubits, $M=30$, $a_{\max}=10>8$; base $\mathbb F_2^7$, seed 2903 trial 1954, $10$ qubits, $M=40$, $a_{\max}=12>10$; each checked by three independent exact enumerations (`scripts/r29_02_rays.py`, the round-28 support routine, `scripts/r29_12_load02.py`). Dumps in `attacks/round29-depth/data/`.

## History

- 2026-10-10 created in round 29 by route 03.
- 2026-10-10 round 29 route 12: $a_{\max}=10>8$ on route 02's base-$\mathbb F_2^6$ chain (exact, `scripts/r29_12_load02.py`, log `attacks/round29-depth/logs/r29_12_load02_t591.log`); false if that chain is a sign chain, route 02 to confirm. Status stays stated.
- 2026-10-10 **refuted**: route 02 confirmed the chain is a sign chain (round-28 constructor) and added a second one on base $\mathbb F_2^7$ with $a_{\max}=12$; both triple-checked exactly. The same chains show $a_{\max}>n$ already at $n=9$ ([[S0642]]). Status set to refuted by the coordinator; route 15 (`attacks/round29-depth/15-referee-02.md`) re-verified both chains with independent code ($70$ and $130$ rays, $R/\varpi^{10}$ and $R/\varpi^{12}$) and checked Definition 2.3 of [[S0562]] from the pieces, confirming the refutation. Note: `scripts/r29_12_load02.py` shares the round-28 support routine with route 02's second check, so the independent methods are two, not three.
