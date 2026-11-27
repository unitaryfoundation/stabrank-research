---
id: S1322
aliases: [S1322]
kind: conjecture
title: Conj - integral vectors with a lossless 0/1 lift have e_min(c) <= C log2 chi(c)
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S1320, S1321]
assumes: []
concludes: []
related: [S0925, S0627, S0585, S0381, S0663, S1323, S1324, S1330, S1325, S1326, S2280, S2281, S2282, S2283]
proofs: []
referees: [attacks/round29-depth/46-referee-36.md]
superseded_by:
tags: [conjecture, 0/1-target, contraction, exchange, round29]
lean:
statement_sha: 7eafacb338282bcb
---

## Statement

There is a constant $C$ such that for all $n,k\ge0$, every unnormalised stabilizer state $\varphi$ on $k$ qubits, and every $\tilde t\in\{0,1\}^{2^{n+k}}$ whose contraction $c=\Phi_\varphi\tilde t$ ([[S1320]]) satisfies $\chi(c)=\chi(\tilde t)=M\ge2$, one has $e^{\min}(c)\le C\log_2M$.

## Description

The lift form of the $0/1$ log law. For $k=0$ ($\varphi=1$, $c=\tilde t$) it is $A_{01}(M)\le C\log_2M$, which is what [[S0627]] needs ([[S1324]]); it follows from [[S0925]] ([[S1323]]) because every rank-attaining span of $\tilde t$ maps onto a rank-attaining span of $c$ without gaining depth ([[S1321]]). It is false for general integral $c$ ([[S0381]] with [[S0663]]), so it asserts exactly that the deep integral vectors have no lossless $0/1$ lift: the $0/1$ lever is a statement about the rank of lifts. **Equivalence (referee, route 46):** the conjecture is equivalent, with the same $C$, to "$A_{01}(M)\le C\log_2M$ for all $M\ge2$" ([[S0585]]): $k=0$ gives one direction, and conversely a lossless lift has $e^{\min}(c)\le e^{\min}(\tilde t)\le A_{01}(M)$ by [[S1320]](3). So it is the $0/1$ log law restated through lifts; [[S0925]] implies it ([[S1323]]) and it implies [[S0627]] ([[S1324]]). Evidence: one-ancilla lifts of the rigid span $V_4$ keep depth $4$ only for $0/1$ vectors $c$, and those lifts are Clifford images of $|0\rangle c_0$ with $\chi\le3$ ([[S1325]]); product one-ancilla lifts of two-strand chains with $L\le3$ lose at least $(M-2)/2$ ranks ([[S1326]]).

## Evidence

- `attacks/round29-depth/36-unit-tower-growth.md` Sections 2b, 3, 6.

## History

- 2026-10-10 created in round 29 by route 36.
- 2026-10-10 refereed by round 29 route 46 (`attacks/round29-depth/46-referee-36.md` Section 3): well-posed, stays `stated`; Description records that it is equivalent to the log form of $A_{01}$, and the evidence sentence is sharpened by route 46's $V_4$ check. Statement unchanged.
- 2026-10-14 progress in round 30 route 31 (S2280-S2283): universal mod-varpi valuation-tower cascade and direction-space decoupling eliminate off-support Walsh shifts on two-strand chains.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
