---
id: S44262
aliases: [S44262]
kind: theorem
title: reduction - LOWCAP (S44260) with constants eps, eta implies MC (S43380) with eps, eta and every C, vacuously
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43380-mc-capture-equivalence
uses: [S0040]
assumes: [S44260]
concludes: [S43380]
related: [S44261]
proofs: [attacks/auto-S43380-mc-capture-equivalence/README.md#01-equivalence]
referees: [attacks/auto-S43380-mc-capture-equivalence/referees.md#03-referee-s44262]
superseded_by:
tags: [capture, reduction, T-state]
lean:
statement_sha: 53ab3acbb0fe8f49
---

## Statement

Let $v=|T\rangle^{\otimes n}$. Suppose that for some $\epsilon>0$ and $\eta>0$ and all sufficiently large $n$, every list of at most $n^{2+\epsilon}$ stabilizer states on $n$ qubits, with span $V$, satisfies $\|P_Vv\|^2<2^{-\eta n}$ (Conjecture LOWCAP, [[S44260]]). Then Conjecture MC ([[S43380]]) holds with these $\epsilon$ and $\eta$ and with every $C>0$.

## Description

**Proof** (`attacks/auto-S43380-mc-capture-equivalence/README.md#01-equivalence`, Theorem 2). For large $n$, no list meets the hypothesis of MC, so MC holds vacuously.

Together with [[S44261]], this makes MC equivalent to LOWCAP up to constants.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent C (claim S43380, PR 134).
- 2026-12-03 refereed: Correct (`03-referee-S44262.md`).
