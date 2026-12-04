---
id: S46220
aliases: [S46220]
kind: theorem
title: Barrier - orthonormal single-qubit split frames (the recursion of S43860 for b=1) of the code list S_C of an affine code of dimension r and distance delta have at least binomial(r+delta-1, r) states; so k product states can need (n/(4 log2 k))^(log2 k) of them, and cohesive lists need 2^((2/9) log2^2 k - o(log^2 k)), making the exponent 2 of S44100 optimal for split frames with gluing
status: refereed
priority: normal
date: 2026-12-04
round: attacks/auto-S43742-laminar-tiles
uses: [S0001, S43860, S45300, S45701, S44380]
assumes: []
concludes: []
related: [S43742, S44100, S44101, S45700, S45860, S45940, S45220]
proofs: [attacks/auto-S43742-laminar-tiles/README.md#03-split-barrier]
referees: [attacks/auto-S43742-laminar-tiles/referees.md#04-referee-s46220]
superseded_by:
lean:
tags: [conditioning, superspace, stabilizer-geometry, barrier]
statement_sha: f86e5b1aacb82208
---

## Statement

For a finite set $S$ of rays of product stabilizer states on $m$ qubits, a single-qubit split tree is a finite rooted tree whose root carries $S$. A node whose rays are pairwise orthogonal may be a leaf. An internal node with set $L$ chooses a qubit $q$ and $P\in\{X,Y,Z\}$ with eigenstates $|e_\pm\rangle$, and its child $c\in\{+,-\}$ carries the rays of the nonzero vectors $(\langle e_c|_q\otimes I)s$, $s\in L$, on the other qubits. Its frame consists of the states $|e\rangle\otimes s$, with $s$ a ray of a leaf and $|e\rangle$ the product of the eigenstates chosen on the path to that leaf; it is an orthonormal family whose span contains $S$. Let $F(S)$ be the least size of such a frame. For $w\in\mathbb F_2^m$ let $\psi_w=\bigotimes_q\psi_{w,q}$, with $\psi_{w,q}=|{+}\rangle$ if $w_q=1$ and $|0\rangle$ otherwise, and for $C\subseteq\mathbb F_2^m$ let $S_C=\{\psi_w:w\in C\}$.

1. $F(T)\le F(S)$ whenever $T\subseteq S$.
2. If $C$ is an affine subspace of dimension $r\ge0$ and $1\le\delta\le$ the least distance between distinct words of $C$ (any $\delta\ge1$ if $r=0$), then $F(S_C)\ge\binom{r+\delta-1}r$.
3. For $k=2^r\ge2$ and every $n\ge2k$, there are $k$ distinct states $\psi_w$ on $n$ qubits with $F\ge(n/(4\log_2k))^{\log_2k}$.
4. For every $r\ge1$ there is a list of $k^+\le8^r$ distinct states $\psi_w$ on $m<4^r$ qubits that is $\tau$-cohesive in the sense of [[S45300]] for every $\tau\ge2$, with $F\ge(4^r/(2r))^r$. In particular $\log_2F\ge\frac29\log_2^2k^+-\log_2k^+\log_2(2\log_2k^+)$.

## Description

Barrier for a method of HF ([[S43742]]), not for HF itself.
- Item 2 matches the upper bound $\sum_{i\le d_1(k)}\binom ni$ of [[S43860]] at $b=1$: worst-case orthonormal single-qubit split frames have size $n^{\Theta(\log k)}$.
- With $b=1$, [[S45701]] turns frames of size $(2nk)^C$ on all lists of $k$ states on at most $(k-1)M\log_2(2k)$ qubits into HF. By [[S45300]] (each class of the merge is cohesive), only cohesive lists need framing. The lists of item 4 are $\tau$-cohesive for every $\tau\ge2$, lie on $m\le k^+-1$ qubits, and need $2^{\Omega(\log^2k^+)}$ split-frame states. So split frames with gluing cannot give HF, and the exponent $2$ of [[S44100]] is optimal for them. On these lists the construction of [[S44100]] is itself one split frame (one cluster, all coordinates active), so item 4 bounds it directly.
- Every list here uses only the letters $|0\rangle,|{+}\rangle$, so it is its own frame with Gram floor $k^{-2}$ ([[S44380]]).

Proof (`attacks/auto-S43742-laminar-tiles/README.md#03-split-barrier`):
- Splitting $S_C$ at qubit $q$ gives $S_{C\setminus q}$ together with $S_{C_b\setminus q}$, where $C_b=\{w\in C:w_q=b\}$ and $b$ depends on $P$; $P=Y$ gives $S_{C\setminus q}$ twice. All overlaps are positive, so no node with two or more rays is a leaf.
- For a nonconstant coordinate, puncturing keeps dimension $r$ at distance at least $\delta-1$, and $C_b$ has dimension $r-1$ at distance at least $\delta$. So Pascal's rule gives item 2 by induction on $m$.
- Item 3 uses the simplex code repeated $t$ times, padded with zero coordinates. Item 4 adds all prefixes of the codewords, so that consecutive Lagrangians are at distance $1$; pairing ranks of subspaces are bounded by those of the Lagrangians, which equal the distances.

Not covered: disjoint tile covers that do not come from split trees, splits by Paulis on two or more qubits (the heavy splits of [[S45860]], and splits made after a non-product Clifford), and non-orthonormal frames.

NORM-BASED: no (combinatorial).

## Evidence

Exact optimal Z/X split trees for repeated simplex codes ($r\le3$, $m\le14$) all lie above the bound of item 2.

## History

- 2026-12-04 proved by agent E (claim S43742, run 82).
- 2026-12-04 refereed: fresh-context referee, verdict Correct with minor fixes (`04-referee-S46220.md`). Both required fixes were applied to the Description and the proof file: the [[S45701]] citation now covers all lists, with cohesion from [[S45300]], and $k^+\ge m+1$ is proved. The Statement is unchanged.
