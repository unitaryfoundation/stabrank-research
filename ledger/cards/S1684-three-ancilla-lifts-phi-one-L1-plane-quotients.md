---
id: S1684
aliases: [S1684]
kind: computation
title: three ancillas, phi = 1, L = 1 - plane quotients of a lift are two-ancilla lifts with entries 0,1,2; only 8 deep vectors with edge bound M survive that test on chain 1, and none has a three-ancilla 0/1 lift in V
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0662, S1320, S1541, S1545, S1680, S1681]
assumes: []
concludes: []
related: [S1546, S1682, S1683]
proofs: [attacks/round30-structure/04-mixed-lifts.md, scripts/r30_04_fast2.py, scripts/r30_04_k3c.py]
referees: [attacks/round30-structure/19-referee-04.md]
superseded_by:
tags: [computation, chain, lift, contraction, 0/1-target, round30]
statement_sha: 1b6ee0d51f23b8b7
---

## Statement

(1) (Proved) If $\tilde t$ is a $0/1$ lift in $V$ ([[S1680]]) through $\varphi=\mathbf 1$ on $k$ ancillas and $U\le\mathbb F_2^k$ has dimension $j$, then $\tilde t_U(x,w)=\sum_{y\in w}\tilde t(x,y)$ ($w$ a coset of $U^\perp$) is a lift in $V$ of the same $c$ through $\mathbf 1$ on $j$ ancillas with entries in $\{0,\dots,2^{k-j}\}$, whose Walsh slices are the $b_u$, $u\in U$. (2) (Computed) For the $L=1$ chain span of `r29_03_halving.build(4, 1, Random(1), rand)` trial $1$: among the $76592$ vectors $c\in V\cap\{0,\dots,8\}^{\rm atoms}$ with $e^{\min}(V,c)\ge3$ and edge-DP bound $\ge6$, exactly $8$ admit a two-ancilla lift in $V$ through $\mathbf 1$ with entries in $\{0,1,2\}$ (all with bound $6$, values in $\{0,2,3,4\}$), and none of the $8$ admits a three-ancilla $0/1$ lift in $V$ through $\mathbf 1$. So no three-ancilla $0/1$ lift in $V$ through $\mathbf 1$ of a deep vector with bound $\ge M$ exists on this chain. For trial $2$ none of the $14280$ such vectors has even the plane lift, so the same conclusion holds there.

## Description

The first test of whether the two-ancilla exclusion [[S1681]] scales in the number of ancillas. (1) is a contraction over $U^\perp$ ([[S1320]]): the number of terms is kept and each lifted term still contracts to $\sigma_lr_l\ne0$. Its use: a $k$-ancilla $0/1$ lift needs, on every plane of $z$-space, a two-ancilla lift with entries in $\{0,\dots,2^{k-2}\}$, a much smaller search. At $k=3$ this plane test no longer excludes everything (unlike $k=2$, where the Walsh slices must vanish or be $\pm1$ at the points with $c\in\{3,4\}$): $8$ deep vectors with bound $6$ have valid plane lifts ($6144$ ordered plane triples each). The exact assembly of $7$ slices with every plane valid, $0/1$ columns and $8$-slice stabilizer tests then finds nothing; on deep $0/1$ vectors (which have the trivial lift $c\otimes\delta_0$) the same assembly finds lifts, as it must. Scope: lifts in $V$, $\varphi=\mathbf 1$ only, the two chains of [[S1681]]; complex functionals and $k\ge4$ not tested; the margin shrinks with $k$ (survivors appear at $k=3$), so no extrapolation to all $k$ is claimed.

## Evidence

- Referee re-run (route 19): `scripts/r30_19_lift.py 1 0,0,0,0 2 3 6`, `... 2 0,0,0,0 2 3 6`, `scripts/r30_19_k3.py`, logs `attacks/round30-structure/logs/r30_19_plane1.log`, `r30_19_plane2.log`, `r30_19_k3.log`.
- `attacks/round30-structure/04-mixed-lifts.md` Section 5 (Lemma 5.1 and the runs); `scripts/r30_04_fast2.py 4 1 1 1 phi:0,0,0,0 3 6 0 1 2` (plane test, 200 s), `scripts/r30_04_k3c.py` (assembly), log summary `attacks/round30-structure/logs/r30_04_k3c.log`.

## History

- 2026-10-10 created in round 30 by route 04.
- 2026-10-10 refereed Correct by round 30 route 19 (`attacks/round30-structure/19-referee-04.md` Sections 6, 7): (1) re-derived; (2) reproduced by independent code (`scripts/r30_19_lift.py` with entries $\{0,1,2\}$: $76592$ and $14280$ selected vectors, $1268+208$ and $180+8$ with nonempty per-$z$ sets, exactly the $8$ plane-lift vectors on trial $1$ and none on trial $2$; `scripts/r30_19_k3.py`: $6144$ valid ordered plane triples and no three-ancilla lift in V for each of the $8$, while deep $0/1$ vectors get lifts). `uses` + S1541. Statement unchanged. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
