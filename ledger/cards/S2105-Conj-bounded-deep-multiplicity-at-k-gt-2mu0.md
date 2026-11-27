---
id: S2105
aliases: [S2105]
kind: conjecture
title: Conj - sharpened bounded deep multiplicity - at some layer k > 2 mu_0 an optimal decomposition has at most mu_0 deep pieces off L/2 points
status: stated
priority: parked
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0004, S0041, S4240]
related: [S1926, S1927, S1922, S1924, S1925, S2104, S2106, S0622, S0045, S2149, S2260, S2263]
proofs: []
referees: [attacks/round30-structure/30-referee22-acell-pipeline.md]
superseded_by:
tags: [conjecture, Dicke, multiplicity, cells, structure, round30]
statement_sha: a88b61b94b10d750
---

## Statement

There are integers $\mu_0\ge1$ and $k\ge\max(3,2\mu_0+1)$ such that for all large $n$ the layer indicator $\mathbf 1_{\Lambda_k}$ on $n$ qubits has a decomposition $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ with $M=\chi(D^n_k)$ (so the pieces are independent and $b_l\in\mathbb Q(i)$) in which all but at most $\frac12\big(\frac{n-k+1}{k(\log_2n+(\bar e(\mu_0)+5)/2)}\big)^k$ points $x\in\mathbb F_2^n$ satisfy $\#\{l:x\in A_l,\ v_\varpi(b_l)<0\}\le\mu_0$, where $\bar e(\mu_0)$ is as in [[S2102]].

## Description

The sharpened form of [[S1926]] enabled by the $n$-free truncated cell closure [[S2102]] and [[S2104]]: because cell closure avoids the $(4\lfloor n/2\rfloor+5)^{\mu_0}$ ladder factor of [[S1722]]/[[S1922]], the layer threshold needed to imply the super-quadratic goal [[S0622]] and [[S0023]] drops from $k\ge3\mu_0+1$ to $k\ge2\mu_0+1$ ([[S2106]]). In particular, for $\mu_0=2$ (satisfied off the origin by all complete optimal lists at $n\le8$ and by Steiner packings [[S1925]]) the required layer drops from $k=7$ to the classical target layer $k=5$ ([[S0045]]); for $\mu_0=3$ (the multiplicity of sign-chain gadgets [[S0562]]) it drops from $k=10$ to $k=7$; for $\mu_0=4$ (satisfied by all known witnesses at $n\le10$, [[S1924]]) it drops from $k=13$ to $k=9$. In all known constructions and packings the exceptional set has size $\sum_{j<k}\binom nj=O_k(n^{k-1})$, far below the allowed $\frac12\big(\frac{n-k+1}{k(\log_2n+(\bar e(\mu_0)+5)/2)}\big)^k$.

## Evidence

`attacks/round30-structure/22-cell-closure.md` Section 4.2 (Conjecture 4.3).

## History

- 2026-10-14 created in round 30 by route 22.
- 2026-10-14 checked by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): well-posed conjecture. Stays stated.
- 2026-10-31 Reads only the numbers $\bar e$, which S4240 keeps verbatim; sealed link to S2102 is a label; attacks/round36-referee/Y8-report.md.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
