---
id: S35001
aliases: [S35001]
kind: computation
title: L5 by exhaustive exact search - among the 464289 three-dim subspaces of the 4-qubit odd sector through W_4 spanned by stabilizer states, none holds five stabilizer states in general position (at most four)
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S34160]
assumes: []
concludes: []
related: [S34161, S34280, S33866, S33865, S35000]
proofs: [attacks/round52-first-rungs/numerics/NV-verification.md]
referees: []
superseded_by: S35150
tags: [computation, verification, exact, W-state, product-class]
lean:
statement_sha: a79a9c8b66906eaa
---

## Statement

Let $\mathcal O_4=\mathbb C^{O_4}$ be the span of the odd-weight basis states of $4$ qubits. No $3$-dimensional subspace $V\subseteq\mathcal O_4$ with $W_4\in V$ contains five stabilizer states any three of which are linearly independent. More precisely, the subspaces $V\ni W_4$ of dimension $3$ spanned by stabilizer states number $464289$; the number of stabilizer rays in such a $V$ is $2,3,4,5,6,7,8$ for $412398$, $47880$, $2352$, $336$, $1197$, $42$, $84$ of them; and in every $V$ the largest set of stabilizer states with all triples independent has at most $4$ members.

## Description

Independent computer check of L5 ([[S34160]], proved by hand earlier in round 52), the finite input to $P_0(4,5)=P_0(4,6)=6$ ([[S34161]]) and $P_0(4,b)\ge\lceil b/2\rceil+3$ ([[S34280]]). Method: identify $O_4$ with $\mathbb F_2^3$ by $y=(x_1,x_2,x_3)$, so the stabilizer states supported in $O_4$ are the $1080$ three-qubit stabilizer rays and $W_4\mapsto g=\delta_{000}+\delta_{100}+\delta_{010}+\delta_{001}$. With $\pi(v)=v-v(000)g$ (kernel $\mathbb Cg$), $V=\pi^{-1}(\pi V)$; five states of $V$ with independent triples have images spanning the plane $\pi V$, so it suffices to scan the planes spanned by two of the $1065$ distinct $\pi$-lines. All ranks are exact (fraction-free elimination over $\mathbb Z[i]$). The hand parts (a), (b) of [[S33866]] that turn L5 into the product bounds were not recomputed. Run time $38$ s.

## Evidence

`attacks/round52-first-rungs/numerics/NV-verification.md`, Section 1.5; script `numerics/nv_l5.py`; log `numerics/logs/nv_l5.log`.

## History

- 2026-11-22 created in round 52 by numerics task NV.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S35150 (referee).
