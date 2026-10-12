---
id: S0390
aliases: [S0390]
kind: conjecture
title: Conj - single-class law - every unit lift has height at most 2 log2 J
status: stated
priority: parked
date: 2026-10-05
round: attacks/round26-towers
uses: [S0100, S0144, S0164, S0391]
related: [S0171, S0170, S0380, S0384, S0426]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, single-class, open]
statement_sha: 71537c23679c25ca
---

## Statement

Every independent family $J$ of pieces and every unit lift $g \in (R^\times)^J$ satisfy $h(J,g) \le 2\log_2|J|$. Thus, every single-class rank-attaining decomposition of an integral vector has $e \le 2\log_2|J_0|$.

## Description

Conjecture (SC') of `attacks/round26-towers/02-tall-towers.md` §3. By [[S0391]] (formerly [[S0389]]) it is equivalent to the single-class rank-attaining law (SC), it holds when the 2-point graph of $J$ is connected (then $h\le2\log_2\mu^*$), for exact 2-covers and for $|J|\le3$ (then $h\le2$), and in general $h\le c\log_2c+2c\log_2\mu^*$ with $c$ the number of components. The quadric Hadamard towers ([[S0170]]) are tight. **Not proved in general**: a counterexample needs $h\ge3$, a point of multiplicity $\ge4$, a disconnected 2-point graph and unit ratios outside $\mu_4$ between components (Cor 3.5(4)). The card was created with `status: proved` by the coordinator's card script on 2026-10-05; the route file never claimed a general proof, and the status was corrected on review.

## Evidence

`attacks/round26-towers/02-tall-towers.md` §3: Props 3.2, 3.4, 3.7, Cor 3.5 (partial results, carded as [[S0391]]); Computation 3.6 verifies (SC') exactly for $|J|\le4$ on $\le3$ qubits (`scripts/r26_02_single_class_search.py`, logs `attacks/round26-towers/data/r26_02_sc_*.log`), tight at $|J|=4$ on 2 qubits.

## History

- 2026-10-05 created in round 26 by agent 02.
- 2026-10-06 coordinator review (round 26 close): downgraded from `proved` theorem to `stated` conjecture; the route proves only the connected / bounded-components cases ([[S0391]]).
- 2026-10-12 parked by the coordinator (ledger review): a single-class analogue of the refuted log law [[S0426]], kept open but off the frontier; no open card depends on it.
