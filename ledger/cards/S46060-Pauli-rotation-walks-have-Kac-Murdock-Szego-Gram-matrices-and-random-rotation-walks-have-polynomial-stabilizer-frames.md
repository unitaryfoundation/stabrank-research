---
id: S46060
aliases: [S46060]
kind: theorem
title: Pauli-rotation walks psi_(t+1) = (I - i P_t) psi_t / sqrt 2 have Gram entries exactly 2^(-(j-i)/2) on geodesic segments, so locally geodesic walks with separated far pairs have Gram eigenvalues near [3 - 2 sqrt 2, 3 + 2 sqrt 2], and random rotation walks of any length satisfy HF with frames of at most 2^25 (k+1)^2 states and Gram floor 1/10
status: refereed
priority: normal
date: 2026-12-04
round: attacks/auto-S44101-rotation-walks
uses: [S0001, S44620]
assumes: []
concludes: []
related: [S44101, S45301, S43742, S45300, S45220, S45860, S45700]
proofs: [attacks/auto-S44101-rotation-walks/README.md#01-walks]
referees: [attacks/auto-S44101-rotation-walks/referees.md#02-referee-s46060]
superseded_by:
lean:
tags: [conditioning, gram, superspace, stabilizer-geometry]
statement_sha: 879d8dce86382584
---

## Statement

For $a,b\in\mathbb F_2^n$ let $W(a,b)=i^{a\cdot b}Z(a)X(b)$, with $a\cdot b\in\mathbb Z$ the number of common ones. A signed Pauli is $P=\pm W(p)$, with vector $p\in\mathbb F_2^{2n}$; put $R_P=(I-iP)/\sqrt2$. A rotation walk is a list $\psi_0,\dots,\psi_k$ with $\psi_0$ a unit stabilizer state and $\psi_{t+1}=R_{P_t}\psi_t$ for signed Paulis $P_t$. Let $L_t$ be the stabilizer group of $\psi_t$ modulo phases ([[S44620]]), $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$, and $G_{ij}=\langle\psi_i,\psi_j\rangle$.

1. For $i\le j$, $D(L_i,L_j)\le j-i$, with equality iff no nonempty $S\subseteq\{i,\dots,j-1\}$ has $\sum_{s\in S}p_s\in L_i$. In that case $\langle\psi_i,\psi_j\rangle=2^{-(j-i)/2}$.
2. Let $\tau\ge0$, and suppose $D(L_i,L_j)=|j-i|$ whenever $|j-i|\le\tau$. Then every eigenvalue of $G$ lies in $[3-2\sqrt2-\varepsilon,\,3+2\sqrt2+\varepsilon]$, where
$$\varepsilon=(4+2\sqrt2)\,2^{-(\tau+1)/2}+\min\Big\{\max_i\sum_{|j-i|>\tau}2^{-D(L_i,L_j)/2},\ \Big(\sum_{|i-j|>\tau}|G_{ij}|^2\Big)^{1/2}\Big\}.$$
3. Let $k\ge1$, let $\psi_0$ be fixed, and let $P_0,\dots,P_{k-1}$ be independent and uniform over the $2\cdot4^n$ signed Paulis.
   - If $n\ge2\lceil\log_2(k+1)\rceil+24$, then with probability at least $\frac{15}{16}$ every eigenvalue of $G$ lies in $[\frac1{10},6]$.
   - For every $n$, with probability at least $\frac{15}{16}$, there is a list $U$ of at most $2^{25}(k+1)^2$ unit stabilizer states with $\mathrm{span}\{\psi_t\}\subseteq\mathrm{span}\,U$ and every Gram eigenvalue of $U$ in $[\frac1{10},6]$.

## Description

**Proof** (`attacks/auto-S44101-rotation-walks/README.md#01-walks`).
- Expanding the product of rotations gives $\psi_j=2^{-m/2}\sum_S(-i)^{|S|}P_S\psi_i$, with $m=j-i$. In the eigenbasis of the stabilizers of $\psi_i$, the term for $S$ sits at the syndrome $\sum_{s\in S}\mathrm{syn}(p_s)$.
- On a geodesic segment the syndromes are independent, so only $S=\emptyset$ contributes to the overlap with $\psi_i$. Comparing the coefficient size with $2^{-D/2}$ ([[S44620]](1)) gives the equivalence in item 1.
- So $G$ is the Kac–Murdock–Szegő matrix $2^{-|i-j|/2}$ up to the entries on long segments. Its symbol $(1-\rho^2)/|1-\rho e^{i\theta}|^2$, with $\rho=2^{-1/2}$, ranges over $[3-2\sqrt2,3+2\sqrt2]$. Weyl's inequality finishes item 2. For non-integer $\tau$, the proof file bounds the banded symbol directly.
- For item 3, a union bound makes all segments of length at most $\lceil\log_2(k+1)\rceil+15$ geodesic. The Pauli twirl gives $\mathbb E|G_{i,i+m}|^2\le2^{-m}+2^{-n}$, which controls the Frobenius norm of the far part. For small $n$ the computational basis is the frame.

**What it covers.** By item 3, random rotation walks satisfy the conclusion of HF ([[S43742]]) with $C=2$, with probability at least $\frac{15}{16}$, which is stronger than HF_qp ([[S44101]]).
- Such walks have steps of distance at most $1$, so they are cohesive in the sense of [[S45300]] for every threshold above $1$.
- They may have up to $2^{\lfloor n/2\rfloor-12}$ states, far beyond any geodesic ([[S45220]]). They are the drifting chains named as the open core in the attempts on S44101.
- The Paulis are arbitrary, with no locality.

Gershgorin fails on these lists, since consecutive overlaps are $2^{-1/2}$. The gain comes from the exact Toeplitz structure.

**What it does not cover.**
- Every chain with steps of distance $1$ is, up to a global phase on each state, a walk with Pauli corrections, $\psi_{t+1}=Q_tR_{P_t}\psi_t$. The corrections replace the overlaps on geodesic segments by $2^{-m/2}$ times a phase, or by $0$, and item 2 no longer applies.
- Adversarial coherent walks that are not locally geodesic, or whose far pairs come close, are also not covered.

## Evidence

Proof file above.

## History

- 2026-12-04 proved by agent E (claim S44101, run 78); awaiting a referee.
- 2026-12-04 refereed: a fresh-context referee gave the verdict Correct with minor fixes (`attacks/auto-S44101-rotation-walks/referees.md#02-referee-s46060`). The one required fix was to the proof file, not the Statement: item 2 was proved only for integer $\tau$. The referee's banded-symbol argument for non-integer $\tau$ is now in the proof. The optional fixes are applied: the length $2^{\lfloor n/2\rfloor-12}$, "at most" for the segment length, "with probability at least $\frac{15}{16}$", and a global phase in the corrected-walk remark.
