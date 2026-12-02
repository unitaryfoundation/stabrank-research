---
id: S41566
aliases: [S41566]
kind: theorem
title: reduction - the three OAI26 statements (S41562, S41563, S41564) imply the strict-gap spectral point S41565 (equilateral triangle with the midpoint of a side)
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S41561]
assumes: []
concludes: []
related: [S41562, S41563, S41564, S41565, S41569]
proofs: [attacks/round64-spectral-point/01-liu-zhou-analysis.md, "literature: Liu, Zhou, An exponential lower bound on the exact stabilizer rank, hexagon:2611.01073v1 (2026-11-25), proof of Claim 1"]
referees: [attacks/auto-S41569-referee-liu-zhou-chain/01-referee-S41566.md]
superseded_by:
tags: [reduction, asymptotic-spectrum, tensor, round64]
lean:
statement_sha: 51c333f84b18fdba
---

## Statement

If [[S41562]], [[S41563]] and [[S41564]] hold, then [[S41565]] holds with $S=\{A,B,C,M\}$, where $A,B,C$ are the vertices of a unit equilateral triangle in $\mathbb R^2$ and $M$ is the midpoint of $AB$, and with $\phi$ any spectral point on $S$ satisfying $d_\phi(a,b)=\frac23\|a-b\|_2$ for all $a,b\in S$.

## Description

Liu and Zhou's proof of their Claim 1, checked line by line.

Proof. The hull of $S$ has half-perimeter $\frac32$, so [[S41562]] gives $\phi$ with $d_\phi=\frac23\|\cdot\|_2$: the sides have $d=\frac23$ (so $\phi(E_{AB})=\phi(E_{BC})=\phi(E_{CA})=2^{2/3}$), $d(M,A)=d(M,B)=\frac13$ and $d(M,C)=\frac1{\sqrt3}$. Suppose $\phi(U)\le2^j$ for all $j\ge1$ and $U\in V_j$. Apply [[S41563]] with weights $w_A=w_B=w_C=1$, $w_M=0$: the tensors in the supremum are the nonzero elements of the spaces $V_h$, so the new party $p$ has $d(p,A)+d(p,B)+d(p,C)\le1$, and the old distances are kept. The triangle inequality gives $d(p,A)+d(p,B)\ge\frac23$ and its two analogues, whose sum is $2(d(p,A)+d(p,B)+d(p,C))\ge2$. Hence all are equalities and $d(p,A)=d(p,B)=d(p,C)=\frac13$. Both $p$ and $M$ are at distance $\frac13=\frac12d(A,B)$ from $A$ and from $B$, so [[S41564]] gives $d(p,M)=0$ and then $d(p,C)=d(M,C)$, that is $\frac13=\frac1{\sqrt3}$, a contradiction. So some $j$ and $\Psi\in V_j$ have $\phi(\Psi)>2^j$.

The argument is not effective: it gives neither $j$ nor $\Psi$ nor the size of the gap.

## Evidence

`attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 4. Liu and Zhou, page 4 and Figure 1.

## History

- 2026-11-26 created; proof transcribed and checked by the carding agent, not refereed.
- 2026-11-27 The hypotheses were discharged. The application of this implication, including its proved hypotheses, is recorded in the dependencies of [[S41565]].
- 2026-12-02 referee (`attacks/auto-S41569-referee-liu-zhou-chain/01-referee-S41566.md`, fresh-context subagent, agent B's pull request 28): Correct; compared with Liu and Zhou's proof of Claim 1 (p. 4 of the fetched preprint) step by step: distances, weights $(1,1,1,0)$ giving the spaces $V_h$, the extension point at $\frac13$ from each corner, $d(p,M)=0$, the contradiction. Minor: `assumes`/`concludes` are empty although the card is a reduction (its hypotheses are proved cards). Status set to refereed.
