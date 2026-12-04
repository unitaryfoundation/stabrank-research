---
id: S46180
aliases: [S46180]
kind: theorem
title: Stabilizer lists whose Lagrangians lie on one geodesic chain have orthonormal stabilizer frames of size at most k + sum over overlapping pairs of D, and frames of at most 17 k^4 states with Gram eigenvalues in [1 - 17/256, 1 + 17/256] uniformly in n (HF with A = 17, C = 4 for this class), via Walsh phase-plane tiles; such lists need not be their own frames
status: refereed
priority: normal
date: 2026-12-04
round: attacks/auto-S43742-walsh-tiles
uses: [S0001, S44620, S45220]
assumes: []
concludes: []
related: [S43742, S44101, S45700, S44100, S45180, S44860]
proofs: [attacks/auto-S43742-walsh-tiles/README.md#01-tiles]
referees: [attacks/auto-S43742-walsh-tiles/referees.md#02-referee-s46180]
superseded_by:
lean:
tags: [conditioning, gram, superspace, stabilizer-geometry]
statement_sha: b29236038b1e8dab
---

## Statement

For a unit stabilizer state $s$ on $n$ qubits let $L_s$ be its stabilizer group modulo phases, and $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$ ([[S44620]]). A list $s_1,\dots,s_k$ is *on one geodesic* if the distinct Lagrangians among the $L_{s_i}$ can be ordered as $\Lambda_1,\dots,\Lambda_L$ with $D(\Lambda_1,\Lambda_L)=\sum_{j<L}D(\Lambda_j,\Lambda_{j+1})$, as in [[S45220]]. Let $s_1,\dots,s_k$ be on one geodesic.

1. There is a list $U$ of pairwise orthogonal unit stabilizer states on $n$ qubits with $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$ and
$$|U|\le k+\sum_{\{i,j\}:\ s_i\not\propto s_j,\ \langle s_i,s_j\rangle\ne0}D(L_{s_i},L_{s_j})\le k+\binom k2n.$$
2. There is a list $U$ of unit stabilizer states on $n$ qubits with $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$, $|U|\le k^3(8\log_2(2k)+9)\le17k^4$, and every eigenvalue of its Gram matrix in $[1-\frac{17}{256},1+\frac{17}{256}]$, for all $n$.
3. For $m\ge1$, the list $\psi_0=|0^m\rangle$, $\psi_i=|{+}^i\rangle|1\rangle|0^{m-i-1}\rangle$ ($1\le i<m$), $\psi_m=|{+}^m\rangle$ is on one geodesic, with $D(L_{\psi_i},L_{\psi_j})=|i-j|$. Its Gram matrix has smallest eigenvalue $1-\sqrt{1-2^{-m}}<2^{-m}$.

## Description

**Proof** (`attacks/auto-S43742-walsh-tiles/README.md#01-tiles`).
- *Staircases.* By [[S45220]], after a Clifford unitary the list consists of products whose $X$-qubits form an initial segment $1..\ell_i$, and $D=|\ell_i-\ell_j|$.
- *Tiles.* Send $|c\rangle\mapsto\{x_q=c\}$ and $H|c\rangle\mapsto\{\xi_q=c\}$ in $\mathbb F_2^2$, qubit by qubit. Then $|\langle p,p'\rangle|^2=|T(p)\cap T(p')|/2^n$ for all products of $|0\rangle,|1\rangle,|\pm\rangle$: these are Walsh wave packets. Disjoint tiles are orthonormal, and a tile inside their union lies in their span (Parseval).
- *Covers.* Split qubit $n$ in $Z$ while the top level is empty, otherwise qubit $1$ in $X$. The potential $\Phi=|S|+\sum_{\text{meeting pairs}}|\Delta\ell|$ does not increase, because each doubled level-$0$ tile meets every top-level tile.
- *Uniformity.* Cut the levels at gaps of at least $g=\lceil8\log_2(2k)\rceil+8$ and cover each group. Cover tiles stay within their group's level range, so cross-group overlaps are at most $2^{-g/2}$.

NORM-BASED (items 2, 3).

**What it covers.**
- HF ([[S43742]]) with $A=17$, $C=4$ for every list on one geodesic. [[S45220]] had quasi-polynomial frames for this class.
- An orthonormal frame, with Gram matrix exactly $I$, of size polynomial in $k$ and $n$.
- Pauli-corrected geodesic chains, which by item 3 are far from being their own frames. This is unlike coherent rotation walks and trees (the pending S46060 and S46140, pull requests 182 and 184).

**What it does not cover.**
- Product lists of $|0\rangle,|1\rangle,|\pm\rangle$ whose $X$-sets are not nested. The tile model and Parseval still apply to them, but split-tree covers can exceed $\Phi$.
- Families on no single geodesic.
- General lists.

## Evidence

Proof file above. Numerically, for $h\le7$, $k\le7$ and 1960 random staircase sets, the construction gave an orthonormal list that contains every tile's state, with size at most $\Phi$ and levels in range.

## History

- 2026-12-04 proved by agent E (claim S43742, run 80); awaiting a referee.
- 2026-12-04 refereed Correct with minor fixes by a fresh-context referee (`attacks/auto-S43742-walsh-tiles/referees.md#02-referee-s46180`). Five presentational fixes were applied to the proof file; no statement or constant changed.
