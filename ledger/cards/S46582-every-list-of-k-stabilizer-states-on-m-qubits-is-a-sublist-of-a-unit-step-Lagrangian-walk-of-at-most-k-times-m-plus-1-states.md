---
id: S46582
aliases: [S46582]
kind: proposition
title: walk embedding - every list of k' stabilizer states on m qubits is a sublist of a list of at most k'(m+1) stabilizer states whose consecutive Lagrangians are at distance at most 1, so MESO for unit-step walks of length m^(2-eps) covers general lists only below m^(1-eps) states
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S42125-qubit-budget-frames
uses: [S0001, S44620, S2301]
related: [S42125, S46581, S45220]
proofs: [attacks/auto-S42125-qubit-budget-frames/README.md#01-agent-qubit-budget]
referees: [attacks/auto-S42125-qubit-budget-frames/referees.md#04-referee-s46582]
superseded_by:
tags: [extent, rank-extent, NORM-BASED]
lean:
statement_sha: 125173274a4250f8
---

## Statement

Let $D(\Lambda,\Lambda')=m-\dim(\Lambda\cap\Lambda')$ as in [[S44620]]. Every list $\phi_1,\dots,\phi_{k'}$ of stabilizer states on $m$ qubits is a sublist of a list $\psi_0,\dots,\psi_N$ of stabilizer states with $N+1\le k'(m+1)$ and $D(L_{\psi_t},L_{\psi_{t+1}})\le1$ for every $t$.

## Description

**Consequence for [[S42125]].** MESO restricted to unit-step walks of length $m^{2-\epsilon}$ implies bounds for general lists of at most $m^{2-\epsilon}/(m+1)<m^{1-\epsilon}$ states. There $\xi\le2^{k'}-1$ ([[S2301]](2)) is already of MESO size. So unit-step walks are a special case of MESO, not a reduction target.

**Proof** (`README.md#01-agent-qubit-budget`, Proposition 4).
- Let $I=L_\phi\cap L_{\phi'}$. In $I^\perp/I$, of dimension $2D$, their images are transverse, so they have dual bases $e_i$ and $f_j$.
- The preimages of $\langle f_1,\dots,f_j,e_{j+1},\dots,e_D\rangle$ are Lagrangians at unit steps from $L_\phi$ to $L_{\phi'}$. The path is geodesic; the interpolation step also follows from [[S45220]](1).
- Every Lagrangian carries a stabilizer state; put one on each of them.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S42125, run 94, PR 195).
- 2026-12-07 refereed by a fresh-context referee (`04-referee-S46582.md`): Correct. The referee re-derived the symplectic algebra and the count, and checked the MESO reading and the use of [[S2301]](2).
  - Required fix: the `proofs` pointer resolves once the note is folded into the README. It is folded in this PR.
  - Optional fixes applied: "their images", the citation of [[S45220]](1), and the stabilizer state on each Lagrangian.

  Not a duplicate of [[S44620]], [[S45220]], [[S45420]] or [[S46060]]. Status refereed.
