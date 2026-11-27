---
id: S40022
aliases: [S40022]
kind: theorem
title: Warning barrier - products of degree-2 indicator factors cost at least 2^(N/2)/sqrt(N+1) for the radius-1 ball, an exponential loss against Q
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S0004, S4532, S40021]
assumes: []
concludes: []
related: [S4481, S4520, S39601, S39600]
proofs: [attacks/round61-gain/04-constructions.md]
referees: [attacks/round61-gain/08-referee-04.md]
superseded_by:
tags: [full-support, W-state, gain, barrier, quadric, chevalley-warning, round61]
lean:
statement_sha: 26c97453a542010f
---

## Statement

Let $p_1,\dots,p_K\in\mathbb F_2[x_1,\dots,x_N]$ have degree $\le2$, with common zero set $Z$.
1. If $Z=\{x:|x|\le1\}$, then $2K\ge N$ for $N$ even and $2K\ge N-\log_2(N+1)$ for all $N$.
2. If $N=m$ and $Z=\{e_1,\dots,e_m\}$, then $2K\ge m$ for $m$ odd and $2K\ge m-\log_2m$ for all $m$.
3. Consequently the decomposition $\mathbf 1_Z=2^{-K}\sum_{S\subseteq[K]}(-1)^{\sum_{k\in S}p_k}$ of the ball has $2^K\ge2^{N/2}/\sqrt{N+1}$ terms. This exceeds $Q(N-1)$ by a factor at least $2^{(\frac12-\frac{\log_27}6)N-O(\log N)}\ge2^{0.032N-O(\log N)}$, where $Q(n)=\mathrm{fs}(|0^n\rangle)$.

## Description

Proof: Chevalley–Warning and Warning's second theorem over $\mathbb F_2$. If $\sum\deg p_k\le2K<N$, then $|Z|$ is even, and $|Z|\ge2^{N-2K}$ when $Z\ne\varnothing$. Put $|Z|=N+1$, resp. $m$. For (3) use $Q(N-1)\le7^{\lceil(N-1)/6\rceil}$ ([[S4532]] and monotonicity).

Scope.
- The class is the "symmetric start plus mod-4 kill" construction: $\frac12(1+(-1)^{e_2})$ selects weights $\equiv0,1\pmod4$, and further quadric indicators kill the weights $4,5,8,9,\dots$
- [[S40021]] shows this class is optimal for $N\le5$, where $Q$ is on the tower, and stops being so at $N=6$.
- Linear factors are included (degree 1, cost 2). A $\mathbb Z_4$ factor $[a\equiv0\pmod4]$ costs 4 for degree $\le3$ and is covered as well.
- It bounds this construction, not $\mathrm{fs}(B_N)$: phases spanning $\mathbf 1_Z$ need not come from a product.

Meaning. Every construction of this type realises at best the tower rate $2^{N/2}$. It loses exponentially against the best known point decompositions, and still more against $Q$ if $Q$ is polynomial. So a refutation of GAIN cannot come from intersecting quadrics. This is the low-degree analogue of the symmetric obstruction (symmetric phases see only $|x|\bmod4$).

## Evidence

`attacks/round61-gain/04-constructions.md` §1.3.

## History

- 2026-11-23 created in round 61 by line 04.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/08-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
