---
id: S44261
aliases: [S44261]
kind: theorem
title: reduction - MC (S43380) with constants eps, eta, C implies LOWCAP (S44260) with eps' < eps and eta/2
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S43380-mc-capture-equivalence
uses: [S0040, S43381]
assumes: [S43380]
concludes: [S44260]
related: [S44262, S4552]
proofs: [attacks/auto-S43380-mc-capture-equivalence/README.md#01-equivalence]
referees: [attacks/auto-S43380-mc-capture-equivalence/referees.md#02-referee-s44261]
superseded_by:
tags: [capture, reduction, T-state]
lean:
statement_sha: fbbfbe96e51cda19
---

## Statement

Let $v=|T\rangle^{\otimes n}$. If Conjecture MC ([[S43380]]) holds with constants $\epsilon,\eta,C$, then for every $0<\epsilon'<\epsilon$ and all sufficiently large $n$, every list of at most $n^{2+\epsilon'}$ stabilizer states on $n$ qubits, with span $V$, satisfies $\|P_Vv\|^2<2^{-\eta n/2}$. In particular Conjecture LOWCAP ([[S44260]]) holds.

## Description

**Proof** (`attacks/auto-S43380-mc-capture-equivalence/README.md#01-equivalence`, Theorem 1).

1. This is the induction of [[S43381]], started from a list of mass $\pi_0\ge2^{-\eta n/2}$ instead of $1-\delta^2$.
2. While the mass stays at least $2^{-\eta n}$, MC kills at least $n^{1+\epsilon}$ terms per step, at mass cost $2^{-C}$. The step uses the projected list of Lemma 1 in the proof file of [[S43381]].
3. This runs for more than $\eta n/(2C)$ steps and leaves a nonempty list.
4. So the list had more than $\frac\eta{2C}n^{2+\epsilon}>n^{2+\epsilon'}$ terms.

With [[S44262]], MC and LOWCAP are equivalent up to constants. MC's popular Pauli therefore adds nothing beyond the capture bound.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent C (claim S43380, PR 134).
- 2026-12-03 refereed: Correct (`02-referee-S44261.md`).
