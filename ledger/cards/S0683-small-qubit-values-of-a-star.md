---
id: S0683
aliases: [S0683]
kind: computation
title: a*(1) = 0, a*(2) = 1, and rigid products give a*(n) >= n for n = 3, 4 and n >= 6, a*(5) >= 4
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0123, S0124, S0940, S0681, S0100, S4181]
assumes: []
concludes: []
related: [S0687, S0682, S0105, S0183, S0546]
proofs: [attacks/round29-depth/04-depth-vs-qubits.md]
referees: [attacks/round29-depth/14-referee-04.md]
superseded_by:
tags: [exact, computer-assisted, 2-adic, qubits, lower-bound]
lean:
statement_sha: 37a4e5da707f6919
---

## Statement

Let $a^*(n)=\max\{a_{\max}(V):V\subseteq\mathbb Q(i)^{2^n}\text{ stabilizer-spanned}\}$. Then $a^*(1)=0$ and $a^*(2)=1$. With $R_3$ the rigid $3$-qubit span of [[S0681]] ($a_{\max}=3$), $V_4$ of [[S0546]] and $V_1=\mathrm{span}(\mathbf 1,i^{x_1}(-1)^{x_2})$ ([[S0110]](ii)), the rigid products $R_3^{\otimes a}\otimes V_4^{\otimes b}\otimes V_1^{\otimes c}$ have $a_{\max}=3a+4b+c$ on $3a+4b+2c$ qubits; hence $a^*(n)\ge n$ for $n=3,4$ and all $n\ge6$, and $a^*(5)\ge4$.

## Description

$a^*(2)=1$ by exhaustive exact computation over all $60$ rays on $2$ qubits (every pair and triple through one of the three monomial-Clifford orbit representatives; monomial Cliffords preserve $a_{\max}$); dimension $4$ is the full space. The products are additive by S0124 (rigid spans have no Pauli pair). These were the records for $n\le10$ when Question 3.7 ($a^*(n)\le n$?) was open; route 03's two-strand chains (round 29, `03-catch-up.md` Theorem 3.2, pending referee) give $a^*(n)\ge2n-2\lceil\log_2n\rceil-4$, larger from $n=11$ on.

Referee notes (route 14). (i) Iterating S0124 over several factors needs the partial products to be rigid, which is S0123 (added to `uses`). (ii) Consistency: on $\mathbb F_2^2$ every non-affine quadratic $q$ has $q$ or $q+1$ a product of two affine functions, so S0110(iii) never gives $2$ at rank $2$ on two qubits; $V_1$ is S0105's span. (iii) S0681 (source of $R_3$) is a round-29 card, refereed in the same report.

## Evidence

`uv run --with numpy python scripts/r29_04_two.py` (histograms: $M=2$: $171\times0$, $6\times1$; $M=3$: $4815\times0$, $180\times1$); `uv run --with numpy python scripts/r29_04_slice.py R3xV1 noslice` ($a_{\max}(R_3\otimes V_1)=4$). Route file Computation 1.4, Proposition 1.5, Computation 1.7. Independent check without orbit reduction (route 14): `scripts/r29_14_check.py two_all` over all $1770$ pairs and $33300$ independent triples of the $60$ rays, maximum $a_{\max}=1$ (log `attacks/round29-depth/logs/r29_14_check.log`).

## History

- 2026-10-10 created in round 29 by route 04.
- 2026-10-10 refereed Correct after fixes by round 29 route 14 (`attacks/round29-depth/14-referee-04.md` S0683: exhaustive recomputation of $a^*(2)=1$ with independent code and no symmetry reduction; $R_3\otimes V_1$ recomputed; product clause checked; S0123 added to `uses`). Status set to refereed.
- 2026-10-12 archived by the coordinator (ledger review): correct, but it serves the universal exchange law or the qubit-count bounds on $a_{\max}$, both closed by [[S0664]] and [[S0667]]; no open card depends on it.
- 2026-10-30 Edge S0110 re-pointed to S4181: $V_1$ has $\lambda=x_1$, non-constant, so clause (ii) applies; the sealed Statement still names S0110; see attacks/round36-referee/Y2-report.md.
