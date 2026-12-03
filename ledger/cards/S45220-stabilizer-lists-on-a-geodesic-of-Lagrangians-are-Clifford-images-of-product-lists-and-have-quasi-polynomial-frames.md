---
id: S45220
aliases: [S45220]
kind: theorem
title: Stabilizer lists whose Lagrangians lie on one geodesic of the Lagrangian distance (more generally in one interval, with subspaces having a common adapted basis) are Clifford images of product lists, so they have frames of 2^(O(log^2 k)) stabilizer states with Gram eigenvalues in (1/2, 3/2), uniformly in n
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S44101-lagrangian-chains
uses: [S0001, S44620, S44100]
assumes: []
concludes: []
related: [S44101, S43742, S44860]
proofs: [attacks/auto-S44101-lagrangian-chains/README.md#01-geodesic]
referees: [attacks/auto-S44101-lagrangian-chains/referees.md#01-referee-s45220]
superseded_by:
lean:
tags: [conditioning, gram, superspace, stabilizer-geometry, block-product, NORM-BASED]
statement_sha: bdc1ed30fdaa7187
---

## Statement

For a unit stabilizer state $\phi$ on $n$ qubits let $L_\phi\subset\mathbb F_2^{2n}$ be its stabilizer group modulo phases ([[S44620]]), and for Lagrangians put $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$. Call Lagrangians $\Lambda_1,\dots,\Lambda_L$ a geodesic chain if $D(\Lambda_1,\Lambda_L)=\sum_{i<L}D(\Lambda_i,\Lambda_{i+1})$.

1. $D$ is a metric. For Lagrangians $\Lambda_0,\Lambda_\infty$ at distance $m$ there is a Clifford unitary $C$ whose symplectic action sends $\Lambda_0$ to $\langle Z_1,\dots,Z_n\rangle$ and $\Lambda_\infty$ to $\langle X_1,\dots,X_m,Z_{m+1},\dots,Z_n\rangle$. It sends the set of Lagrangians $\Lambda$ with $D(\Lambda_0,\Lambda)+D(\Lambda,\Lambda_\infty)=m$ bijectively onto $\{\langle Z_{m+1},\dots,Z_n\rangle+Z(W)+X(W^\perp):W\le\mathbb F_2^m\}$, where $Z(W)$, $X(W^\perp)$ act on the first $m$ qubits and $W^\perp$ is the dot-product complement.
2. Let $s_1,\dots,s_k$ be unit stabilizer states on $n$ qubits such that the distinct Lagrangians among the $L_{s_i}$ can be ordered as a geodesic chain, or, more generally, lie in such a set for some $\Lambda_0,\Lambda_\infty$ with subspaces $W_j$ (as in 1) that have a common adapted basis of $\mathbb F_2^m$. Then some Clifford unitary maps every $s_i$, up to phase, to a product of $|0\rangle,|1\rangle,|{+}\rangle,|{-}\rangle$.
3. Consequently there is a set $U$ of unit stabilizer states with $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$, every eigenvalue of the Gram matrix of $U$ in $(\frac12,\frac32)$, and $\log_2|U|\le24\log_2(2k)\log_2(6k\log_2(2k))$, independent of $n$.

## Description

**Proof** (`attacks/auto-S44101-lagrangian-chains/README.md#01-geodesic`).
- A Lagrangian between $\Lambda_0$ and $\Lambda_\infty$ contains $J=\Lambda_0\cap\Lambda_\infty$ and splits as $(\Lambda\cap\Lambda_0)+(\Lambda\cap\Lambda_\infty)$ (Lemma 1).
- A symplectic basis adapted to the pair gives the coordinates (Lemma 2).
- An adapted basis of the $W_j$ is moved to coordinate vectors by a CNOT circuit, which turns every $\Lambda_{W_j}$ into a product Lagrangian (Lemma 3).
- For a geodesic chain the $W_j$ are nested (Lemma 4).
- Item 3 is [[S44100]] with $b=1$, pulled back by the Clifford.

NORM-BASED.

**What it says.** For HF_qp ([[S44101]]): its conclusion, with exponent $a=2$, on every list whose Lagrangians lie on one geodesic, of any length.
- The merge methods of [[S44860]] pay a code codimension that grows with the number of merged Lagrangians. Chains of pairwise close Lagrangians force that cost, and for geodesic chains this card removes it.
- Every list covered is a product list in disguise. The content over [[S44100]] is the geometry: intervals are subspace lattices, geodesic chains are flags, and adapted bases are realised by Clifford unitaries. So the class includes lists that are not product in the given coordinates, such as chains through Bell-type Lagrangians.

**What it does not say.**
- Families in one interval whose subspaces have no common adapted basis are not covered: three lines of $\mathbb F_2^2$ give $\langle Z_1,X_2\rangle$, $\langle Z_2,X_1\rangle$, $\langle Z_1Z_2,X_1X_2\rangle$.
- Families that fit in no interval, such as non-geodesic paths, are not covered either.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent E (claim S44101, run 48); awaiting a referee.
- 2026-12-03 fresh-context referee `01-referee-S45220`: Correct with minor fixes. It re-derived the metric, Lemmas 1 to 4 and the Theorem, quoted [[S44100]] at $b=1$ exactly, and checked the five-member interval at $n=2$ and a length-3 chain on 3 qubits through a Bell factor. Required fixes applied: Lemma 3 now names the circuit $|x\rangle\mapsto|g^{-T}x\rangle$; the block-$X$ remark no longer calls those Lagrangians a geodesic chain (they are not, from three blocks on, and are product already). Optional fix 4 applied (the content over S44100 is the geometry). Status refereed.
