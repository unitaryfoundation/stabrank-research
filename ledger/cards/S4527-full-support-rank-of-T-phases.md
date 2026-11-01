---
id: S4527
aliases: [S4527]
kind: proposition
title: full-support rank of zeta_8^|x| - value 3 at n=2, recursion f(m+2p) <= 2^p f(m), bound 3 2^(n/2-1) for even n
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4520]
assumes: []
concludes: []
related: [S4481, S4528]
proofs: [attacks/round39-fullsupport/L08-note.md]
referees: [attacks/round39-fullsupport/referee-T16.md]
superseded_by:
tags: [T-state, full-support, recursion, round39]
lean:
statement_sha: 925c21da7ca97c43
---

## Statement

Let $f(n)$ be the least number of full-support Clifford phases whose linear combination is $\zeta_8^{|x|}$ on $\mathbb F_2^n$, $\zeta_8=e^{i\pi/4}$. Then $f(1)=2$, $f(2)=3$, and $f(m+2p)\le2^pf(m)$ for $0\le p\le m$. Hence $f(n)\le2^{(n+1)/2}$ for odd $n$ and $f(n)\le3\cdot2^{n/2-1}$ for even $n$.

## Description

From the identity of S4520, $\zeta_8^{|x|}=\zeta_8^{|\Pi x|}\prod_ji^{\theta_j}$, with each $i^{\theta_j}$ two-term and $\Pi$ linear. $f(2)\ge3$ by the two-circle argument, $f(2)\le3$ by interpolation on $\{0,1,2\}$ with $1,i^{|x|},(-1)^{|x|}$. A base case with $f(b)<2^{b/2}$ would beat rate $1/2$ by tensor powers; none is known.

## Evidence

`attacks/round39-fullsupport/L08-note.md`, Proposition 4.2.

## History

- 2026-10-31 created in round 39 by agent L08.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T16.md`): Minor. Every clause holds. Slip: entries of $t\bar\phi$ are conjugated in the note; repaired by naming $\bar\phi=(1,u,v,w)$. Interpolation, identity (1.1), pullback and both parity inductions recomputed. |
