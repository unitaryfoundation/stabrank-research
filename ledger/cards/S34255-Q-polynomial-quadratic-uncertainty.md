---
id: S34255
aliases: [S34255]
kind: question
title: Q - polynomial quadratic uncertainty - does every nonzero combination of k stabilizer states on a common flat vanish on at most a 1 - k^(-C) fraction of it
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001]
assumes: []
concludes: []
related: [S1485, S2385, S34251, S34252, S34253]
proofs: []
referees: []
superseded_by:
tags: [quadratic-uncertainty, junk, rigidity, open]
lean:
statement_sha: 3570631de2ee1eb1
---

## Statement

Let $\theta^*_k$ be the supremum, over $D\ge0$ and over nonzero functions $f=\sum_{j\le k}c_j\phi_j$ on $\mathbb F_2^D$ with each $\phi_j$ of the form $i^{L}(-1)^{q}$ ($L$ affine, $q$ of degree at most $2$), of the fraction of $\mathbb F_2^D$ on which $f$ vanishes. Is there a constant $C$ with $1-\theta^*_k\ge k^{-C}$ for all $k\ge1$?

## Description

Known (route file of line 52): $\theta^*_2=\theta^*_3=\frac34$ ([[S34251]], [[S34252]]); $\theta^*_{2^t}\ge1-4^{-t}$ (tensor powers of $(-1)^{y_1y_2}+(-1)^{y_1+y_2}=2\delta_{00}$), so $C\ge2$ is needed and $C=2$ would be sharp; $1-\theta^*_k\ge2^{-3(k-1)}$ (Warning, [[S34253]]) and $\ge\frac3{4^k-1}$ ([[S2385]], proved, unrefereed). Four terms: $\theta^*_4\ge\frac{15}{16}$; unit exact four-term relations are pairings ($E_{12}=E_{34}$, $E_{13}=E_{24}$, $E_{14}=E_{23}$ cover the flat), and every exact four-term relation has a pair of invariance codimension $\le3$. Whether $\theta^*_4=\frac{15}{16}$ is open.

Why it matters. (1) A yes implies $\operatorname{fs}(|0^n\rangle)\ge2^{n/C}$ for the full-support rank of [[S2385]]: $k$ full-support terms summing to $|0^n\rangle$ give nonzero density $2^{-n}\ge k^{-C}$. The ledger has only $n^2/(144\log_2 2n)\le\operatorname{fs}(|0^n\rangle)\le2^{\lceil n/2\rceil}$, so the question is at least as hard as an exponential full-support lower bound for basis states (compare [[S1485]]). (2) It is the threshold that cell rigidity at the third layer (line 52, Proposition 1.9) runs on: junk of a $k$-term cell with density above $\theta^*_k$ in its flat cancels identically and, by [[S34253]], aligns two terms.

## Evidence

`attacks/round52-first-rungs/52-cancellation-rigidity.md`, Sections 1.5 and 2.

## History

- 2026-11-22 created in round 52 by line 52.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-22 note (`attacks/round52-first-rungs/74-pg-goal-chain.md`, Section 2): applied to $f=\delta_0$ on $\mathbb F_2^D$, a yes with constant $C$ gives $Q(D)\ge2^{D/C}$ for the full-support rank of a point ([[S4522]]); the best known is $Q(n)=\Omega(n^2/\log n)$, and the best known uncertainty is $1-\theta^*_k\ge2^{-12\sqrt{k\log_2(2k)}}$ ([[S2303]](2)). So this question is at least as hard as an exponential lower bound on $Q$.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
