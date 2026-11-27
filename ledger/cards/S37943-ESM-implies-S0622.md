---
id: S37943
aliases: [S37943]
kind: theorem
title: ESM (S37942) implies chi(W_m^(x)3) >= c0 (floor(m/2) - 1) m^(1+eps) and chi(D^n_3) >= n^(2+eps') for every eps' < eps, hence S0622 at k = 3
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37941, S34130]
assumes: [S37942]
concludes: [S0622]
related: [S37786, S37704, S37944, S37945]
proofs: [attacks/round57-layer-three/09-referee-04.md]
referees: []
superseded_by:
tags: [W-state, third-layer, reduction, super-quadratic]
lean:
statement_sha: c158659ab97b3c81
---

## Statement

If [[S37942]] holds with constants $\epsilon,c_0$, then for all large $m$, $\chi(W_m\otimes W_m\otimes W_m)\ge c_0(\lfloor m/2\rfloor-1)\,m^{1+\epsilon}$, and for all large $n$, $\chi(D^n_3)\ge c_0(\lfloor n/6\rfloor-1)\lfloor n/3\rfloor^{1+\epsilon}$. Hence [[S0622]] holds at $k=3$ with every exponent below $2+\epsilon$.

## Description

Reduction card. [[S37941]] with $\Phi=W_m\otimes W_m$, $a=m$, $g=c_0m^{1+\epsilon}$ gives the first bound. Block-parity projection [[S34130]] (with blocks of sizes $\ge\lfloor n/3\rfloor$ and $\langle0|$ on surplus qubits, which only lowers rank) gives $\chi(D^n_3)\ge\chi(W_{\lfloor n/3\rfloor}^{\otimes3})$, and $\lfloor\lfloor n/3\rfloor/2\rfloor=\lfloor n/6\rfloor$. Same mechanism as [[S37786]] (ESh) and S37704 (SM), which become special cases through [[S37944]], [[S37945]].

## Evidence

`attacks/round57-layer-three/09-referee-04.md`, Section 1.4.

## History

- 2026-11-23 created by the round-57 referee of line 04 (`09-referee-04.md`).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
