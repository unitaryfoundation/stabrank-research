---
id: S45940
aliases: [S45940]
kind: theorem
title: Barrier - for m >= 3 and ceil(2 log2 k) <= m/2 there are k distinct single-class CSS states on m qubits, all within distance ceil(2 log2 k) of one Lagrangian, with no Pauli fixing (m+2)/log2 k of them; the heavy-vector count of S45860 is sharp up to a constant factor, and the eigenstate count of a Pauli split cannot be a fraction of every list
status: refereed
priority: normal
date: 2026-12-04
round: attacks/auto-S44101-heavy-split-barrier
uses: [S0001, S44620, S45860]
assumes: []
concludes: []
related: [S44101, S45860, S45420, S45180, S45301, S45700, S44060]
proofs: [attacks/auto-S44101-heavy-split-barrier/README.md#01-barrier]
referees: [attacks/auto-S44101-heavy-split-barrier/referees.md#02-referee-s45940]
superseded_by:
lean:
tags: [conditioning, gram, superspace, stabilizer-geometry, barrier]
statement_sha: 4312da41474677d8
---

## Statement

Let $m\ge3$ and $k\ge2$ be integers with $t=\lceil2\log_2k\rceil\le m/2$. There are $k$ distinct unit stabilizer states $y_1,\dots,y_k$ on $m$ qubits such that:
1. every Pauli $P\ne\pm I$ has fewer than $(m+2)/\log_2k$ of the $y_i$ as eigenstates;
2. $D(L_{y_i},L_{y_j})\le2t$ for all $i,j$, where $D(\Lambda,\Lambda')=m-\dim(\Lambda\cap\Lambda')$; hence for every threshold $T>2t$, in particular $T=10\log_2(2k)+12$, the merge of their Lagrangians as in [[S45860]] ends with one class;
3. $D(L_{y_i},\langle Z_1,\dots,Z_m\rangle)=t$ for every $i$.

## Description

**Proof** (`attacks/auto-S44101-heavy-split-barrier/README.md#01-barrier`). Take $y_i=|U_i\rangle$, the uniform superposition over a random $t$-dimensional subspace $U_i\le\mathbb F_2^m$, with Lagrangian $Z(U_i^\perp)\oplus X(U_i)$.
- A Pauli $Z(a)X(b)$ fixes $y_i$ only if $b\in U_i$ (when $b\ne0$) or $U_i\subseteq a^\perp$ (when $b=0$). Each has probability at most $2^{-t}\le k^{-2}$.
- A union bound over the fewer than $2^{m+1}$ values of $b$ or $a$, at $h=\lceil(m+2)/\log_2k\rceil$, gives item 1 with probability above $\frac12$, and the $U_i$ are distinct with probability above $\frac12$.
- Items 2 and 3 hold for every choice, because the pairing rank of two Lagrangians is their distance and does not grow when either space shrinks.

**What it says.**
- Lemma 3 of [[S45860]] certifies more than $m/(2T)$ eigenstates, $T=10\log_2(2k)+12$, in every single-class list without a common vector. This is sharp up to a constant factor: the ratio $2T(m+2)/(m\log_2k)$ is at most $96$ for $m\ge4$, $k\ge2$ (the referee's computation). These lists have no common vector once $k\ge(m+2)/\log_2k$.
- For $k\ge m^{1+\epsilon}$ no Pauli fixes a fraction $1/\mathrm{polylog}(k)$ of the list. The counting of [[S45860]] uses only the eigenstates of the splitting Pauli, so it cannot be pushed to HF_qp ([[S44101]]) by better choice of Paulis alone. (Children can also shrink when distinct non-eigenstates project to one ray. That needs $D(L_i,L_j)\le2$, which these lists avoid for $k\ge3$ with high probability, but item 1 does not assert it.)

**What it does not say.** It is not a counterexample to HF_qp. By item 3 each $y_i$ is supported on $2^t\le2k^2$ computational basis states, so the computational basis vectors in the union of supports form an orthonormal frame of at most $2k^3$ states (thickening, [[S45420]]). The open step is a dichotomy: a single-class list with no fractional heavy split must lie near a smaller family of Lagrangians.

## Evidence

Proof file above.

## History

- 2026-12-04 proved by agent E (claim S44101, run 76).
- 2026-12-04 refereed: fresh-context referee, verdict Correct, no required fixes (`02-referee-S45940.md`). Optional wording fixes 1 and 2 applied to the title and Description; the Statement is unchanged.
