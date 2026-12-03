---
id: S45300
aliases: [S45300]
kind: theorem
title: Stabilizer frames glue additively over classes of Lagrangians whose common codes are pairwise far in pairing rank (threshold log2(64k^5)), with each class framed on its logical qubits; so frames for cohesive lists give frames for all lists, and far unions of geodesic chains have quasi-polynomial frames, uniformly in n
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S44101-far-gluing
uses: [S0001, S44620, S45180, S45220]
assumes: []
concludes: []
related: [S44101, S45301, S45302, S44860, S44100, S43742]
proofs: [attacks/auto-S44101-far-gluing/README.md#01-gluing]
referees: [attacks/auto-S44101-far-gluing/referees.md#01-referee-s45300]
superseded_by:
lean:
tags: [conditioning, gram, superspace, stabilizer-geometry, NORM-BASED]
statement_sha: 1979735cf9645e0e
---

## Statement

For a unit stabilizer state $\phi$ let $L_\phi$ be its stabilizer group modulo phases, a Lagrangian of $\mathbb F_2^{2n}$ ([[S44620]]). For isotropic $K_1,K_2$ let $a(K_1,K_2)$ be the rank of the symplectic pairing $K_1\times K_2\to\mathbb F_2$. For a list $X$ of unit stabilizer states let $\mathcal L(X)$ be the set of distinct $L_s$, $s\in X$, and for $\emptyset\ne P\subseteq\mathcal L(X)$ put $K_P=\bigcap_{\Lambda\in P}\Lambda$. A partition $\mathcal P$ of $\mathcal L(X)$ is $\tau$-far if $a(K_P,K_{P'})\ge\tau$ for all distinct $P,P'\in\mathcal P$, and $X$ is $\tau$-cohesive if its only $\tau$-far partition has one class. A frame for $X$ is a finite list $U$ of unit stabilizer states with $\mathrm{span}\,X\subseteq\mathrm{span}\,U$; its window is an interval containing every eigenvalue of the Gram matrix of $U$. Put $\tau_k=\log_2(64k^5)$.

1. Let $k,F\ge1$. If every $\tau_k$-cohesive list of at most $k$ unit stabilizer states, on any number of qubits, has a frame of at most $F$ states with window $[\frac12,\frac32]$, then every list $X$ of at most $k$ unit stabilizer states, on any number of qubits, has a frame of at most $|X|F$ states with window $[\frac14,2]$.
2. If $|X|\le k$ and $\mathcal L(X)$ has a $\tau_k$-far partition each of whose classes can be ordered as a geodesic chain $\Lambda_1,\dots,\Lambda_r$, that is $D(\Lambda_1,\Lambda_r)=\sum_{i<r}D(\Lambda_i,\Lambda_{i+1})$ with $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$, then $X$ has a frame of at most $k\cdot2^{24\log_2(2k)\log_2(6k\log_2(2k))}$ unit stabilizer states with window $[\frac5{16},\frac{27}{16}]$.

## Description

**Proof** (`attacks/auto-S44101-far-gluing/README.md#01-gluing`).
- A far partition with the most classes has cohesive classes, because $a$ can only grow when one of the codes grows (Lemma 1).
- A $K$-sector is a stabilizer code; a Clifford identifies it with $c=\mathrm{codim}\,K$ logical qubits, preserving the distances and pairing ranks of Lagrangians containing $K$ (Lemma 2).
- Gluing (Lemma 3): with each class framed inside its sector sum, the cross Gram blocks are bounded by Lemma B of [[S45180]], $\|\Pi_{V_P}\Pi_{V_{P'}}\|^2\le s_Ps_{P'}2^{-a}$, and at threshold $\tau_k$ every block row sum is at most $\beta/(8k)$.
- Each class is framed sector by sector on its logical qubits (Lemma 4), so sizes add and no factor $2^{\mathrm{codim}}$ is paid. Item 1 is an induction on the number of Lagrangians; item 2 is one gluing step with [[S45220]] in each sector.

NORM-BASED.

**What it says.** For HF_qp ([[S44101]]), only cohesive lists matter (reduction [[S45302]] to [[S45301]]). A list whose close-pair graph, with edges $D<\tau_k$, is connected is cohesive. Far unions of geodesic chains of any lengths get quasi-polynomial frames, where [[S45180]] pays $k^{\Theta(k)}$ for long chains.

**What it does not say.**
- Nothing new on cohesive lists themselves.
- Classes of pairwise far Lagrangians need not be far as classes, since $K_P$ can be small.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent E (claim S44101, run 50); awaiting a referee.
- 2026-12-03 fresh-context referee `01-referee-S45300`: Correct with minor fixes. It re-derived Lemmas 1 to 4, the row-sum bound at $\tau_k$, the induction and both windows, and checked the hypothesis of [[S45220]](3) and the example. Required fix applied: classes with $\mathrm{codim}\,K_P=0$ (one Lagrangian) are framed directly by their orthonormal rays (window $[1,1]$), so no list on $0$ qubits is formed. Optional fixes applied in part (role of Lemma 1(b), nonzero states in the reduction). Status refereed.
