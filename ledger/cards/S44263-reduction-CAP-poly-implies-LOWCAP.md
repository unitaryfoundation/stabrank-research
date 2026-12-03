---
id: S44263
aliases: [S44263]
kind: theorem
title: reduction - CAP_poly (S42940) implies LOWCAP (S44260) for every eps > 0 and every eta < beta
status: proved
priority: normal
date: 2026-12-03
round: attacks/auto-S43380-mc-capture-equivalence
uses: [S0040, S42942]
assumes: [S42940]
concludes: [S44260]
related: [S42945, S42947, S43823, S43743, S43380]
proofs: [attacks/auto-S43380-mc-capture-equivalence/01-equivalence.md]
referees: []
superseded_by:
tags: [capture, reduction, T-state]
lean:
statement_sha: fd6f932a4cbea3f4
---

## Statement

Let $F=\cos^2\frac\pi8$, $\beta=\log_2\frac1F$ and $v=|T\rangle^{\otimes n}$. If Conjecture CAP_poly ([[S42940]]) holds with constants $A,C$, then for every $\epsilon>0$, every $0<\eta<\beta$ and all sufficiently large $n$, every list of at most $n^{2+\epsilon}$ stabilizer states on $n$ qubits, with span $V$, satisfies $\|P_Vv\|^2<2^{-\eta n}$. In particular Conjecture LOWCAP ([[S44260]]) holds.

## Description

**Proof** (`attacks/auto-S43380-mc-capture-equivalence/01-equivalence.md`, Theorem 3). The span has dimension $d\le n^{2+\epsilon}$. If $d=0$ the mass is $0$. Otherwise, by the definition of $f^*$ and its monotonicity ([[S42942]](2)), the mass is at most $f^*(d)F^n\le An^{C(2+\epsilon)}2^{-\beta n}<2^{-\eta n}$ for large $n$.

With [[S44262]], MC ([[S43380]]) is thus implied by:
- CAP_poly;
- CAP_16, through [[S42945]];
- S42120, through [[S42947]];
- IN-SPAN, through [[S43823]];
- HF, through [[S43743]].

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent C (claim S43380, PR 134); awaiting a referee.
